# Objectifs, mesures et plan adaptatif

Ce fichier traite les deux conditions de réussite d'une carte : un objectif qui mérite d'être poursuivi, et des mesures qui permettent de savoir si on l'atteint. Il couvre aussi la raison pour laquelle une carte est un plan **adaptatif** et non un engagement de périmètre.

## 1. Livrer un objectif business, pas des fonctionnalités

Adzic part d'un constat chiffré : rien qu'en 2004, les organisations commerciales de l'Union européenne ont perdu **142 milliards d'euros** sur des projets IT ratés, principalement par mauvais alignement avec les objectifs business ou parce que la stratégie est devenue obsolète pendant la livraison (p. 5). Le coût est comparable à celui du programme de la Station spatiale internationale, ou à presque deux fois le programme Apollo.

Vient ensuite une recherche de sept ans sur des entreprises européennes. John McManus et Trevor Wood-Harper listent les cinq premières causes d'échec des projets IT (p. 47) — dans l'ordre du livre, qui ne les classe pas :

| # | Cause | Traduction |
|---|---|---|
| 1 | Business reasons | raisons métier |
| 2 | Business strategy superseded | stratégie devenue obsolète |
| 3 | Business processes change (poor alignment) | processus métier changés, alignement insuffisant |
| 4 | Poor requirements management | gestion médiocre des exigences |
| 5 | Business benefits not clearly communicated or overstated | bénéfices mal communiqués ou surestimés |

La conclusion d'Adzic : les pratiques courantes de gestion d'objectif et de communication des exigences échouent à produire des résultats métier (p. 48).

**L'argument militaire.** Des études sur des commandants et chefs de section de chars de l'armée américaine montrent que donner les réponses au « quoi » et au « comment » ne prépare pas une équipe à réagir à un problème imprévu. Expliquer le « pourquoi » et le « à quoi faire attention » est plus utile dans un paysage qui bouge vite (p. 48). Or c'est exactement ce que communiquent la plupart des modèles d'exigences : le quoi et le comment, pas le pourquoi.

**Le précédent Berkun.** Chez Microsoft, sur le programme Excel, Scott Berkun a obtenu des parties prenantes une limite au nombre d'objectifs business par release, puis a éliminé le périmètre superflu en exigeant que chaque fonctionnalité référence une exigence qu'elle satisfait, et chaque exigence l'objectif qu'elle soutient (p. 48). Cela permettait de décider quelles fonctionnalités garder, lesquelles reprioriser quand les objectifs changent et lesquelles sont critiques.

**Ce que la carte ajoute.** Le mapping de Berkun relie fonctionnalités et objectifs **au début** d'un projet. La carte maintient une roadmap **dynamique** : les hypothèses sont visibles, donc on peut changer de direction quand elles sont prouvées ou réfutées (p. 49). L'exemple fil rouge du livre :

1. Le livrable « invitations semi-automatisées » existe pour soutenir l'impact « les joueurs invitent leurs amis ». C'est une hypothèse : livrer la fonctionnalité changera le comportement.
2. Une fois livré, on mesure. Si les joueurs invitent, on continue d'investir dans cette branche ; sinon, on arrête, on analyse, on essaie autre chose pour les invitations (p. 49).
3. L'hypothèse de niveau supérieur est testée de la même façon : si les invitations partent mais que les amis ne viennent pas au rythme attendu, « construire plus de façons d'envoyer des invitations serait une erreur » ; il faut repenser la stratégie (p. 50).

**Conséquence sur le travail en cours.** En reliant livrables et objectif, la carte renforce l'argument de **limiter le nombre d'objectifs et d'impacts traités simultanément**, en accord avec l'idée de travail en cours limité du lean (p. 50).

## 2. Rendre l'objectif mesurable

« Dire qu'on se concentre sur un objectif business ne suffit pas : il faut savoir qu'on se concentre sur le bon » (p. 51). Beaucoup de projets échouent non parce qu'ils n'ont pas d'objectif, mais parce que l'objectif est vague, entre en conflit avec d'autres, ou n'est pas livrable par le groupe chargé de le réaliser.

Adzic reprend SMART de Berkun — Specific, Measurable, Action-oriented, Realistic, Timely (p. 51) — et désigne la **mesurabilité** comme l'élément clé : si un objectif est mesurable, les autres éléments se fixent plus facilement.

L'exemple qui fait comprendre pourquoi : « plus d'utilisateurs » n'est pas un objectif. La solution qui apporte **50 % d'utilisateurs en un an** est probablement très différente de celle qui en apporte **200 % en deux mois** (p. 51-52). Dès qu'on s'accorde sur le combien et le quand, il devient possible de savoir si c'est livrable. Adzic dit avoir arrêté plusieurs projets « death march » avant leur démarrage en appliquant ce test (p. 52).

Tom Gilb (*Competitive Engineering*) est la référence pour établir des mesures précises. Le livre en donne une version simplifiée en **cinq points**, reprise à l'étape de préparation 2 (p. 83-84) :

| Point | Nom Gilb | Question |
|---|---|---|
| 1 | *scale* | qu'est-ce qu'on mesure ? |
| 2 | *meter* | comment le mesure-t-on ? |
| 3 | *benchmark* | quelle est la situation aujourd'hui ? |
| 4 | *constraint* | quelle est la valeur minimale acceptable, le point d'équilibre pour l'investissement ? |
| 5 | *target* | quelle est la valeur visée ? |

