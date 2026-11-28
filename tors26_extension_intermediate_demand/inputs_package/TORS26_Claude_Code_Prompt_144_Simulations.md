# Claude Code — Extension TORS’26 sur deux nouvelles demandes

Exécute une campagne SUMO complémentaire pour mon article *Regime-Dependent Selection of Urban Routing Policies: Decision Value and Generalisation Limits in a Signalised Network*. La question est de savoir **si l’accès à TECO10 améliore les décisions aux demandes intermédiaires, et si une règle simple peut exploiter ce gain**.

Le périmètre comprend **144 nouvelles simulations** sur **16 contextes**, plus **3 rejeux de contrôle** d’un cas historique. Prends en charge la préparation, l’exécution, les contrôles et l’analyse. Travaille dans un dossier d’extension séparé et utilise les résultats historiques en lecture seule.

## 1. Retrouve le projet et valide l’environnement

Utilise le dossier **`routing_corrections`** du projet d’origine. S’il est fourni sous forme d’archive, il se trouve dans **`Routing_Research_Reproducibility.zip`**. Repère les entrées suivantes.

| Entrée | Usage |
|---|---|
| `development.py` | Montage de la campagne historique de 432 simulations |
| `src/simulation.py` et `src/demand.py` | Simulation et génération de la demande |
| `network/` | Réseau, routes, sites de restriction et paramètres d’origine |
| `config/protocol.json` et `config/development_registration.json` | Protocole physique et signatures du réseau et du code |
| `analysis/development_runs.csv` | Les 432 simulations historiques, pour l’ajustement des sélecteurs et le contrôle du rejeu |
| `config/environment_manifest.json` et `requirements.txt` | Versions d’exécution |

La SHA-256 du fichier historique `analysis/development_runs.csv` dans l’archive est `352047846021381db597e6e74dbe30201cfbfe50c6b4920f14c6016963e6c215`. Vérifie cette provenance et le réseau contre `development_registration.json`. Si tu pars d’une copie du projet déjà présente, établis sa correspondance avec l’archive avant de t’en servir.

L’exécution d’origine utilise **Linux**, **Python 3.12.14**, **SUMO et libsumo 1.25.0**, **NumPy 2.3.5**, **pandas 2.2.3** et **scikit-learn 1.8.0**. Utilise de préférence l’environnement d’origine ou un environnement Linux reproduit avec les dépendances épinglées. Sur Windows, WSL est adapté au script archivé, qui importe le module POSIX `resource`. Tu peux utiliser un environnement Conda compatible via `conda run` si le terminal le permet. Vérifie les versions réellement chargées et enregistre le chemin du Python utilisé.

Reprends la logique de `development.py` et appelle `src.simulation.safe_execute` dans un lanceur dédié à l’extension. Les contextes de `run.py main` appartiennent à un autre protocole. Les réglages statistiques à appliquer à l’extension sont définis en section 4.

## 2. Rejoue D014 pour contrôler la reproductibilité

Rejoue **D014**, graine **8101**, avec **SP, DTT et TECO10**. Le contexte est à **1 200 véh/h**, avec restriction centrale **C**, ratio de vitesse **0,35**, priorité à l’axe **Arterial** et débit de fond **200 véh/h par flux**. Utilise le manifeste archivé `demand/q1200_b200_s8101.json`. Les trois entrées historiques se trouvent dans `results/development/` et utilisent la même empreinte de demande.

| Politique | Identifiant de rejeu historique | Effectif primaire | Temps moyen (s/véh) | CO₂ moyen (g/véh) | P95 (s) |
|---|---|---:|---:|---:|---:|
| SP | `D014__s8101__SP` | 611 | 423.294599 | 1193.598741 | 487.0 |
| DTT | `D014__s8101__DTT` | 611 | 426.186579 | 1122.701438 | 822.0 |
| TECO10 | `D014_a10__s8101__TECO` | 611 | 363.512275 | 970.938314 | 657.5 |

Exécute le rejeu dans un nouveau dossier pour éviter que `safe_execute` lise un ancien `summary.json` comme résultat. Compare les valeurs complètes à `development_runs.csv` et aux résumés archivés. Contrôle la cohorte, le retard d’insertion, les arrivées, les collisions, les téléportations et la comptabilité du CO₂. Le tableau fournit des repères arrondis. Enregistre les écarts et leur diagnostic.

Si le rejeu révèle une divergence matérielle, vérifie les versions, les manifestes, les plans de feux, la restriction et le réseau. Lance la campagne complète une fois ce problème résolu. Si un composant d’exécution est inaccessible, prépare les scripts, la matrice et les prédictions à partir de l’archive, puis signale précisément le composant manquant et l’avancement.

## 3. Prépare les 144 simulations

