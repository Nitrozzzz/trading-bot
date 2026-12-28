"""Client minimal de l'API Capital.com : session, marchés, historique de prix, positions.

Par défaut il parle au serveur de démonstration, et les ordres sont refusés sur
tout autre serveur. Documentation : https://open-api.capital.com/
"""

from __future__ import annotations

import hashlib
import os
import threading
import time
from pathlib import Path

import pandas as pd
import requests
import yaml

DEMO_URL = "https://demo-api-capital.backend-capital.com"
RESOLUTION_MINUTES = {"MINUTE": 1, "MINUTE_5": 5, "MINUTE_15": 15, "MINUTE_30": 30, "HOUR": 60, "HOUR_4": 240, "DAY": 1440}
MAX_BARS = 1000
TRANSIENT = (429, 500, 502, 503, 504)
COLUMNS = ["open", "high", "low", "close", "volume", "spread"]
ENV_KEYS = ("CAPITAL_API_KEY", "CAPITAL_IDENTIFIER", "CAPITAL_API_PASSWORD")
ACCOUNT_FILE = Path(__file__).resolve().parent / "compte.yaml"


class CapitalError(RuntimeError):
    pass


class AccessRefused(SystemExit):
    """Le courtier refuse la clé, les identifiants ou le compte : le programme s'arrête là.

    SystemExit traverse les `except Exception` des boucles des bots, qui sinon retenteraient une connexion
    refusée à chaque lecture, jour et nuit. Un refus de cadence (429) reste une CapitalError, réessayée."""


def account_tag(account_id, key: str) -> str:
    """Empreinte d'un compte : assez pour le reconnaître, sans afficher son identifiant. La clé API y est mêlée : un
    identifiant court, comme ceux d'IG, se retrouverait sinon en essayant toutes les combinaisons."""
    return "cpt-" + hashlib.sha256(f"{key}:{account_id}".encode()).hexdigest()[:12]


def chosen_account(path: Path | None = None) -> str | None:
    """Empreinte du compte que les bots doivent utiliser (fast/compte.yaml), ou
    None : celui que Capital.com ouvre par défaut."""
    try:
        data = yaml.safe_load((path or ACCOUNT_FILE).read_text(encoding="utf-8")) or {}
    except OSError:
        return None
    return str(data["account"]) if data.get("account") else None


def _body(response) -> dict:
    """Corps de la réponse, vide s'il est absent ou illisible."""
    try:
        data = response.json()
    except Exception:
        data = None
    return data if isinstance(data, dict) else {}


def _reason(response) -> str:
    """Motif du courtier (identifiants, clé, compte bloqué...) : sans lui un refus ne s'explique pas."""
    return str(_body(response).get("errorCode", ""))[:120]


