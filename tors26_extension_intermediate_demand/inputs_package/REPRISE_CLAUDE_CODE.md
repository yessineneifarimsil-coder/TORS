# Reprendre la campagne TORS’26

Décompresse ce paquet dans la racine du projet où se trouve `tors26_extension_intermediate_demand/` au commit `f2da4dd`. Tu obtiens le dossier `routing_corrections/` avec le moteur Python et le réseau d’origine, la table canonique des 432 runs et les dossiers historiques de contrôle. Le prompt de campagne est inclus à la racine.

## Provenance et prédictions

- Utilise `routing_corrections/analysis/development_runs.csv` pour le gel. Son SHA-256 est `352047846021381db597e6e74dbe30201cfbfe50c6b4920f14c6016963e6c215`.
- La table réduite de référence `runs.csv`, SHA-256 `1b51699f56b109b186be5e9f05b2898c6c57feeb504cbb7e949badc0cc521a45`, concorde avec la table canonique dans les 432 cas, colonne par colonne après mise en correspondance, à l’arrondi numérique près. La table réduite a 22 colonnes et la canonique en a 27. Dans le dépôt, compare la copie locale à ce hash ou rapproche le contenu par la clé contexte–politique–graine.
- Réajuste les sélecteurs dans l’environnement épinglé depuis la table canonique et date le nouveau gel. `verification/predictions_archive.csv` donne le résultat de contrôle calculé sur cette même table avec scikit-learn 1.8.0. Le fichier contient des choix de politiques avant expérimentation. Les nouvelles observations viendront de SUMO.
- Les six manifestes `demand/q{1080,1320}_b200_s{8201,8202,8203}.json` ont déjà été générés par `src/demand.py` avec NumPy 2.3.5. Le même générateur a reproduit le manifeste D014 à l’octet près. `verification/controle_avant_simulation.json` consigne les hashes et les contrôles.

## Compléter `build_call()`

Reprends `scripts/launch.py` du commit `f2da4dd` et utilise les noms de colonnes réels de `matrix/matrix_144.csv`. L’interface appelée par `development.py` est `safe_execute((context, seed, policy, batch, "libsumo"))`. `safe_execute` vient de `routing_corrections/src/simulation.py`, importé comme `src.simulation` depuis la racine `routing_corrections`.

| Champ | Valeur à construire |
|---|---|
| `context["id"]` | L’identifiant de contexte de la matrice, avec le suffixe `_a10` pour TECO10, comme dans l’archive |
| `context["base_context"]` | L’identifiant de contexte physique commun aux trois politiques |
| `context["q"]` et `context["bg"]` | Entiers en véh/h. Débit principal de la ligne et 200 par flux de fond |
| `context["location"]` et `context["ratio"]` | `None`, `U`, `C` ou `L`. Ratio 1,0 pour `None` et 0,35 pour une restriction |
| `context["signal"]` | `Balanced` ou `Arterial` |
| `context["allowance"]` | `0.10` |
| `context["split"]` | Étiquette du lot d’extension. Pour rejouer D014, utilise le contexte du `summary.json` historique correspondant |
| `seed` | Entier de la matrice |
| `policy` | `SP`, `DTT` ou `TECO` pour TECO10 |
| `batch` | Identifiant du dossier de sortie sous `routing_corrections/results/`. Utilise un nouveau lot pour le rejeu et un autre pour la matrice |

Lance chaque appel dans un processus frais, comme dans le projet d’origine. Le code renvoie un `summary.json` déjà présent dans le même lot. Utilise donc un identifiant de lot inédit pour le premier rejeu D014.

## Ordre d’exécution

1. Vérifie l’intégrité du paquet si nécessaire avec `sha256sum -c SHA256SUMS.txt` et le réseau et le code contre `config/development_registration.json`.
2. Recoupe le gel avec la table canonique et la version **scikit-learn 1.8.0**.
3. Vérifie le moteur **SUMO/libsumo 1.25.0**. Rejoue D014 avec la graine 8101 pour les trois politiques et compare les mesures à la table et aux trois dossiers historiques.
4. Une fois le rejeu reproduit, lance les 144 simulations et l’analyse prévues dans le prompt. Compte les rejeux dans le contrôle de reproductibilité et les 144 entrées dans la campagne.