| Facteur | Valeurs |
|---|---|
| Demande principale | **1 080 et 1 320 véh/h** |
| Configuration de restriction | `None`, `U`, `C`, `L`, avec les ratios existants **1,0** et **0,35** |
| Plan de feux | `Balanced` et `Arterial` |
| Politique simulée | **SP, DTT, TECO10** |
| Graines appariées | **8201, 8202, 8203** |

La matrice contient **2 × 4 × 2 = 16 contextes**, puis **16 × 3 × 3 = 144 simulations**. Les nouvelles graines sont distinctes des trois graines historiques 8101–8103. Pour chaque combinaison demande–graine, utilise le générateur d’origine et partage le même manifeste entre les politiques. Associe tous les résumés à leur contexte physique. Pour TECO10, le moteur attend **`policy="TECO"`** et **`allowance=0.10`**. Utilise un identifiant de variante unique dans le fichier brut et le même `base_context` pour les trois politiques.

Applique les réglages physiques archivés, dont le réseau, les itinéraires autorisés, le profil de trafic de fond, les deux plans de feux, la restriction de 600 à 1 200 s, la fenêtre d’observation de 60 s et la cohorte mesurée des demandes entre 600 et 2 400 s. Le temps de trajet comprend le retard d’insertion. Le CO₂ à l’échappement est mesuré dans le réseau. Les trois politiques utilisent la même définition de cohorte.

Génère la matrice et vérifie les effectifs, les identifiants et les empreintes d’entrée avant d’exécuter. Utilise des processus frais par simulation selon le modèle de `development.py`, avec une parallélisation compatible avec la machine. Préserve les journaux des tentatives. À la reprise, réutilise uniquement les résumés validés de cette campagne qui correspondent aux mêmes entrées. Compte chaque couple contexte–politique–graine une seule fois.

## 4. Fige les sélecteurs avant d’observer les résultats

Dans les 432 résultats historiques, prends **SP, DTT et TECO10** sur les **24 contextes**. Vérifie les **216 runs** correspondants et calcule d’abord les moyennes des trois graines pour chaque couple contexte–politique. Le score utilise les mêmes références fixes de temps et de CO₂ pour tous les sélecteurs et tests. Elles sont les moyennes des **72 couples contexte–politique historiques**, avec un poids égal par couple. Les valeurs de contrôle sont **542.8443345247481 s** et **1263.5148273965992 g**.

| Méthode | Construction |
|---|---|
| **DTT fixe** | Sélectionne le meilleur choix fixe sur les 24 contextes historiques pour le score à poids égaux. Le résultat attendu est DTT. |
| **R2 original** | Choisit entre SP et DTT. Utilise le seuil de 960 véh/h en `Balanced` et 1 440 véh/h en `Arterial`. SP à la borne ou en dessous, DTT au-dessus. |
| **R4 complet** | Ajuste une fois l’arbre à six sorties sur les 24 anciens contextes. Sélectionne la politique de coût prédit minimal parmi SP, DTT, TECO10. |
| **R4 avec SP et DTT** | Utilise exactement le même arbre ajusté et les mêmes prédictions. Restreins le choix final aux colonnes SP et DTT. |
| **Règle simple à trois politiques** | Pour chacun des deux plans et des trois intervalles de demande, choisis la politique de plus faible coût moyen historique parmi SP, DTT, TECO10. Utilise les seuils 960 et 1 440 véh/h pour former les intervalles. La règle donne un choix par cellule plan–intervalle, appris sur les seuls contextes historiques. |

Pour R4, utilise `DecisionTreeRegressor(max_depth=3, min_samples_leaf=2, random_state=0)`. Ordonne les contextes par identifiant historique. Les variables avant départ sont **demande / 1000**, les indicatrices de restriction dans l’ordre **None, U, C, L**, puis l’indicatrice **Balanced**. Ajuste les trois temps divisés par la référence de temps, suivis des trois émissions divisées par la référence de CO₂, dans l’ordre **SP, DTT, TECO10**. Le coût prédit est la moyenne à poids égaux des deux sorties normalisées de la politique. En cas d’égalité pour une décision, applique l’ordre **SP, DTT, TECO10**.

Garde une trace datée de l’ajustement, des signatures des données et de la configuration, des références, des politiques prédites sur les 16 cas et du périmètre de la comparaison. Les demandes ont été choisies à partir des décisions calculées sur les données historiques. Les données nouvelles servent ensuite au test.

Les décisions ci-dessous ont déjà été recalculées sur les 24 anciens contextes. Elles servent de contrôle de l’encodage et de l’ajustement avant l’exécution des simulations. Compare-les à tes sorties et explique tout écart.