class CapitalClient:
    broker = "Capital.com"
    demo_url = DEMO_URL   # seul serveur où les ordres partent

    def __init__(
        self,
        api_key: str,
        identifier: str,
        password: str,
        base_url: str = DEMO_URL,
        session: requests.Session | None = None,
        pause: float = 0.15,
        account: str | None = "auto",
    ):
        self.api_key, self.identifier, self.password = api_key, identifier, password
        self.account = chosen_account() if account == "auto" else account  # empreinte du compte à utiliser
        self.base_url = base_url.rstrip("/")
        self.http = session or requests.Session()
        self.pause = pause
        self.tokens: dict[str, str] = {}
        self.misses: dict[str, int] = {}  # réponses vides, par code d'erreur du serveur
        self.last_miss = ""
        self.window_bars = 900  # taille de fenêtre d'historique acceptée par le serveur
        self.shifted = 0        # réponses de bougies écartées : les deux côtés du prix décalés l'un par rapport à l'autre
        self.shift_waits: tuple[float, ...] = (2, 3, 5)  # attentes avant de relire une telle réponse
        self.retry_waits: tuple[float, ...] = (2, 5, 10, 20)  # attentes avant de relire après un 429 ou un 5xx
        self.login_waits: tuple[float, ...] = (1.5, 3, 6)     # attentes avant de retenter une connexion refusée pour cadence
        self.login_pause = 60.0   # après une connexion ratée malgré ces attentes : secondes avant un nouvel essai (20 demandes au plus par 5 minutes)
        self.login_after = 0.0
        self.settle_waits: tuple[float, ...] = (0.5, 1, 1.5, 2, 3)  # attentes avant de relire le compte après une fermeture

    def _open_session(self):
        return self.http.post(
            f"{self.base_url}/api/v1/session",
            headers={"X-CAP-API-KEY": self.api_key},
            json={"identifier": self.identifier, "password": self.password, "encryptedPassword": False},
            timeout=30,
        )

    def login(self) -> None:
        wait = self.login_after - time.monotonic()
        if wait > 0:   # on attend au lieu de lever une erreur : shared() perdrait toute sa file
            time.sleep(wait)
        # Une connexion par seconde et par clé au plus : deux bots qui se connectent en même temps reçoivent un 429.
        for wait in (*self.login_waits, None):
            response = self._open_session()
            if response.status_code != 429 or wait is None:
                break
            time.sleep(wait)
        if response.status_code != 200:
            self.login_after = time.monotonic() + self.login_pause
            reason = _reason(response)
            # Dépassement de quota chez IG (403 error.public-api.exceeded-...) : passager, pas un refus du compte.
            refusal = AccessRefused if response.status_code in (401, 403) and "exceeded" not in reason else CapitalError
            raise refusal(f"Connexion refusée par {self.broker} (HTTP {response.status_code} {reason}".strip() + ")")
        self.access = {k: _body(response).get(k) for k in ("hasActiveDemoAccounts", "hasActiveLiveAccounts")}
        self.tokens = {k: response.headers[k] for k in ("CST", "X-SECURITY-TOKEN")}
        if self.account:
            self._use_account()

    def _request(self, method: str, path: str, params: dict | None = None, body: dict | None = None):
        return self.http.request(method, f"{self.base_url}{path}", headers=self.tokens, params=params, json=body, timeout=30)

    def _raw(self, method: str, path: str, body: dict | None = None) -> dict:
        """Requête de mise en place de la session, sans reconnexion automatique."""
        response = self._request(method, path, body=body)
        if response.status_code != 200:
            raise CapitalError(f"{method} {path} : HTTP {response.status_code} {_reason(response)}".strip())
        # Un changement de compte peut renouveler les jetons.
        self.tokens.update({k: response.headers[k] for k in ("CST", "X-SECURITY-TOKEN") if response.headers.get(k)})
        return _body(response)

    def _use_account(self) -> None:
        """Place la session sur le compte choisi. Seule la lecture de la session
        fait foi, avant comme après la bascule. Au moindre doute la session est
        abandonnée : aucun ordre ne part sur un autre compte."""
        try:
            listed = self._raw("GET", "/api/v1/accounts").get("accounts", [])
            wanted = [str(a.get("accountId")) for a in listed if account_tag(a.get("accountId"), self.api_key) == self.account]
            if not wanted:
                raise CapitalError("Le compte choisi n'existe pas sous cet identifiant (clé API changée ? voir fast/compte.yaml)")
            active = lambda: str(self._raw("GET", "/api/v1/session").get("accountId") or "")
            if active() != wanted[0]:
                self._raw("PUT", "/api/v1/session", {"accountId": wanted[0]})
                if active() != wanted[0]:
                    raise CapitalError("Le compte actif n'est pas le compte choisi")
        except Exception:
            self.tokens, self.login_after = {}, time.monotonic() + self.login_pause
            raise

    def _send(self, method: str, path: str, params: dict | None = None, body: dict | None = None):
        """Envoie une requête. Une session expirée (401) est rouverte une fois : le
        serveur n'a alors rien exécuté. Une coupure réseau n'est jamais rejouée."""
        if not self.tokens:
            self.login()
        response = self._request(method, path, params, body)
        if response.status_code == 401:
            self.tokens = {}
            self.login()
            response = self._request(method, path, params, body)
        return response

    def _busy(self, response) -> bool:
        return response.status_code in TRANSIENT

    def _get(self, path: str, params: dict | None = None, empty_statuses: tuple[int, ...] = ()) -> dict | None:
        """Lecture. Un serveur saturé (429, 5xx) est réessayé : relire ne change rien au compte."""
        response = self._send("GET", path, params=params)
        for wait in self.retry_waits:
            if not self._busy(response) or response.status_code in empty_statuses:
                break
            time.sleep(wait)
            response = self._send("GET", path, params=params)
        if response.status_code in empty_statuses:
            key = self.last_miss = f"HTTP {response.status_code} {_reason(response)}".strip()
            self.misses[key] = self.misses.get(key, 0) + 1
            return None
        if response.status_code != 200:
            raise CapitalError(f"GET {path} : HTTP {response.status_code} {_reason(response)}".strip())
        return response.json()

    def _write(self, method: str, path: str, body: dict | None = None) -> dict:
        response = self._send(method, path, body=body)
        if response.status_code != 200:
            raise CapitalError(f"{method} {path} : HTTP {response.status_code} {_reason(response)}".strip())
        return response.json()

    def market(self, epic: str) -> dict:
        return self._get(f"/api/v1/markets/{epic}") or {}

    def accounts(self) -> list[dict]:
        return (self._get("/api/v1/accounts") or {}).get("accounts", [])

    def account_tags(self) -> list[dict]:
        """Les comptes de cet identifiant, reconnaissables sans montrer ni identifiant ni solde."""
        return [{"empreinte": account_tag(a.get("accountId"), self.api_key), "par_defaut": bool(a.get("preferred")), "devise": a.get("currency"),
                 "type": a.get("accountType"), "etat": a.get("status")} for a in self.accounts()]

    def _balance(self) -> dict:
        """Soldes du compte de cette session, tels que le courtier les donne. À ne jamais afficher : les journaux sont publics."""
        active = str((self._get("/api/v1/session") or {}).get("accountId") or "")
        for account in self.accounts():
            if active and str(account.get("accountId")) == active:
                return account.get("balance") or {}
        return {}

    def funds(self) -> float | None:
        """Fonds disponibles du compte de cette session, ou None. À ne jamais afficher tels quels : les journaux sont publics."""
        try:
            return float(self._balance().get("available"))
        except (TypeError, ValueError):
            return None

    def account_value(self) -> dict | None:
        """Valeur du compte de cette session, positions ouvertes comprises, et résultat latent de ces positions.
        Dans la réponse du courtier, `balance` vaut `deposit` plus `profitLoss`. À ne jamais afficher : les journaux sont publics."""
        balance = self._balance()
        try:
            return {"valeur": float(balance.get("balance")), "latent": float(balance.get("profitLoss") or 0.0)}
        except (TypeError, ValueError):
            return None

    def active_account(self) -> str:
        """Empreinte du compte sur lequel cette session passe ses ordres."""
        return account_tag((self._get("/api/v1/session") or {}).get("accountId"), self.api_key)

    def all_markets(self) -> list[dict]:
        """Tous les marchés avec leur cotation du moment, en une lecture."""
        return (self._get("/api/v1/markets") or {}).get("markets", [])

    def positions(self) -> list[dict]:
        data = self._get("/api/v1/positions")
        if not isinstance(data, dict) or "positions" not in data:
            # Pas un compte vide : un bot y verrait ses positions disparues, stop compté et position oubliée.
            raise CapitalError("GET /api/v1/positions : réponse sans la liste des positions")
        return data["positions"]

    def activity(self, last_seconds: int = 3600) -> list[dict]:
        """Ordres passés sur le compte pendant les dernières secondes demandées (86 400 au plus)."""
        data = self._get("/api/v1/history/activity", {"lastPeriod": min(int(last_seconds), 86400), "detailed": "true"}) or {}
        return data.get("activities", [])

    def transactions(self, last_seconds: int = 3600, start=None, end=None) -> list[dict]:
        """Mouvements d'argent du compte (résultats, frais) sur les dernières secondes demandées, ou entre deux instants.
        Le serveur ne rend pas plus de 100 lignes par réponse."""
        stamp = lambda moment: f"{pd.Timestamp(moment).tz_convert('UTC'):%Y-%m-%dT%H:%M:%S}"
        span = {"lastPeriod": min(int(last_seconds), 86400)} if start is None else {"from": stamp(start), "to": stamp(end)}
        data = self._get("/api/v1/history/transactions", span) or {}
        return data.get("transactions", [])

    def confirm(self, deal_reference: str) -> dict:
        """Confirmation d'un ordre. Elle peut mettre un instant à être disponible."""
        for _ in range(5):
            data = self._get(f"/api/v1/confirms/{deal_reference}", empty_statuses=(404,))
            if data:
                return data
            time.sleep(max(self.pause, 0.5))
        return {"dealStatus": "INCONNU", "dealReference": deal_reference}

    def open_position(
        self, epic: str, direction: str, size: float, stop_distance: float | None = None, guaranteed_stop: bool = False,
        stop_level: float | None = None,
    ) -> dict:
        """Ouvre une position au marché et rend la confirmation du serveur.
        Un compte français exige un stop garanti sur chaque position. Le stop se
        donne en distance au cours, ou en niveau de prix (stop_level)."""
        if self.base_url != self.demo_url:
            raise CapitalError("Ordres réservés au serveur de démonstration")
        if direction not in ("BUY", "SELL"):
            raise ValueError(direction)
        body = {"epic": epic, "direction": direction, "size": size}
        if stop_level:
            body["stopLevel"] = stop_level
        elif stop_distance:
            body["stopDistance"] = stop_distance
        if guaranteed_stop:
            body["guaranteedStop"] = True
        reference = self._write("POST", "/api/v1/positions", body)["dealReference"]
        return self.confirm(reference)

    def close_position(self, deal_id: str) -> dict:
        """Ferme une position et rend la confirmation du serveur, corrigée par ce que le compte en dit.

        La confirmation seule ne suffit pas : quand la fermeture tarde ou qu'elle est rejetée, elle décrit
        la position encore ouverte (statut accepté, prix d'entrée). Constaté le 10 décembre 2026 : une
        fermeture réglée quatre secondes plus tard et notée à son prix d'entrée, deux fermetures rejetées
        et notées comme faites. La fermeture n'est donc acquise que si la position a quitté le compte, et
        son prix est celui de l'historique des ordres (« source » dit d'où vient le prix rendu)."""
        if self.base_url != self.demo_url:
            raise CapitalError("Ordres réservés au serveur de démonstration")
        before = self._held(deal_id)
        reference = self._write("DELETE", f"/api/v1/positions/{deal_id}")["dealReference"]
        confirm = self.confirm(reference)
        for wait in (0, *self.settle_waits):
            time.sleep(wait)
            if self._held(deal_id) is None:
                break
        else:
            return {**confirm, "dealStatus": "REJECTED", "level": None, "source": "compte",
                    "rejectReason": "position encore ouverte après la demande de fermeture"}
        level = self._closing_level(before) if before else None
        if level is None:
            return {**confirm, "dealStatus": "ACCEPTED", "source": "confirmation"}
        return {**confirm, "dealStatus": "ACCEPTED", "level": level, "source": "historique"}

    def _held(self, deal_id: str) -> dict | None:
        return next((p for p in self.positions() if (p.get("position") or {}).get("dealId") == deal_id), None)

    def _closing_level(self, held: dict) -> float | None:
        """Prix de fermeture d'une position qui vient de quitter le compte : dans l'historique, l'ordre accepté
        de sens opposé et de même taille passé sur ce marché après son ouverture. None s'il n'y est pas."""
        position, epic = held.get("position") or {}, (held.get("market") or {}).get("epic")
        opposite = "SELL" if position.get("direction") == "BUY" else "BUY"
        for wait in (0, *self.settle_waits[:3]):
            time.sleep(wait)
            try:
                rows = self.activity(600)
            except CapitalError:
                return None
            except requests.RequestException:   # coupure : la position a quitté le compte, son résultat ne se jette pas, l'historique est relu
                continue
            fits = []
            for row in rows:
                details = row.get("details") or {}
                try:
                    same_size = abs(float(details.get("size")) - float(position.get("size"))) < 1e-9
                except (TypeError, ValueError):
                    continue
                if (row.get("epic") == epic and row.get("type") == "POSITION" and row.get("status") == "ACCEPTED" and same_size
                        and details.get("direction") == opposite and str(row.get("dateUTC") or "") > str(position.get("createdDateUTC") or "")):
                    fits.append(row)
            if fits:
                try:
                    return float(max(fits, key=lambda r: str(r.get("dateUTC")))["details"]["level"]) or None
                except (KeyError, TypeError, ValueError):
                    return None
        return None

    def markets(self, term: str) -> list[dict]:
        data = self._get("/api/v1/markets", {"searchTerm": term}) or {}
        return data.get("markets", [])

    def candles(self, epic: str, resolution: str, start: pd.Timestamp, end: pd.Timestamp, old: bool | pd.Timestamp = False) -> pd.DataFrame:
        """Bougies au prix milieu entre start et end (UTC), fenêtre par fenêtre.

        Le serveur refuse une fenêtre trop longue (error.invalid.max.daterange)
        sans dire sa limite : la fenêtre rétrécit jusqu'à être acceptée. `old` : vieil historique journalier, où
        l'acheteur dépasse souvent le vendeur sans que la lecture soit fautive ; la réponse n'est alors pas écartée.
        Un instant au lieu de vrai : seules les fenêtres qui finissent avant lui sont tenues pour vieilles.
        """
        step = pd.Timedelta(minutes=RESOLUTION_MINUTES[resolution])
        # Le serveur refuse une date de fin dans le futur (error.invalid.daterange).
        end = min(end, pd.Timestamp.now(tz="UTC").floor("s") - pd.Timedelta(seconds=5))
        bars = self.window_bars
        rows: list[tuple] = []
        cursor, rereads = start, 0
        while cursor < end:
            stop = min(cursor + step * bars, end)
            self.last_miss = ""
            data = self._get(
                f"/api/v1/prices/{epic}",
                {"resolution": resolution, "max": MAX_BARS, "from": f"{cursor:%Y-%m-%dT%H:%M:%S}", "to": f"{stop:%Y-%m-%dT%H:%M:%S}"},
                empty_statuses=(400, 404),  # fenêtre sans cotation, trop longue, ou avant le début de l'historique
            )
            if data is None and "max.daterange" in self.last_miss and bars > 100:
                bars = self.window_bars = int(bars * 0.75)
                time.sleep(self.pause)
                continue
            window: list[tuple] = []
            for item in (data or {}).get("prices", []):
                # Les vieilles bougies n'ont parfois qu'un seul des deux côtés : il sert alors de prix milieu.
                sides = {k: [v for v in ((item.get(f"{k}Price") or {}).get(side) for side in ("bid", "ask")) if v is not None]
                         for k in ("open", "high", "low", "close")}
                if not all(sides.values()):
                    continue
                mid = {k: sum(v) / len(v) for k, v in sides.items()}
                spread = sides["close"][-1] - sides["close"][0]
                window.append(
                    (item["snapshotTimeUTC"], mid["open"], mid["high"], mid["low"], mid["close"], item.get("lastTradedVolume", 0), spread)
                )
            # Le 14 décembre 2026, une lecture sur six faite juste après une clôture de bougie rendait d'autres prix pour les
            # mêmes bougies : chaque clôture y valait la moyenne de la vraie et de celle de la bougie voisine, ce que donne
            # un cours acheteur décalé d'une bougie par rapport au vendeur. L'acheteur y dépasse alors le vendeur une bougie
            # sur deux ou trois, contre 2 sur 10 000 dans une lecture saine : une telle réponse est relue, jamais rendue.
            crossed = sum(row[-1] < 0 for row in window)
            stale = old is True or (old is not False and stop <= old)
            if not stale and crossed > max(2, 0.05 * len(window)):
                self.shifted += 1
                if rereads >= len(self.shift_waits):
                    raise CapitalError(f"{epic} : acheteur au-dessus du vendeur sur {crossed} bougies de {len(window)}, réponse du courtier écartée")
                time.sleep(self.shift_waits[rereads])
                rereads += 1
                continue
            rereads = 0
            rows += window
            cursor = stop
            time.sleep(self.pause)
        if not rows:
            return pd.DataFrame(columns=COLUMNS)
        frame = pd.DataFrame(rows, columns=["ts", *COLUMNS])
        frame["ts"] = pd.to_datetime(frame["ts"], utc=True)
        return frame.drop_duplicates("ts").set_index("ts").sort_index().astype(float)


