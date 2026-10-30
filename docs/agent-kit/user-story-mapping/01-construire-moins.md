# Construire moins — pourquoi la découpe commence par un résultat

Chapitres 2 et 3 (p. 21-50). Patton part d'un constat qu'il refuse de documenter par des chiffres et assume comme une absolue : **« There's always more to build than you have people, time, or money for. Always. »** (p. 21). La découpe n'est donc pas une technique de planification parmi d'autres ; c'est la réponse à une contrainte permanente.

## 1. La carte sert d'abord à voir des trous

L'exemple d'ouverture est Globo.com, groupe média brésilien qui ne peut pas décaler une Coupe du monde ni des Jeux olympiques (p. 21-22). Huit équipes de trois entités arrivent avec huit backlogs priorisés séparés, donc illisibles ensemble : « they were about to fall into the flat backlog trap » (p. 22).

Le récit de Patton : une fois les backlogs réorganisés en une seule carte, les équipes voient **ce qui manque** — les dépendances invisibles, le travail intercalaire que personne n'avait réclamé (p. 25).

> « Every time we do this we find holes. We find things that we thought another team should be taking care of, but it didn't know. » (p. 25, propos rapportés)

Deux conséquences, et la seconde est la thèse du chapitre :

1. Une carte qui produit « trop de travail » n'est pas un échec : elle révèle maintenant ce qui aurait mordu plus tard (p. 26).
2. Le vocabulaire de gestion de projet appelle cela du *scope creep*. Patton refuse : **« Scope doesn't creep; understanding grows. »** (p. 26).

**Erreur à ne pas répéter** : traiter l'apparition de travail comme une faute de l'équipe ou du demandeur. Si le trou était là avant, le nier ne le supprime pas ; il le déplace après l'engagement de date.

## 2. Le résultat décide de ce qui est dedans

Face aux huit backlogs, la question qui débloque n'est pas « que peut-on couper ? » mais « à quoi doit ressembler la réussite, et pour qui ? » (p. 27). Patton formule la règle :

> « Focus on what you hope will happen outside the system to make decisions about what's inside the system. » (p. 27)

Globo visait l'élection brésilienne : les visiteurs, les annonceurs et la maison mère devaient voir un site d'actualité moderne, rapide sur les résultats en temps réel. Les feuilletons et le sport pouvaient attendre. La première tranche est née de ce choix, pas d'un vote sur des fonctionnalités.

Deux énoncés à garder ensemble :

> « Focus on outcomes—what users need to do and see when the system comes out—and slice out releases that will get you those outcomes. » (p. 28)

> « Focusing on specific target outcomes is the secret to prioritizing development work. » (p. 29)

Et l'inverse, qui explique la plupart des réunions de priorisation qui n'aboutissent pas : sans résultat cible, **la priorisation est presque impossible** (p. 29).

### Output et outcome, dans les mots du livre

Le remplacement du système de gestion de contenu est l'**output** — ce que l'équipe livre. Ce qui devait en résulter pour les lecteurs de l'élection est l'**outcome** (p. 29-30). Découper l'output en morceaux d'output donne un plan de construction ; découper vers un outcome donne une tranche livrable.

> « Behind outcomes are specific behavior changes for specific people engaged in specific activities. » (p. 30)

C'est la phrase qui relie Patton à `mapping-desired-behavior-impacts` et à `framing-outcomes` : un résultat sans acteur ni comportement observable n'est pas un résultat, c'est un slogan.

**Conséquence opérationnelle** : choisir un outcome oblige à abandonner des utilisateurs. Globo laisse dehors les amateurs de feuilletons et de sport (p. 30). Une tranche qui prétend servir tous les acteurs à la fois n'est pas une tranche.

## 3. Les trois définitions du MVP

Patton constate que le terme est utilisé avec des sens différents dans la même réunion (p. 33), puis en donne trois : une mauvaise, deux bonnes.

### La mauvaise

> « Minimum viable product is not the crappiest product you could possibly release. » (p. 33)

Il vise explicitement la rationalisation : « quelqu'un pourrait l'utiliser » alors que personne ne **choisirait** de l'utiliser. Sur Globo, cette définition aurait nui à la marque plus qu'une absence de release (p. 33).

### La bonne, côté produit

> « The minimum viable product is the smallest product release that successfully achieves its desired outcomes. » (p. 33)

Puis, parce que la plupart des équipes ajoutent une capacité à un produit existant plutôt que de créer un produit :

> « The minimum viable solution is the smallest solution release that successfully achieves its desired outcomes. » (p. 34)

