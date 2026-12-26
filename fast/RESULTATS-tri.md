# Explorateur « Tri » : ne trader que les actions en mouvement

289 actions parmi les plus liquides de Capital.com (51 en EUR, 51 en GBP, 187 en USD), bougies de 30 minutes, 500 séances du 06/01/2025 au 11/12/2026. Sélection jusqu'au 20/04/2026, contrôle ensuite.

Chaque jour, à la fin de la première demi-heure de la séance : écart de l'ouverture par rapport à la clôture de la veille (au moins 2 %), volume de cette demi-heure rapporté à sa moyenne des 14 séances d'avant (au moins 2 fois). En moyenne par jour : 9,3 actions au volume anormal, 16,5 avec un écart, 2,7 avec les deux. Le volume est celui des clients de Capital.com, pas celui de la bourse.

Entrée à la fin de la première demi-heure, écart achat-vente payé à l'entrée et à la sortie, rien gardé la nuit. « Ce que le tri ajoute » est le net de la ligne moins le net de la même façon de trader sur toutes les actions, sans tri.

90 variantes jugées. Retenues sur la sélection (t d'au moins 3) : 0, pour 0,1 attendue par hasard. Confirmées sur le contrôle (t d'au moins 2) : 0.

## Sens de la première demi-heure, jusqu'à la clôture

| Tri | Gardées par jour | Sens | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Ce que le tri ajoute (sélection, contrôle) | Verdict |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---|---|
| sans tri | toutes | contre | 119344 | -0,015 % | 0,230 % | -0,255 % | -15,3 | -0,227 % | -15,1 |  | repère |
| sans tri | toutes | suivre | 119344 | +0,015 % | 0,230 % | -0,213 % | -13,3 | -0,217 % | -14,4 |  | repère |
| écart à l'ouverture | 5 | contre | 3834 | -0,003 % | 0,269 % | -0,286 % | -4,5 | -0,248 % | -3,0 | -0,031 %, -0,021 % | non retenue |
| écart à l'ouverture | 5 | suivre | 3834 | +0,003 % | 0,269 % | -0,296 % | -4,8 | -0,216 % | -2,6 | -0,083 %, +0,001 % | non retenue |
| écart à l'ouverture | 10 | contre | 5383 | -0,026 % | 0,255 % | -0,300 % | -5,0 | -0,254 % | -3,4 | -0,045 %, -0,027 % | non retenue |
| écart à l'ouverture | 10 | suivre | 5383 | +0,026 % | 0,255 % | -0,252 % | -4,4 | -0,193 % | -2,6 | -0,039 %, +0,024 % | non retenue |
| écart à l'ouverture | 20 | contre | 6825 | -0,039 % | 0,246 % | -0,304 % | -4,1 | -0,257 % | -3,9 | -0,050 %, -0,030 % | non retenue |
| écart à l'ouverture | 20 | suivre | 6825 | +0,039 % | 0,246 % | -0,227 % | -3,3 | -0,177 % | -2,7 | -0,014 %, +0,039 % | non retenue |
| écart et volume | 5 | contre | 1115 | +0,031 % | 0,286 % | -0,251 % | -2,5 | -0,268 % | -1,5 | +0,004 %, -0,040 % | non retenue |
| écart et volume | 5 | suivre | 1115 | -0,031 % | 0,286 % | -0,348 % | -3,5 | -0,235 % | -1,3 | -0,135 %, -0,018 % | non retenue |
| écart et volume | 10 | contre | 1241 | +0,005 % | 0,287 % | -0,276 % | -2,7 | -0,300 % | -1,7 | -0,021 %, -0,073 % | non retenue |
| écart et volume | 10 | suivre | 1241 | -0,005 % | 0,287 % | -0,325 % | -3,4 | -0,200 % | -1,2 | -0,112 %, +0,017 % | non retenue |
| écart et volume | 20 | contre | 1314 | -0,037 % | 0,289 % | -0,334 % | -3,2 | -0,300 % | -1,7 | -0,080 %, -0,073 % | non retenue |
| écart et volume | 20 | suivre | 1314 | +0,037 % | 0,289 % | -0,270 % | -2,9 | -0,200 % | -1,2 | -0,057 %, +0,017 % | non retenue |
| volume anormal | 5 | contre | 2833 | +0,030 % | 0,276 % | -0,273 % | -5,3 | -0,185 % | -2,7 | -0,019 %, +0,042 % | non retenue |
| volume anormal | 5 | suivre | 2833 | -0,030 % | 0,276 % | -0,302 % | -5,9 | -0,313 % | -4,6 | -0,089 %, -0,097 % | non retenue |
| volume anormal | 10 | contre | 3755 | +0,019 % | 0,264 % | -0,261 % | -5,8 | -0,210 % | -3,4 | -0,006 %, +0,018 % | non retenue |
| volume anormal | 10 | suivre | 3755 | -0,019 % | 0,264 % | -0,292 % | -6,8 | -0,263 % | -4,2 | -0,079 %, -0,046 % | non retenue |
| volume anormal | 20 | contre | 4379 | -0,003 % | 0,259 % | -0,292 % | -5,6 | -0,199 % | -3,4 | -0,037 %, +0,028 % | non retenue |
| volume anormal | 20 | suivre | 4379 | +0,003 % | 0,259 % | -0,255 % | -5,4 | -0,260 % | -4,5 | -0,041 %, -0,043 % | non retenue |