def shared(clients: list, jobs: list, work, budget_minutes: float | None = None, stagger: float = 2.0, retry_wait: float = 10.0) -> list:
    """Répartit des tâches entre plusieurs clients, chacun dans son fil. Rend les tâches non commencées faute de temps."""
    lock, began, left, refused = threading.Lock(), time.monotonic(), [], []
    jobs = list(jobs)

    def loop(client) -> None:
        while True:
            with lock:
                if not jobs:
                    return
                job = jobs.pop(0)
                if budget_minutes is not None and time.monotonic() - began > budget_minutes * 60:
                    left.append(job)
                    continue
            for attempt in (1, 2, 3):   # une coupure réseau ne doit pas arrêter des heures de lecture
                try:
                    work(client, job)
                    break
                except CapitalError as exc:
                    print(f"{job} : {exc}")
                    break
                except AccessRefused as exc:   # dans un fil elle n'arrêterait que lui : relancée à la fin
                    refused.append(exc)
                    return
                except Exception as exc:
                    print(f"{job} : {type(exc).__name__} {exc} (essai {attempt} sur 3)")
                    time.sleep(retry_wait * attempt)

    threads = [threading.Thread(target=loop, args=(client,)) for client in clients]
    for thread in threads:
        thread.start()
        if len(threads) > 1:
            time.sleep(stagger)
    for thread in threads:
        thread.join()
    if refused:
        raise refused[0]
    return left


def client_from_env(**kwargs) -> CapitalClient:
    """Client de la clé posée dans l'environnement ; sans elle, le programme s'arrête là."""
    keys = [os.environ.get(k) for k in ENV_KEYS]
    if not all(keys):
        raise SystemExit("Clé démo Capital.com absente des secrets")
    return CapitalClient(*keys, **kwargs)


if __name__ == "__main__":   # lecture seule : le courtier accepte-t-il la connexion, et dans quel état sont les comptes ?
    probe = client_from_env(account=None)
    probe.login()
    print("Connexion acceptée :", probe.access)
    print("Comptes :", probe.account_tags())