Le mot *minimum* est subjectif, et Patton impose de dire **à qui** : « it's not you » (p. 33). Le minimum se mesure du point de vue des clients et des utilisateurs, sur ce qu'ils doivent accomplir.

### La bonne, côté apprentissage

> « A minimal viable product is also the smallest thing you could create or do to prove or disprove an assumption. » (p. 35)

Cette définition vient de Ries et déplace l'objet : le premier « produit » peut être une expérience, pas un produit (p. 35). Elle autorise une tranche qui n'est pas livrable au marché mais qui répond à une question.

### Ce que les trois définitions ont en commun

Aucune ne définit le minimum par un nombre de fonctionnalités. Toutes le définissent par un **effet attendu** : un résultat atteint, ou une hypothèse tranchée. C'est ce qui rend la découpe testable.

## 4. Le aveu qui compte : « We're just guessing »

Après avoir donné sa définition préférée, Patton écrit la phrase que la plupart des méthodes cachent :

> « When we slice out a bunch of software functionality and call it a minimum viable solution, we don't really know if it is. » (p. 34)

Puis il liste ce qu'on devine : ce que les clients achèteront, ce que les utilisateurs choisiront, s'ils sauront s'en servir, ce qui est faisable dans le temps imparti, et **combien** suffira pour les satisfaire (p. 34). Deviner trop bas rate le minimum ; deviner trop haut, ce que font ceux qui se couvrent, coûte trop cher et retarde l'apprentissage (p. 34-35).

**Règle de lecture** : une équipe qui présente une tranche comme « le MVP » sans nommer l'hypothèse qu'elle teste ni le résultat qu'elle vise n'a pas découpé, elle a réduit.

## 5. Construire moins que le minimum, exprès

Le cas Eric (Liquidnet, p. 37-44) montre l'ordre des opérations, et il n'est pas celui d'un backlog :

1. **Cadrer l'opportunité** avec le leadership : quelle idée, quels clients, quels utilisateurs, pourquoi eux, pourquoi nous (p. 38). « Your first story discussion is for framing the opportunity. »
2. **Valider le problème** directement auprès des clients et des utilisateurs, et constituer au passage un vivier de *development partners* (p. 39). « Validate that the problems you're solving really exist. »
3. **Prototyper pour apprendre** : récits, wireframe, prototype électronique, testé avec des utilisateurs (p. 40). « Prototype and test with users to learn whether your solution is valuable and usable. »
4. **Construire moins que le minimum**, et le montrer uniquement aux partenaires de développement (p. 41-42). Le premier jet n'est pas à vendre et n'est pas à montrer au marketing.
5. **Mesurer l'usage réel**, pas la politesse : « people are polite » (p. 42). Des métriques simples complètent les entretiens.
6. **Itérer jusqu'au viable**, jusqu'à ce que les partenaires utilisent le produit couramment et le recommandent (p. 44).

Le point contre-intuitif : Eric ne construit pas « le MVP » d'abord. Il construit **moins que le minimum**, précisément pour découvrir où est le minimum (p. 41).

> « He's purposely built something less than minimal to start with. » (p. 44)

**Refus explicite du livre** : partir du dernier prototype, le découper en parties constituantes et tout construire avant de livrer. Patton illustre par le schéma de Henrik Kniberg — la voiture livrée en roues, puis en châssis, puis en carrosserie (p. 45). À chaque release on reçoit quelque chose d'inutilisable, jusqu'à la dernière.

## 6. Ce que ce chapitre interdit

| Geste courant | Pourquoi Patton le refuse | Page |
|---|---|---|
| Couper une fonctionnalité en tâches techniques | On ne peut ni l'utiliser ni l'évaluer avant la fin | p. 45 |
| Appeler « MVP » une version dégradée | Ce n'est pas le plus petit produit qui atteint le résultat, c'est le moins cher à produire | p. 33 |
| Prioriser une liste de fonctionnalités | Sans résultat cible, il n'y a pas de critère | p. 29 |
| Traiter le travail découvert comme du *scope creep* | L'entendement a grandi, le périmètre n'a pas rampé | p. 26 |
| Servir tous les utilisateurs dans la première tranche | Un outcome nomme des acteurs et en laisse dehors | p. 30 |

## 7. Ce que le chapitre laisse ouvert

- **Comment choisir entre deux outcomes également valables ?** Le livre ne tranche pas ; il renvoie à la stratégie de l'entreprise (p. 29-30).
- **Quelles métriques ?** Aucune liste. « Use metrics » (p. 153-154) sans méthode.
- **Combien de partenaires de développement ?** Aucun chiffre.