## Sens de la première demi-heure, deux heures

| Tri | Gardées par jour | Sens | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Ce que le tri ajoute (sélection, contrôle) | Verdict |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---|---|
| sans tri | toutes | contre | 119344 | +0,005 % | 0,217 % | -0,212 % | -24,1 | -0,210 % | -19,4 |  | repère |
| sans tri | toutes | suivre | 119344 | -0,005 % | 0,217 % | -0,215 % | -24,4 | -0,235 % | -21,7 |  | repère |
| écart à l'ouverture | 5 | contre | 3834 | +0,058 % | 0,244 % | -0,196 % | -4,6 | -0,169 % | -2,9 | +0,016 %, +0,042 % | non retenue |
| écart à l'ouverture | 5 | suivre | 3834 | -0,058 % | 0,244 % | -0,299 % | -7,1 | -0,308 % | -5,3 | -0,084 %, -0,072 % | non retenue |
| écart à l'ouverture | 10 | contre | 5383 | +0,062 % | 0,237 % | -0,195 % | -4,8 | -0,143 % | -2,8 | +0,017 %, +0,068 % | non retenue |
| écart à l'ouverture | 10 | suivre | 5383 | -0,062 % | 0,237 % | -0,286 % | -7,1 | -0,318 % | -6,3 | -0,072 %, -0,083 % | non retenue |
| écart à l'ouverture | 20 | contre | 6825 | +0,055 % | 0,230 % | -0,191 % | -4,3 | -0,150 % | -3,2 | +0,021 %, +0,060 % | non retenue |
| écart à l'ouverture | 20 | suivre | 6825 | -0,055 % | 0,230 % | -0,278 % | -6,4 | -0,297 % | -6,3 | -0,063 %, -0,062 % | non retenue |
| écart et volume | 5 | contre | 1115 | +0,106 % | 0,258 % | -0,124 % | -1,9 | -0,223 % | -2,2 | +0,088 %, -0,012 % | non retenue |
| écart et volume | 5 | suivre | 1115 | -0,106 % | 0,258 % | -0,396 % | -5,9 | -0,281 % | -2,8 | -0,181 %, -0,046 % | non retenue |
| écart et volume | 10 | contre | 1241 | +0,104 % | 0,258 % | -0,125 % | -1,9 | -0,234 % | -2,4 | +0,087 %, -0,023 % | non retenue |
| écart et volume | 10 | suivre | 1241 | -0,104 % | 0,258 % | -0,396 % | -6,1 | -0,265 % | -2,7 | -0,181 %, -0,030 % | non retenue |
| écart et volume | 20 | contre | 1314 | +0,086 % | 0,258 % | -0,152 % | -2,4 | -0,234 % | -2,4 | +0,060 %, -0,023 % | non retenue |
| écart et volume | 20 | suivre | 1314 | -0,086 % | 0,258 % | -0,370 % | -6,0 | -0,265 % | -2,7 | -0,156 %, -0,030 % | non retenue |
| volume anormal | 5 | contre | 2833 | +0,050 % | 0,253 % | -0,204 % | -6,4 | -0,201 % | -4,6 | +0,008 %, +0,009 % | non retenue |
| volume anormal | 5 | suivre | 2833 | -0,050 % | 0,253 % | -0,305 % | -9,4 | -0,299 % | -6,9 | -0,090 %, -0,064 % | non retenue |
| volume anormal | 10 | contre | 3755 | +0,038 % | 0,243 % | -0,209 % | -7,6 | -0,197 % | -5,2 | +0,003 %, +0,013 % | non retenue |
| volume anormal | 10 | suivre | 3755 | -0,038 % | 0,243 % | -0,283 % | -10,2 | -0,278 % | -7,2 | -0,068 %, -0,042 % | non retenue |
| volume anormal | 20 | contre | 4379 | +0,038 % | 0,238 % | -0,210 % | -8,1 | -0,180 % | -5,2 | +0,002 %, +0,031 % | non retenue |
| volume anormal | 20 | suivre | 4379 | -0,038 % | 0,238 % | -0,274 % | -10,6 | -0,278 % | -8,0 | -0,060 %, -0,043 % | non retenue |