L'intérêt de discuter ces cinq points pour plusieurs impacts est de rendre la livraison plus focalisée : on peut comparer « réduire les coûts IT » et « augmenter le nombre de joueurs » et argumenter qu'une légère hausse des coûts IT est acceptable si le nombre de joueurs augmente significativement (p. 84). Le livre conseille de **tout contester**, en particulier les cibles et les contraintes, et de vérifier que les cibles sont réalistes dans le délai alloué.

Un effet observé : dans un atelier, une liste initiale d'une vingtaine d'objectifs est tombée à trois après discussion des mesures et des cibles — « ils n'étaient pas si importants » (p. 84).

## 3. Éviter les métriques de vanité

Deux avertissements, tous deux repris de lectures extérieures :

- **Douglas Hubbard** (*How to Measure Anything*) : la tendance psychologique est de suivre ce qui est facile à mesurer plutôt que ce qui éclaire une décision. L'information n'a de valeur que si elle **réduit l'incertitude d'une décision**, et « la valeur d'une mesure est souvent inversement proportionnelle à l'attention qu'elle reçoit » (p. 52-53).
- **Eric Ries** (*Lean Startup*) : les **vanity metrics** n'existent que pour faire plaisir ; il faut des métriques qui mènent à une action (p. 53).

La carte aide à construire des métriques actionnables parce qu'elle oblige à formuler un impact sur le comportement d'un acteur **et** la façon de l'observer (p. 53).

## 4. Deux niveaux de métriques

Le livre reprend James C. Scott (*Seeing Like a State*) : il existe deux niveaux de mesure en conflit (p. 53-54).

| Niveau | À qui elle sert | Risque |
|---|---|---|
| Métrique de contrôle externe | aux personnes extérieures au processus, pour comprendre et contrôler | rendre le système illisible pour ceux qui le vivent ; optimiser la quota contre l'objectif |
| Métrique interne | aux personnes affectées par le processus, pour ce qui compte pour elles | aucune visibilité extérieure |

Les exemples de Scott sont agricoles et urbains : des plans de fermes découpés en rectangles sur le papier, mais traversés par des rivières et des marais dans la réalité ; des cultures choisies pour la quota, pas pour le rendement ou la survie. « Des projets à forte métrique externe peuvent échouer quand les gens concernés se concentrent sur l'atteinte des quotas même si cela nuit aux objectifs globaux » (p. 54).

**L'usage que la carte permet.** La mesure de l'objectif sert à contrôler la livraison et à la rendre compréhensible de l'extérieur ; les mesures associées aux impacts d'acteurs servent à exprimer ce qui compte pour les gens à l'intérieur (p. 54). Les métriques d'objectif ne deviennent donc pas une fin en soi, parce que la carte garde visibles les impacts qui les produisent.

## 5. Plan adaptatif

Le constat de Scott : les grands plans initiaux survivent rarement au contact du réel, à cause des variations individuelles et de la connaissance locale ; « trop d'inconnues en urbanisme rendaient toute solution problématique ou exigeaient des hypothèses héroïques » (p. 55). Adzic transpose : un plan logiciel détaillé d'avance survit rarement, à cause du paysage technique changeant et des objectifs individuels des personnes impliquées.

La carte permet de faire ces hypothèses héroïques **en les rendant visibles** : elle fournit la base du retour d'information sur ces hypothèses, donc on peut les contrôler et adapter le plan (p. 55).

**La méthode Palchinsky**, reprise de Tim Harford (*Adapt*) (p. 56) :

| Principe | Signification | Ce que la carte apporte |
|---|---|---|
| Variation | chercher de nouvelles idées, essayer de nouvelles choses | l'étape 2 force la production d'alternatives |
| Survivability | essayer à une échelle où l'échec est survivable | les livrables sont découpés en petits morceaux |
| Selection | chercher le retour d'information et apprendre de ses erreurs | les hypothèses visibles définissent de bonnes mesures |

**Build-measure-learn.** Ries ne dit pas comment choisir les hypothèses à tester ni comment prioriser les expériences du cycle. La carte complète ce trou : elle rend les hypothèses visibles et montre la vue d'ensemble, donc on peut décider quelles expériences ont le plus de valeur et sont le plus alignées avec les objectifs de l'entreprise (p. 57). L'exemple est encore celui des invitations : on construit la fonctionnalité, on mesure le nombre d'invitations attendu sur une période, on compare aux attentes, on apprend, puis on décide de la fonctionnalité suivante. Le même cycle s'applique au niveau supérieur : améliorer les invitations, mesurer le taux d'amis invités qui deviennent joueurs, apprendre, décider où investir ensuite (p. 57-58).

## 6. Ce que ce fichier ne donne pas

- **Aucune méthode d'échantillonnage ni de test statistique.** Les cinq points de Gilb fixent une cible et un seuil, pas une procédure de mesure. Pour les seuils de test d'hypothèse en nombre de personnes : `testing-assumptions`.
- **Aucune liste de métriques par domaine.** Le livre donne des exemples (conversion, joueurs actifs, coût de traitement) et un critère (lien avec l'argent), pas un catalogue.
- **Aucune règle pour arbitrer deux objectifs de poids égal.** Le livre propose de les séparer en jalons successifs (p. 86), pas de les comparer par un score.
