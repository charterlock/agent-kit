# Rôles de la carte et problèmes qu'elle résout

Ce fichier répond à deux questions : **à quoi sert une carte dans une organisation** (p. 35-41) et **quels maux de planification elle dissout** (p. 42-46). C'est la partie argumentaire du livre ; la partie méthode est dans `05-construire-la-carte.md`.

## 1. La position du livre : entre deux mondes

Adzic situe la méthode entre deux familles qui ne se parlent pas (p. 37) :

| Famille | Ce qu'elle fait bien | Ce qui lui manque |
|---|---|---|
| Ingénierie des exigences orientée buts | donne une vue d'ensemble, part des objectifs | s'arrête à la phase amont ; là où les techniques de spécification classiques commencent |
| Livraison itérative et lean startup | intègre l'apprentissage de la livraison dans le périmètre | manque de vue d'ensemble ; les plans itératifs restent myopes |

La carte « fait le pont » : elle permet la planification stratégique et la vue d'ensemble, tout en restant un support d'apprentissage par la livraison et de gestion de roadmap (p. 37). Elle représente le périmètre d'une façon qui peut **évoluer, être repriorisée, grandir et rétrécir** quand les opportunités de marché ou les connaissances changent.

## 2. Trois rôles

Le livre distingue trois usages, chacun avec ses **conditions d'emploi** — ce sont ces conditions qui rendent le rôle opérationnel.

### 2.1 Planification stratégique (p. 38-39)

**Usage** : engager des experts métier et techniques seniors au début d'un module produit ou d'un jalon projet, pour créer une compréhension partagée du périmètre — pas d'un point de vue technique, mais métier. Les techniques de réunion visuelle garantissent que les décideurs partagent les hypothèses clés, ce qui aligne tout le monde sur la vision.

**Effet secondaire documenté** : la structure de la carte facilite une bonne discussion et permet au groupe de profiter de la sagesse des foules. Cela fait souvent découvrir des **quick wins** et des alternatives moins chères et plus rapides que les suggestions initiales, pour les mêmes résultats (p. 38).

**Conditions** :

- des **objectifs stratégiques** — « impact mapping is not applicable to maintenance mode projects » (p. 38) ;
- la participation de **décideurs seniors et d'experts techniques seniors** (p. 39).

### 2.2 Définir la qualité (p. 39-40)

**Usage** : la carte montre les impacts que les livrables techniques sont censés produire, du point de vue métier. Cette visualisation définit la qualité attendue au niveau global et garantit que tout le monde partage la même compréhension.

**Le renversement du rôle des tests.** « Le rôle des tests devient de prouver que les livrables soutiennent les comportements d'acteurs désirés, au lieu de comparer des fonctionnalités logicielles à des attentes techniques » (p. 39). Et la conséquence, dure : un livrable qui ne soutient aucun impact, même s'il fonctionne correctement d'un point de vue technique, **est un échec** et doit être traité comme un problème, amélioré ou retiré.

**Conditions** :

- accord sur le fait que le but des livrables est de soutenir des changements de comportement ;
- accord sur des **métriques** qui expriment les attentes des parties prenantes pour ces changements (p. 40).

### 2.3 Gestion de roadmap (p. 40-41)

**Usage** : la carte communique le périmètre, les objectifs et les priorités, mais aussi les hypothèses **à deux niveaux** :

1. un livrable produira un changement de comportement d'un acteur, donc un impact ;
2. une fois l'impact atteint, l'acteur contribuera aux objectifs globaux.

**Ce que cela permet** : une fois un livrable livré, on mesure le changement réel de comportement et l'impact sur l'objectif, puis on réévalue la stratégie — continuer sur la même partie de la carte ou aller ailleurs (p. 40).

**Conditions** :

- accord sur le fait que le but est d'atteindre un objectif business, pas de livrer un périmètre préétabli ;
- des releases fréquentes et itératives pour mesurer le progrès ;
- accord sur des métriques qui expriment les attentes pour l'objectif central (p. 41).

## 3. Cinq problèmes que la carte résout

Le livre présente cela comme la caractéristique unique de la méthode : résoudre rapidement des problèmes de planification et de livraison courants (p. 42).

| Problème | Mécanisme de la carte | Page |
|---|---|---|
| **Scope creep** | la correspondance livrable → objectif permet de mesurer quand l'objectif est atteint et d'arrêter ; une fois l'impact obtenu, on arrête les autres idées de cette zone | 42-43 |
| **Mauvaises solutions** | le livrable est remis dans le contexte de l'objectif : une solution qui cherche un problème, ou qui sert un autre objectif, se voit immédiatement ; les livrables groupés par impact rendent le sur-dimensionnement visible | 43 |
| **Fonctionnalités chéries** (*pet features*) | une fonctionnalité qui ne soutient aucune activité désirée ne trouve aucune place sur la carte ; on peut l'écarter ou la reporter | 44 |
| **Hypothèses fausses** | les hypothèses sont montrées, donc suivies et validées ; si l'opportunité de marché change, on sait ce qui n'est plus pertinent | 44 |
| **Priorisation ad hoc** | les fonctionnalités sont mises en contexte des impacts de comportement, ce qui permet aux parties prenantes de relier une fonctionnalité au bénéfice et de décider quel impact soutenir d'abord, ou quel acteur satisfaire d'abord | 45-46 |

Deux précisions du texte méritent d'être conservées :

- **Sur le sur-dimensionnement** : parce que les livrables sont groupés par impact, « il est facile d'argumenter que des solutions plus complexes devraient être écartées ou au moins reportées jusqu'à ce que les suggestions plus simples soient prouvées fausses » (p. 43).
- **Sur les grandes organisations** : la carte sert aussi à communiquer la vue d'ensemble à de nombreuses parties prenantes qui doivent coordonner leurs décisions, ce qui aligne les attentes et permet des arbitrages entre départements (p. 46).

## 4. Ce que ces rôles exigent, et ce qu'ils excluent

| Rôle | Ce qu'il faut avoir | Ce qu'il ne faut pas attendre |
|---|---|---|
| Planification stratégique | objectifs stratégiques ; décideurs et experts seniors | un plan de projet détaillé ; un usage sur un projet en maintenance |
| Définition de la qualité | accord sur le but comportemental des livrables ; métriques d'impact | une définition technique de la qualité ; un test qui compare aux spécifications |
| Gestion de roadmap | accord sur l'objectif plutôt que le périmètre ; releases fréquentes ; métriques d'objectif | un engagement de périmètre ; une roadmap figée |

## 5. Ce que ce fichier ne dit pas

Le livre ne décrit **aucun modèle de gouvernance** : qui convoque la séance, qui arbitre en cas de désaccord entre décideurs, comment la carte s'insère dans un portefeuille. Il ne traite pas non plus le cas où les décideurs refusent de venir : il dit seulement que sans eux l'exercice est « à peu près inutile » (p. 110).