| Sélecteur | `Balanced`, aux deux demandes | `Arterial`, aux deux demandes |
|---|---|---|
| R2 original | DTT | SP |
| R4 avec SP et DTT | DTT | SP |
| R4 complet | DTT | TECO10 |
| Règle simple à trois politiques | DTT | TECO10 |

Ces choix valent pour les quatre configurations de restriction à chaque demande. Huit cas mettent donc directement en jeu la valeur de l’accès à TECO10. Les deux méthodes à trois politiques peuvent aboutir aux mêmes performances parce qu’elles sélectionnent la même politique dans chaque cas testé.

## 5. Exécute et contrôle la matrice

Après le contrôle D014 et l’enregistrement des prédictions, lance les 144 nouvelles simulations. Reprends les contrôles de validité du moteur archivé. Vérifie notamment les véhicules attendus et arrivés, les collisions et téléportations, le bilan et la formule d’émissions, le caractère fini des mesures et la cohérence des cohortes au sein de chaque bloc apparié. Pour les trajets incomplets, conserve les journaux et les effectifs et documente le problème. Un incident temporaire peut être rejoué avec les mêmes entrées. Le journal doit permettre d’associer chaque résultat validé à une seule entrée de la matrice.

Contrôle le nombre de contextes, de graines et de politiques après exécution. Une comparaison sur la matrice complète requiert tous les blocs appariés. Si une partie reste inexploitable après diagnostic, indique le nombre exact de blocs disponibles et identifie le résultat comme partiel.

## 6. Mesure la contribution scientifique

Pour un contexte `c` et une politique `p`, calcule `J(c,p) = 0.5 * T(c,p) / Tref + 0.5 * CO2(c,p) / CO2ref`, à partir du temps et du CO₂ moyens sur les trois graines. Le regret d’un sélecteur qui choisit `p` est `J(c,p) − min(J(c,SP), J(c,DTT), J(c,TECO10))`. Le meilleur choix observé est une référence rétrospective construite sur les trois politiques simulées.

1. **Valeur de TECO10.** Sur les huit contextes en priorité à l’axe, calcule l’écart apparié `J(SP) − J(TECO10)`, par graine puis par contexte. Une valeur positive favorise TECO10. Donne le signe et l’ampleur par demande et restriction, en plus des différences de temps et de CO₂ exprimées en unités physiques.
2. **Effet du portefeuille.** Compare R4 avec et sans TECO10 avec le même arbre. Compare aussi R2 et R4 lorsqu’ils ont tous deux accès à SP et DTT. Cette comparaison rattache les différences observées au choix autorisé ou à la décision effectivement prise.
3. **Valeur d’une règle simple.** Compare la règle à trois politiques et R4 complet sur les 16 cas. Indique leurs choix, le nombre de concordances et le regret observé. Si leurs choix coïncident, explique ce que cette équivalence implique pour le choix de politique sur le banc d’essai.
4. **Gain par rapport à la politique fixe.** Rapporte le regret moyen à poids égal par contexte, les contextes au meilleur coût observé et les écarts par plan de feux. Donne la dispersion des différences sur les trois graines comme indication descriptive. Utilise la demande et la restriction pour expliquer les cas où les politiques divergent. Réserve le P95 et le retard d’insertion aux diagnostics physiques, avec la même définition qu’à l’origine.

Résume séparément les résultats complets sur les **16 contextes** et la comparaison ciblée sur les **8 contextes de priorité à l’axe**. Réserve la conclusion à une validation sur des demandes intermédiaires, dans le réseau et les conditions testés. Décris honnêtement les gains, les égalités ou les pertes, y compris les cas qui contredisent l’hypothèse. Les trois graines sont des répétitions d’un contexte et les véhicules partagent une même réalisation du trafic.

## 7. Livrables et réponse finale

Place tout dans **`tors26_extension_intermediate_demand/`** ou un emplacement équivalent que tu peux indiquer précisément. Livre les éléments suivants.

- Un plan de campagne et un manifeste reproductible contenant les versions, les hashes, les entrées, les prédictions avant test, le contrôle D014 et la commande de relance.
- Un CSV des **144 runs** et un tableau des coûts, décisions et regrets par contexte. Inclue les données nécessaires pour lire les écarts appariés et les statuts d’exécution.
- Une figure pour l’article montrant **l’écart SP–TECO10 sous priorité à l’axe**, par demande et restriction. Indique la ligne d’égalité et les trois répétitions appariées.
- Une synthèse courte en français pour moi et un paragraphe de résultats en anglais pour l’article, rédigé à partir des mesures disponibles.

Dans ta réponse, donne le **nombre de simulations validées**, le résultat du rejeu, l’emplacement des fichiers et ce que l’expérience permet de conclure sur **TECO10**, **la règle simple** et **R4**. En cas de blocage, indique le point exact et les fichiers déjà préparés.