## Sens de l'écart, jusqu'à la clôture

| Tri | Gardées par jour | Sens | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Ce que le tri ajoute (sélection, contrôle) | Verdict |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---|---|
| sans tri | toutes | contre | 119443 | +0,019 % | 0,230 % | -0,185 % | -8,4 | -0,258 % | -11,8 |  | repère |
| sans tri | toutes | suivre | 119443 | -0,019 % | 0,230 % | -0,283 % | -12,6 | -0,186 % | -8,5 |  | repère |
| écart à l'ouverture | 5 | contre | 3838 | +0,061 % | 0,269 % | -0,081 % | -1,0 | -0,418 % | -3,6 | +0,104 %, -0,160 % | non retenue |
| écart à l'ouverture | 5 | suivre | 3838 | -0,061 % | 0,269 % | -0,501 % | -6,0 | -0,047 % | -0,4 | -0,218 %, +0,139 % | non retenue |
| écart à l'ouverture | 10 | contre | 5390 | +0,065 % | 0,255 % | -0,069 % | -0,8 | -0,377 % | -3,3 | +0,116 %, -0,120 % | non retenue |
| écart à l'ouverture | 10 | suivre | 5390 | -0,065 % | 0,255 % | -0,483 % | -5,4 | -0,070 % | -0,6 | -0,200 %, +0,116 % | non retenue |
| écart à l'ouverture | 20 | contre | 6835 | +0,092 % | 0,246 % | -0,016 % | -0,1 | -0,362 % | -3,2 | +0,169 %, -0,104 % | non retenue |
| écart à l'ouverture | 20 | suivre | 6835 | -0,092 % | 0,246 % | -0,516 % | -4,9 | -0,073 % | -0,6 | -0,233 %, +0,113 % | non retenue |
| écart et volume | 5 | contre | 1116 | +0,183 % | 0,286 % | -0,067 % | -0,6 | -0,197 % | -1,2 | +0,118 %, +0,061 % | non retenue |
| écart et volume | 5 | suivre | 1116 | -0,183 % | 0,286 % | -0,531 % | -4,4 | -0,307 % | -1,8 | -0,248 %, -0,121 % | non retenue |
| écart et volume | 10 | contre | 1242 | +0,170 % | 0,287 % | -0,079 % | -0,6 | -0,224 % | -1,4 | +0,106 %, +0,034 % | non retenue |
| écart et volume | 10 | suivre | 1242 | -0,170 % | 0,287 % | -0,522 % | -4,2 | -0,277 % | -1,7 | -0,239 %, -0,091 % | non retenue |
| écart et volume | 20 | contre | 1315 | +0,193 % | 0,289 % | -0,054 % | -0,4 | -0,224 % | -1,4 | +0,131 %, +0,034 % | non retenue |
| écart et volume | 20 | suivre | 1315 | -0,193 % | 0,289 % | -0,550 % | -4,0 | -0,277 % | -1,7 | -0,267 %, -0,091 % | non retenue |
| volume anormal | 5 | contre | 2831 | +0,040 % | 0,276 % | -0,251 % | -4,4 | -0,203 % | -2,8 | -0,066 %, +0,055 % | non retenue |
| volume anormal | 5 | suivre | 2831 | -0,040 % | 0,276 % | -0,325 % | -5,9 | -0,295 % | -4,1 | -0,042 %, -0,109 % | non retenue |
| volume anormal | 10 | contre | 3755 | +0,050 % | 0,264 % | -0,224 % | -3,9 | -0,192 % | -3,1 | -0,039 %, +0,066 % | non retenue |
| volume anormal | 10 | suivre | 3755 | -0,050 % | 0,264 % | -0,329 % | -5,7 | -0,280 % | -4,6 | -0,046 %, -0,094 % | non retenue |
| volume anormal | 20 | contre | 4382 | +0,069 % | 0,259 % | -0,187 % | -3,1 | -0,198 % | -3,6 | -0,002 %, +0,060 % | non retenue |
| volume anormal | 20 | suivre | 4382 | -0,069 % | 0,259 % | -0,360 % | -5,9 | -0,261 % | -4,9 | -0,077 %, -0,075 % | non retenue |

## Sens de l'écart, deux heures

