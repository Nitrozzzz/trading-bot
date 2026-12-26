# Faire tourner les bots sur notre propre machine

Préparé le 12 décembre 2026, à la demande de Ben (« prépare-le au cas où »). Rien n'est branché : le bot ETF et
crypto tourne sur les machines de GitHub, les bots de `fast/` sont à l'arrêt depuis le 16 décembre. Ce dossier sert le jour où on loue un serveur, ou si GitHub coupe Actions.

## Pourquoi

- Les conditions d'usage de GitHub Actions réservent ses machines à la production, aux tests et à la publication du
  logiciel du dépôt. Un bot qui tourne jour et nuit est hors de ce cadre : GitHub peut arrêter les jobs ou
  restreindre le compte, sans préavis.
- Sur les machines de GitHub un job dure six heures au plus, d'où les relais. Sur notre machine cette limite tombe.

Les bots restent des workflows GitHub Actions : mêmes fichiers, mêmes secrets, mêmes journaux dans le dépôt. Seule
la machine qui exécute les jobs change (un « runner » auto-hébergé). GitHub ne facture pas ces minutes aujourd'hui.

## La machine

- Serveur : OVHcloud VPS-1 (2 cœurs, 4 Go de mémoire, 40 Go de SSD, sauvegarde hebdomadaire incluse), à partir de
  4,57 € TTC par mois, relu sur https://www.ovhcloud.com/fr/vps/ le 12 décembre 2026. Le tarif sans engagement
  s'affiche dans le configurateur. Système à choisir : Ubuntu 24.04. Datacentre : France.
- Ou un Mac (Mac Mini) : même script, voir plus bas.
- Besoin mesuré le 12 décembre : l'explorateur prend 112 Mo de mémoire et 0,16 seconde de calcul par minute. Le
  runner prend de la mémoire en plus, non mesurée : à regarder le premier jour (`free -m`).

## Le jour venu

Ben, un quart d'heure :

1. Louer la machine. OVH envoie par mail l'adresse du serveur, l'utilisateur (`ubuntu`) et un lien pour le mot de passe.
2. Sur GitHub : dépôt > Settings > Actions > Runners > New self-hosted runner. Copier la valeur qui suit `--token`
   dans la commande affichée. Elle vaut une heure et ne se partage pas ailleurs que sur le serveur.
3. Se connecter au serveur (`ssh ubuntu@ADRESSE`) et coller, avec le jeton à la place de JETON :

       curl -fsSL https://raw.githubusercontent.com/Nitrozzzz/trading-bot/main/serveur/installer.sh -o installer.sh
       sudo bash installer.sh JETON

   Le script installe six runners (six jobs en même temps), leur Python, un pare-feu qui ne laisse entrer que SSH,
   et les services qui redémarrent avec la machine. Sur la page des runners, ils passent « Idle ».
   Si l'un reste « Offline » alors que le script le dit « déjà branché » (son démarrage a été refusé une fois) :
   `sudo ./svc.sh start` dans son dossier, ou redémarrer la machine.
4. Trancher : dépôt privé, ou public avec approbation (voir « Dépôt public ou privé »).
5. Settings > Secrets and variables > Actions > Variables : créer `BOTS_RUNNER` avec la valeur `bots`. Les workflows
   des bots demandent alors cette étiquette. Les tests et les études (backtest, rejeu, tour des marchés) restent sur
   les machines de GitHub.

Claude, ensuite :

6. Lancer une lecture seule (workflow « Audit du compte démo » sur un marché du bot, puis l'explorateur en mode check) et lire le journal :
   le job doit tourner sur le serveur et joindre le courtier.
7. Les bots passent sur le serveur à leur prochain démarrage : l'explorateur à sa relance de 8 h, les autres à leur
   lancement du jour. Un passage déjà parti finit sur la machine où il a commencé.

Les secrets ne se copient pas sur le serveur : GitHub les donne au job au moment où il tourne, comme aujourd'hui.

Si la machine est éteinte, un job qui demande `bots` attend dans la file sans rien dire. Retour en arrière :
supprimer la variable `BOTS_RUNNER`.

## Dépôt public ou privé

GitHub déconseille de brancher une machine à soi sur un dépôt public : une pull request venue d'un fork peut y faire
tourner du code. Deux réponses, à choisir par Ben au moment de la bascule :

- passer le dépôt en privé (Settings > General > Danger Zone). Les machines de GitHub ne sont alors plus gratuites
  sans limite pour les tests et les études : quota mensuel à vérifier ce jour-là. GitHub a aussi annoncé fin 2025
  des frais sur les runners auto-hébergés en dépôt privé, reportés sans date : à vérifier aussi ;
- garder le dépôt public et exiger une approbation pour tout contributeur extérieur (Settings > Actions > General,
  réglage d'approbation des workflows venus de forks, choix le plus strict).

Avant de l'argent réel, le dépôt devra de toute façon être privé : les journaux publics permettent de déduire la
valeur du compte.

## Changer de machine (Mac Mini)

1. Sur le Mac, dans la session qui restera ouverte : `xcode-select --install` si git manque, puis
   `bash installer.sh JETON` (sans sudo), avec un jeton neuf.
2. Régler l'ouverture de session automatique et empêcher la mise en veille : les runners s'arrêtent avec la session.
3. Sur l'ancienne machine, une fois les bots repartis sur la nouvelle : `sudo bash retirer.sh JETON` (jeton de
   retrait : page des runners > un runner > Remove). Le script refuse si un job tourne encore.

Rien à changer dans les workflows : la nouvelle machine porte la même étiquette `bots`. Pendant le recouvrement, un
job part sur l'une ou l'autre.

## Ce qui est vérifié, ce qui ne l'est pas

Vérifié le 12 décembre 2026, sur une machine Linux d'essai, avec un faux paquet de runner et des commandes système
neutralisées : les dossiers, Python 3.12 posé par uv, le PATH donné aux jobs, les 167 tests du dépôt dans ce Python,
la relance du script sans casse, le retrait et son refus quand un job tourne.

Pas vérifié, faute de machine et de jeton : l'enregistrement auprès de GitHub, la variable `BOTS_RUNNER`, le service
systemd, et tout le chemin Mac. Le premier job de contrôle (étape 6) sert à ça. Claude n'a pas accès aux réglages des runners du dépôt :
le jeton passe par Ben.

## Entretien

- État des runners : `sudo systemctl status 'actions.runner.*'`. Le runner se met à jour tout seul.
- Journaux d'un runner : `/home/bots/runner-N/_diag/`.
- Le serveur ne garde rien d'unique : les journaux des bots sont poussés dans le dépôt à la fin de chaque job.
