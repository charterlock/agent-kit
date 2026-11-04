# Pattern 2 — Spécifier en collaboration (ch. 6)

## Pourquoi collaborer

Specification by Example **ne fonctionne pas** si on écrit les documents en isolation, même en appliquant tous les autres patterns (p. 77). La collaboration construit une compréhension partagée et garantit que les différents aspects du système sont couverts.

- Des specs écrites seules laissent des détails se perdre dans la traduction (p. 19).
- À LMAX, le manque de collaboration a été la première cause d'échec : « les gens ne réalisent pas la valeur d'une conversation » (Jodie Parker, p. 78).
- Des testeurs qui écrivent les tests d'acceptation seuls produisent des tables FitNesse que les devs ne peuvent ni comprendre ni automatiser ; à l'inverse, des devs qui écrivent seuls produisent des specs trop liées au design logiciel (p. 78-79).
- Lisa Crispin : « j'aurais dû pairer avec les développeurs pour concevoir les tests ; j'écrivais trop de specs, mal automatisées » (p. 78).

**Conséquence** : une absence de collaboration sur la définition des specs et l'écriture des tests d'acceptation garantit des tests coûteux à maintenir (p. 78).

## Les modèles de collaboration

Du plus lourd au plus léger (p. 79-85) :

- **Grands workshops toutes équipes** — *quand on démarre*. Exercices intensifs d'exploration de scope et de domaine, qui assurent une compréhension partagée (p. 79).
- **Petits workshops (« Three Amigos »)** — un représentant business, un dev, un testeur (p. 79-81). C'est le modèle à la fois le plus cité et le plus proche du trou « BDD moderne » que ce livre vient combler.
- **Pair-writing** — un binôme écrit la spec (p. 81).
- **Revue fréquente des tests par les devs avant l'itération**, **conversations informelles**, **réunions d'introduction** (p. 81).
- **Préparation détaillée en amont**, **revue des stories tôt**, **seulement des exemples initiaux** (p. 81).

Le choix dépend du contexte (p. 82-85) : un domaine qui exige des clarifications fréquentes → ateliers ; un produit mature → plus léger ; des analystes qui écrivent les tests → autre modèle ; des business stakeholders disponibles → encore autre.

## Préparer la collaboration

- **Impliquer les stakeholders**, même à distance (p. 87-89).
- Quand les analystes/experts domaine sont un goulot, ne pas les laisser bloquer (p. 90).
- **Ne pas entraver la discussion en sur-préparant** : préparer seulement les exemples initiaux, pas une spec complète à faire valider (p. 92). La sur-préparation fige la discussion au lieu de l'ouvrir.

## Choisir un modèle

Le résumé du chapitre (p. 93) : il n'y a pas un modèle unique ; les équipes combinent selon leur contexte, leur maturité et la disponibilité des stakeholders. Le point non négociable, quel que soit le modèle, est **la présence conjointe du business, du dev et du test** au moment où la spec se définit.