| Tri | Gardées par jour | Sens | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Ce que le tri ajoute (sélection, contrôle) | Verdict |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---|---|
| sans tri | toutes | contre | 119443 | +0,003 % | 0,217 % | -0,194 % | -15,4 | -0,249 % | -15,5 |  | repère |
| sans tri | toutes | suivre | 119443 | -0,003 % | 0,217 % | -0,232 % | -18,3 | -0,197 % | -12,4 |  | repère |
| écart à l'ouverture | 5 | contre | 3838 | -0,008 % | 0,244 % | -0,165 % | -3,5 | -0,395 % | -4,9 | +0,029 %, -0,147 % | non retenue |
| écart à l'ouverture | 5 | suivre | 3838 | +0,008 % | 0,244 % | -0,329 % | -6,9 | -0,081 % | -1,0 | -0,097 %, +0,116 % | non retenue |
| écart à l'ouverture | 10 | contre | 5390 | +0,013 % | 0,237 % | -0,131 % | -2,8 | -0,365 % | -4,6 | +0,063 %, -0,116 % | non retenue |
| écart à l'ouverture | 10 | suivre | 5390 | -0,013 % | 0,237 % | -0,350 % | -7,3 | -0,096 % | -1,2 | -0,117 %, +0,101 % | non retenue |
| écart à l'ouverture | 20 | contre | 6835 | +0,020 % | 0,230 % | -0,110 % | -2,1 | -0,361 % | -4,5 | +0,084 %, -0,113 % | non retenue |
| écart à l'ouverture | 20 | suivre | 6835 | -0,020 % | 0,230 % | -0,359 % | -6,9 | -0,086 % | -1,1 | -0,127 %, +0,111 % | non retenue |
| écart et volume | 5 | contre | 1116 | +0,113 % | 0,258 % | -0,145 % | -1,8 | -0,144 % | -1,4 | +0,049 %, +0,105 % | non retenue |
| écart et volume | 5 | suivre | 1116 | -0,113 % | 0,258 % | -0,375 % | -4,8 | -0,360 % | -3,5 | -0,143 %, -0,163 % | non retenue |
| écart et volume | 10 | contre | 1242 | +0,111 % | 0,258 % | -0,148 % | -1,9 | -0,145 % | -1,4 | +0,046 %, +0,104 % | non retenue |
| écart et volume | 10 | suivre | 1242 | -0,111 % | 0,258 % | -0,373 % | -4,9 | -0,355 % | -3,5 | -0,141 %, -0,157 % | non retenue |
| écart et volume | 20 | contre | 1315 | +0,114 % | 0,258 % | -0,144 % | -1,9 | -0,145 % | -1,4 | +0,050 %, +0,104 % | non retenue |
| écart et volume | 20 | suivre | 1315 | -0,114 % | 0,258 % | -0,378 % | -4,9 | -0,355 % | -3,5 | -0,145 %, -0,157 % | non retenue |
| volume anormal | 5 | contre | 2831 | +0,029 % | 0,253 % | -0,218 % | -6,0 | -0,238 % | -5,4 | -0,024 %, +0,011 % | non retenue |
| volume anormal | 5 | suivre | 2831 | -0,029 % | 0,253 % | -0,291 % | -8,1 | -0,263 % | -6,0 | -0,058 %, -0,065 % | non retenue |
| volume anormal | 10 | contre | 3755 | +0,031 % | 0,243 % | -0,217 % | -6,4 | -0,200 % | -5,0 | -0,023 %, +0,048 % | non retenue |
| volume anormal | 10 | suivre | 3755 | -0,031 % | 0,243 % | -0,275 % | -8,1 | -0,274 % | -7,1 | -0,042 %, -0,077 % | non retenue |
| volume anormal | 20 | contre | 4382 | +0,036 % | 0,238 % | -0,213 % | -6,3 | -0,179 % | -4,7 | -0,019 %, +0,070 % | non retenue |
| volume anormal | 20 | suivre | 4382 | -0,036 % | 0,238 % | -0,272 % | -8,0 | -0,279 % | -7,7 | -0,040 %, -0,082 % | non retenue |

## Cassure de la première demi-heure, objectif à une fois le risque

Tableau d'avant la correction du 26 décembre 2026 : une séance où le haut et le bas de la plage cassent dans la même demi-heure n'y est pas comptée, alors que le trade est stoppé au milieu. Le résultat avant frais est trop haut d'environ 0,02 % par trade, aucun verdict ne change. À refaire avec `python -m fast.tri --mode study` quand ces cours pourront de nouveau être téléchargés.

