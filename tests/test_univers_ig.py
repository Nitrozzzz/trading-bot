from fast import univers_ig
from fast.capital import CapitalError


class Tree:
    """Fausse arborescence IG : chaque nœud rend ses branches et ses marchés."""

    def __init__(self, nodes):
        self.nodes, self.asked = nodes, []

    def _get(self, path, params=None):
        self.asked.append(path)
        answer = self.nodes[path.removeprefix("/marketnavigation").strip("/")]
        if isinstance(answer, Exception):
            raise answer
        return answer


def test_walk_skips_shares_and_options_and_stops_at_budget():
    tree = Tree({"": {"nodes": [{"id": "1", "name": "Indices"}, {"id": "2", "name": "Actions"}, {"id": "3", "name": "Forex"},
                                {"id": "4", "name": "Options sur indices"}, {"id": "5", "name": "Panne"}], "markets": None},
                 "1": {"nodes": [{"id": "11", "name": "Europe"}], "markets": [{"epic": "IX.D.DAX.IFMM.IP", "instrumentType": "INDICES", "bid": 1, "offer": 2}]},
                 "3": {"nodes": None, "markets": [{"epic": "CS.D.EURUSD.CEFM.IP", "instrumentType": "CURRENCIES"}]},
                 "5": CapitalError("HTTP 500"),
                 "11": {"nodes": [], "markets": [{"epic": "IX.D.CAC.IMF.IP"}]}})
    rows, left = univers_ig.walk(tree, budget=4, say=lambda *_: None)
    assert tree.asked == ["/marketnavigation", "/marketnavigation/1", "/marketnavigation/3", "/marketnavigation/5"]   # ni actions ni options
    assert [(r["chemin"], r["epic"]) for r in rows] == [("Indices", "IX.D.DAX.IFMM.IP"), ("Forex", "CS.D.EURUSD.CEFM.IP")]
    assert left == ["Indices > Europe"]   # budget épuisé : la branche est rendue, pas oubliée
    assert set(rows[0]) == set(univers_ig.FIELDS)
