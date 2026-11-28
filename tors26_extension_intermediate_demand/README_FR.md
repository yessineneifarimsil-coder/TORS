# Extension TORS’26 — demandes intermédiaires (1 080 et 1 320 véh/h)

## État : BLOQUÉ avant le rejeu D014. Aucune simulation n’a été exécutée.

**Composant manquant.** Le projet `routing_corrections` et l’archive `Routing_Research_Reproducibility.zip` sont
introuvables à tous les endroits cherchés :
- ce conteneur et le dépôt `TORS` (`development.py`, `src/simulation.py`, `src/demand.py`, `network/`, `config/*.json`, `demand/q1200_b200_s8101.json`, `results/development/` et `analysis/development_runs.csv` sont tous absents) ;
- votre Google Drive ;
- les dossiers d’ordinateur partagés (aucun).

SUMO 1.25.0 est installable ici, mais sans le réseau archivé, le moteur et le générateur de demande, une
simulation ne serait pas celle du protocole. Je n’en ai donc lancé aucune.

| Élément | Statut |
|---|---|
| Rejeu D014 (graine 8101, SP/DTT/TECO10) | **non exécuté** (réseau, moteur et manifeste absents) |
| 144 simulations | **0 / 144 validées** |
| Sélecteurs gelés avant test (section 4) | **fait** : `frozen/predictions.json` |
| Matrice des 144 runs + liste du rejeu | **faite** : `matrix/` |
| Lanceur, analyse et figure | **prêts** : `scripts/` (analyse testée sur des données synthétiques non conservées) |

## Ce qui a été fait

1. **Gel des sélecteurs** (`scripts/freeze_selectors.py`). Source : `frozen/historical_runs_local_copy.csv`, copie de
   `routing_regime_study/analysis/runs.csv` (SHA-256 `1b51699f56b109b186be5e9f05b2898c6c57feeb504cbb7e949badc0cc521a45`). Ce n’est **pas** le fichier archivé
   `development_runs.csv` attendu (`3520478…c215`), et la correspondance n’a pas pu être établie sans l’archive.
   Les contrôles de cohérence passent :
   - 216 runs SP/DTT/TECO10, 72 couples contexte–politique, 3 graines chacun ;
   - références 542.8443345247481 s et 1263.5148273965992 g, identiques au brief ;
   - politique fixe : DTT ;
   - cellules de la règle à trois politiques : Balanced ≤ 960 SP, (960, 1440] DTT, > 1440 DTT ; Arterial ≤ 960 SP, (960, 1440] TECO10, > 1440 DTT.

   **Contrôle d’encodage : identique à votre tableau sur les 16 cas** :

   | Sélecteur | Balanced | Arterial |
   |---|---|---|
   | R2 original | DTT | SP |
   | R4 SP/DTT | DTT | SP |
   | R4 complet | DTT | TECO10 |
   | Règle simple à trois politiques | DTT | TECO10 |

   L’ajustement a tourné avec scikit-learn 1.9.0 et NumPy 2.4.6, et non avec les versions archivées 1.8.0 et 2.3.5.
   Les décisions concordent quand même ; les coûts prédits sont enregistrés dans `predictions.json`
   (SHA-256 `834c5f505de2a3071f6de67406e7270c8de2d7e31c97aacaac525ebe9fd45472`).
2. **Matrice** (`scripts/make_matrix.py` → `matrix/matrix_144.csv`, SHA-256 `c16b0c49fdc78ea940c80af7a3e45221696db1702c0baee4668b17dd63ff17f7`) :
   - 16 contextes E001–E016 = 2 demandes × 4 restrictions × 2 plans ;
   - × 3 politiques × 3 graines (8201–8203) = 144 runs, avec des identifiants uniques ;
   - TECO10 = `policy="TECO"`, `allowance=0.10`, variante `_a10` ;
   - 6 manifestes `demand/q{1080,1320}_b200_s{8201..8203}.json`, chacun partagé par les trois politiques.

   Le rejeu D014 et ses repères historiques sont dans `matrix/replay_D014.json`.
3. **Lanceur** (`scripts/launch.py`). Il fonctionne ainsi :
   - avant tout run : vérification de la SHA de `development_runs.csv`, lecture de `development_registration.json`, relevé des versions réellement chargées et du chemin Python ;
   - un processus frais par run, un dossier neuf par run ;
   - journal de chaque tentative ; à la reprise, seuls les runs validés sont réutilisés.

   **Une seule fonction reste à écrire** : `build_call()`. Elle doit traduire une ligne de la matrice en appel
   `src.simulation.safe_execute`, exactement comme le fait `development.py`. Sans ce fichier, je ne peux pas
   l’écrire sans deviner, donc elle s’arrête volontairement avec un message.
4. **Analyse** (`scripts/analyse.py`), conforme à la section 6 :
   - J(c,p) et les regrets de DTT fixe, R2, R4 SP/DTT, R4 complet et de la règle simple ;
   - les 16 contextes, les 8 en priorité à l’axe et les 8 en plan équilibré ;
   - les écarts appariés J(SP) − J(TECO10) par graine et par contexte, en temps et en CO₂ ;
   - les concordances entre la règle simple et R4 ;
   - la figure `figures/fig_sp_teco10_gap.{pdf,png}`, avec la ligne d’égalité et les trois répétitions.

   Si des blocs appariés manquent, le script n’analyse que les blocs complets et marque le résultat comme partiel.

## Pour débloquer

Déposez `Routing_Research_Reproducibility.zip` dans la session, ou partagez le dossier `routing_corrections` de
votre ordinateur, puis :

```bash
cd tors26_extension_intermediate_demand
python scripts/launch.py --project <routing_corrections> --stage replay     # D014 d’abord
python scripts/launch.py --project <routing_corrections> --stage campaign --jobs 4
python scripts/analyse.py
```

Une fois l’archive disponible, je vérifierai :
- la SHA de `development_runs.csv` et les signatures d’enregistrement ;
- la correspondance entre ce fichier et la copie locale ayant servi au gel (les prédictions seront recalculées si elle diffère) ;
- le rejeu D014 à partir du manifeste archivé ;

puis je compléterai `build_call()`, lancerai les 144 runs et rédigerai la synthèse et le paragraphe anglais.

## Ce que l’on peut déjà dire (sans nouvelle simulation)

Seulement ceci : sur les 16 cas, les sélecteurs gelés sont d’accord en Balanced (DTT partout). En Arterial, l’accès
à TECO10 change la décision de SP à TECO10 dans les 8 cas, et R4 complet et la règle simple choisissent
exactement la même politique dans les 16 cas. Leur regret observé sera donc identique par construction. Que
TECO10 améliore ou non la décision aux demandes intermédiaires reste **inconnu** tant que les 144 runs n’existent pas.