| Tri | Gardées par jour | Sens | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Ce que le tri ajoute (sélection, contrôle) | Verdict |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---|---|
| sans tri | toutes | suivre | 111452 | +0,012 % | 0,220 % | -0,211 % | -32,4 | -0,202 % | -25,1 |  | repère |
| écart à l'ouverture | 5 | suivre | 3468 | -0,007 % | 0,265 % | -0,261 % | -6,9 | -0,290 % | -6,4 | -0,049 %, -0,088 % | non retenue |
| écart à l'ouverture | 10 | suivre | 4897 | +0,002 % | 0,251 % | -0,236 % | -6,9 | -0,269 % | -6,5 | -0,024 %, -0,067 % | non retenue |
| écart à l'ouverture | 20 | suivre | 6225 | +0,005 % | 0,241 % | -0,223 % | -6,4 | -0,255 % | -6,4 | -0,012 %, -0,053 % | non retenue |
| écart et volume | 5 | suivre | 974 | -0,036 % | 0,283 % | -0,347 % | -6,2 | -0,243 % | -2,2 | -0,136 %, -0,041 % | non retenue |
| écart et volume | 10 | suivre | 1085 | -0,059 % | 0,285 % | -0,373 % | -7,1 | -0,263 % | -2,4 | -0,162 %, -0,061 % | non retenue |
| écart et volume | 20 | suivre | 1156 | -0,027 % | 0,287 % | -0,331 % | -6,9 | -0,263 % | -2,4 | -0,120 %, -0,061 % | non retenue |
| volume anormal | 5 | suivre | 2476 | -0,029 % | 0,270 % | -0,322 % | -10,0 | -0,251 % | -5,8 | -0,111 %, -0,049 % | non retenue |
| volume anormal | 10 | suivre | 3303 | -0,033 % | 0,258 % | -0,319 % | -11,5 | -0,232 % | -6,1 | -0,107 %, -0,030 % | non retenue |
| volume anormal | 20 | suivre | 3879 | -0,026 % | 0,254 % | -0,303 % | -12,1 | -0,229 % | -6,3 | -0,091 %, -0,027 % | non retenue |

## Cassure de la première demi-heure, sans objectif

Tableau d'avant la correction du 26 décembre 2026 : une séance où le haut et le bas de la plage cassent dans la même demi-heure n'y est pas comptée, alors que le trade est stoppé au milieu. Le résultat avant frais est trop haut d'environ 0,02 % par trade, aucun verdict ne change. À refaire avec `python -m fast.tri --mode study` quand ces cours pourront de nouveau être téléchargés.

| Tri | Gardées par jour | Sens | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Ce que le tri ajoute (sélection, contrôle) | Verdict |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---|---|
| sans tri | toutes | suivre | 111452 | +0,032 % | 0,220 % | -0,188 % | -15,8 | -0,188 % | -13,0 |  | repère |
| écart à l'ouverture | 5 | suivre | 3468 | +0,011 % | 0,265 % | -0,253 % | -4,7 | -0,255 % | -4,3 | -0,065 %, -0,067 % | non retenue |
| écart à l'ouverture | 10 | suivre | 4897 | +0,026 % | 0,251 % | -0,224 % | -4,5 | -0,227 % | -3,9 | -0,036 %, -0,039 % | non retenue |
| écart à l'ouverture | 20 | suivre | 6225 | +0,016 % | 0,241 % | -0,228 % | -4,6 | -0,222 % | -4,1 | -0,040 %, -0,034 % | non retenue |
| écart et volume | 5 | suivre | 974 | -0,098 % | 0,283 % | -0,443 % | -5,9 | -0,218 % | -1,4 | -0,254 %, -0,030 % | non retenue |
| écart et volume | 10 | suivre | 1085 | -0,113 % | 0,285 % | -0,450 % | -6,5 | -0,252 % | -1,6 | -0,262 %, -0,064 % | non retenue |
| écart et volume | 20 | suivre | 1156 | -0,082 % | 0,287 % | -0,408 % | -6,4 | -0,252 % | -1,6 | -0,220 %, -0,064 % | non retenue |
| volume anormal | 5 | suivre | 2476 | -0,043 % | 0,270 % | -0,336 % | -8,0 | -0,263 % | -4,7 | -0,148 %, -0,075 % | non retenue |
| volume anormal | 10 | suivre | 3303 | -0,041 % | 0,258 % | -0,331 % | -8,5 | -0,232 % | -4,3 | -0,143 %, -0,044 % | non retenue |
| volume anormal | 20 | suivre | 3879 | -0,040 % | 0,254 % | -0,313 % | -8,4 | -0,250 % | -4,8 | -0,125 %, -0,062 % | non retenue |
