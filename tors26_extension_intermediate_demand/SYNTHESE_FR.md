# Synthèse — extension aux demandes intermédiaires (1 080 et 1 320 véh/h)

**Exécution.**
- Les 3 rejeux D014 (graine 8101) reproduisent l'archive **à l'identique** : écart nul sur toutes les mesures, mêmes itinéraires véhicule par véhicule, 1 345 / 1 345 arrivées, aucune collision ni téléportation.
- **144 simulations sur 144 sont validées**, réparties en 16 contextes × 3 politiques × 3 graines appariées (8201–8203) :
  - 48 blocs appariés, avec une cohorte identique entre politiques dans chaque bloc ;
  - les 6 manifestes de demande correspondent à leurs empreintes ;
  - bilans de masse et formule d'émission dans les tolérances.
- Les sélecteurs ont été figés **avant** les simulations, depuis la table canonique, avec scikit-learn 1.8.0. Ils sont identiques à `predictions_archive.csv` sur les 16 cas.

**TECO10 en priorité à l'axe (8 contextes).**
- Dans **6 contextes sur 8**, SP et TECO10 donnent des résultats **identiques**, sans restriction, avec restriction haute ou avec restriction basse, aux deux demandes : TECO10 choisit le même itinéraire que SP. L'écart vaut 0 pour chaque graine.
- La différence n'apparaît qu'avec la **restriction centrale**, et elle change de signe :
  - à **1 080 véh/h** (E006), TECO10 est **moins bon** que SP sur les trois graines. J(SP) − J(TECO10) = −0,054. SP est plus rapide de 28 s et émet 71 g de moins par véhicule.
  - à **1 320 véh/h** (E014), TECO10 est **meilleur** que SP sur les trois graines : +0,102, soit −33 s et −182 g. Mais **DTT** fait encore mieux (J = 0,794 contre 0,875).
- L'accès à TECO10 n'améliore donc pas la décision de façon uniforme. Il n'agit que sous restriction centrale : il coûte à 1 080 véh/h et rapporte à 1 320 véh/h.

**Effet du portefeuille, à arbre identique.**
- R4 limité à SP/DTT et R2 font les mêmes choix dans les 16 cas, donc ils ont le même regret.
- Avec TECO10, R4 complet change 8 décisions (Arterial : SP → TECO10). Sur les 16 contextes, son regret moyen passe de **0,01298 à 0,00995** (sur les 8 en Arterial : de 0,02285 à 0,01678).
- Tout le gain vient de **E014** : regret 0,0805 au lieu de 0,1828. Il est en partie annulé par **E006** : 0,0538 au lieu de 0. Dans les 6 autres cas, SP et TECO10 sont à égalité.
- En nombre de choix au meilleur coût observé, R4 complet fait légèrement moins bien : **13/16 contre 14/16**. Il gagne en regret moyen parce qu'il évite la plus grosse erreur, pas parce qu'il choisit plus souvent juste.

**Règle simple contre R4.** La règle à trois politiques (une politique par plan et par intervalle de demande) choisit **la même politique que R4 complet dans les 16 cas**. Elle a donc le même regret (0,00995 en moyenne, 13/16). Sur ce banc d'essai, ce que l'arbre apporte en accédant à TECO10 se résume à une table de six cases.

**Par rapport à DTT fixe.**
- Le regret moyen de DTT fixe est de 0,0498 sur les 16 contextes, avec 8/16 au meilleur coût.
  - En Balanced, DTT fixe est presque optimal : 0,0031, 7/8.
  - En Arterial, il est mauvais : 0,0964, 1/8. SP ou TECO10 sont nettement meilleurs dans 7 contextes sur 8.
- En Balanced, tous les sélecteurs choisissent DTT et manquent le même cas, E007 (1 080 véh/h, restriction basse), où TECO10 est le meilleur (regret 0,025).

**Diagnostics physiques (restriction centrale).**
- À 1 320 véh/h en Balanced (E013), SP fait exploser le retard d'insertion : 230 s en moyenne, contre moins de 1 s pour DTT et TECO10.
- Sous priorité à l'axe, en revanche, SP garde le P95 le plus bas dans les deux cas (368 s et 510 s, contre 622 s et 846 s pour TECO10).

**Limites.** Un seul réseau synthétique, deux demandes et trois graines par contexte : les graines sont des répétitions d'une même réalisation du trafic, et la dispersion est descriptive. Le meilleur choix observé est une référence rétrospective. Ces résultats valident les sélecteurs aux demandes intermédiaires de ce banc d'essai, rien de plus.
