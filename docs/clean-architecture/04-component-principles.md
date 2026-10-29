# Chapitres 12 à 14 — Principes de composants (p. 105-140)

Un composant est « the granule of deployment » (p. 105) : le fichier jar, le gem, la DLL, l'agrégat de binaires ou de sources qu'on déploie ensemble. Cette définition apparemment technique commande tout le reste. Ce qui se déploie ensemble se versionne ensemble (REP), se réutilise ensemble (CRP), et ne peut pas former de cycle avec ce dont il dépend (ADP).

Les six principes se répartissent en deux familles :

- **cohésion** — quelles classes mettre dans quel composant : REP, CCP, CRP (p. 112) ;
- **couplage** — quelles relations autoriser entre composants : ADP, SDP, SAP (p. 119, 126, 132).

Ce ne sont pas des règles mais des **tensions**. Martin le dit de trois façons : les principes de cohésion « tend to fight each other » (p. 116) ; l'équilibre est « almost always dynamic » et le découpage valable aujourd'hui peut ne plus l'être l'an prochain (p. 118) ; le couplage est soumis à des forces « technical, political, and volatile » (p. 119). Enfin, les métriques du chapitre 14 ne sont pas des verdicts : « a metric is not a god; it is merely a measurement against an arbitrary standard » (p. 139).

Conséquence pour un agent : il n'existe pas de diagramme de composants universel à produire. Il existe des **critères de décision** et des **signaux de dérive**.

---

## 1. Qu'est-ce qu'un composant ? (p. 105-111)

> « Components are the units of deployment. » (p. 105)

Ce sont « the smallest entities that can be deployed as part of a system » (p. 105). La forme varie : jar en Java, gem en Ruby, DLL en .NET, agrégation de fichiers binaires en compilé, agrégation de fichiers source en interprété. Le critère est constant : c'est le **granule de déploiement**.

Trois modes de déploiement coexistent (p. 105) :

| Mode | Exemple | Conséquence |
|---|---|---|
| Liés dans un exécutable unique | composants liés au build | le composant reste une unité de conception, pas de release |
| Agrégés dans une archive | `.war` | le déploiement est collectif, la release est collective |
| Déployés séparément | `.jar`, `.dll`, `.exe`, plugins | release et adoption indépendantes |

La propriété qui compte n'est pas le mode réel, mais la **capacité** : « well-designed components always retain the ability to be independently deployable » (p. 105), et donc *independently developable*. Un composant qui ne peut être déployé seul fige aussi son développement : chaque changement oblige à redéployer tout le reste.

### Pourquoi l'histoire compte

Le chapitre 12 est un récit technique, pas une nostalgie. Il explique pourquoi le composant est devenu l'unité de release.

| Époque | Contrainte | Mécanisme | Ce que cela règle | Page |
|---|---|---|---|---|
| Débuts | mémoire chère, programmes non relogeables | `origin` / `*200` : le programme est chargé à une adresse fixe ; la bibliothèque est copiée **en source** | rien : tout est recompilé ensemble, pendant des heures | 106-107 |
| Séparation | compilateur multi-passes, mémoire insuffisante | bibliothèque compilée à part, chargée à une adresse connue (2000 octal) ; table de symboles | temps de compilation ; mais l'application doit tenir entre 0000 et 1777 octal | 107-108 |
| Débordement | application et bibliothèque trop grosses | découpage en deux segments, bibliothèque déplacée vers 7000 octal | rien de durable : la fragmentation recommence | 108 |
| Relogeabilité | fragmentation permanente | binaire relogeable + loader qui ajoute l'adresse de chargement | chargement à l'adresse choisie, seulement les fonctions utiles | 108-109 |
| Liaison | bibliothèques nombreuses, bandes magnétiques | *external references* / *external definitions*, puis linking loader | résolution des symboles au chargement | 109 |
| Années 1970 | linkers trop lents (plus d'une heure) | séparation link / load : le linker produit un relogeable lié | link lent une fois, load rapide ensuite | 109 |
| Années 1980 | C, `.c` → `.o` → linker | compilation séparée, link final | turnaround à nouveau d'une heure ou plus | 109-110 |
| Mi-1990s | Moore : disques rapides, RAM bon marché, 1 MHz → 100 MHz | link en quelques secondes | Active-X, shared libraries, début des `.jar` ; naissance du plugin | 110 |

La loi de Murphy formulée par Martin résume la période : « Programs will grow to fill all available compile and link time » (p. 110). Moore finit par gagner la course, mais seulement pour un temps : la note de bas de page du livre rappelle que la loi a tenu jusque vers 2000, puis s'est arrêtée « cold » pour les fréquences d'horloge (p. 111).

Aujourd'hui, un mod Minecraft est un `.jar` déposé dans un dossier, un plugin Resharper est une DLL copiée dans Visual Studio (p. 110). Ce qui était un exploit d'ingénierie est devenu « the casual default » (p. 110-111).

### Ce que l'histoire enseigne

1. Le composant n'est défini ni par sa taille ni par sa fonction, mais par son **unité de déploiement** (p. 105).
2. La raison d'être du découpage est économique : réduire le temps de cycle, permettre à une équipe de livrer sans bloquer les autres (p. 109-110).
3. Un composant doit pouvoir être **remplacé** sans reconstruire le monde : c'est la propriété que les principes de couplage protègent.
4. La structure des composants est historique et contingente ; elle n'est pas déductible de l'organigramme fonctionnel (p. 126).

---

## 2. Cohésion — quelles classes vont ensemble (p. 112-118)

La question est posée d'emblée : « Which classes belong in which components? » (p. 112). Longtemps la réponse a été ad hoc, fondée « almost entirely on context ». Les trois principes ne donnent pas une formule, mais trois forces à équilibrer.

### 2.1 REP — Reuse/Release Equivalence Principle

> « The granule of reuse is the granule of release. » (p. 113)

Le constat de départ est celui des outils de gestion de modules — Maven, Leiningen, RVM — et de l'âge de la réutilisation (p. 113). On ne réutilise pas un composant qui n'est pas **suivi par un processus de release** et doté d'un numéro de version. La raison n'est pas seulement la compatibilité :

- les développeurs doivent savoir **quand** une nouvelle release arrive et **ce qu'elle change** ;
- il est normal d'être alerté d'une release et de décider, au vu des changements, de **rester sur l'ancienne** ;
- le processus doit donc produire notifications et documentation de release pour permettre une décision informée (p. 113).

Côté conception, le REP impose que les classes d'un composant forment un groupe cohérent, avec un thème ou un but commun, et qu'elles soient **releasables ensemble** : même numéro de version, même suivi, même documentation (p. 113).

Martin reconnaît la faiblesse de l'énoncé : dire que cela doit « make sense » pour l'auteur et les utilisateurs, c'est « waving your hands in the air » (p. 113-114). Mais les violations sont faciles à détecter : elles ne font pas sens pour les utilisateurs, et ceux-ci le savent (p. 114). Le CCP et le CRP viennent définir le principe **négativement**, en disant ce qu'il faut séparer.

### 2.2 CCP — Common Closure Principle

> « Gather into components those classes that change for the same reasons and at the same times. » (p. 114)
>
> « Separate into different components those classes that change at different times and for different reasons. » (p. 114)

C'est le SRP transposé aux composants : un composant ne doit pas avoir plusieurs raisons de changer (p. 114). La justification est un arbitrage explicite : « For most applications, maintainability is more important than reusability » (p. 114). Si le code doit changer, mieux vaut que tous les changements tombent dans **un seul** composant :

- on ne redéploie que le composant modifié ;
- les composants qui n'en dépendent pas n'ont ni à être revalidés ni à être redéployés (p. 114) ;
- la charge de release, de revalidation et de redéploiement est minimisée.

Le critère pratique : si deux classes sont si étroitement liées, physiquement ou conceptuellement, qu'elles changent **toujours** ensemble, elles appartiennent au même composant (p. 114).

Le CCP est aussi la face « fermeture » de l'OCP. La fermeture à 100 % étant impossible, elle doit être **stratégique** : on ferme les classes aux changements les plus fréquents, attendus ou déjà vécus (p. 114-115). Le CCP amplifie ce choix en réunissant les classes fermées aux **mêmes types** de changements, de sorte qu'une nouvelle exigence reste confinée à un nombre minimal de composants (p. 115).

Formule commune au SRP et au CCP : « Gather together those things that change at the same times and for the same reasons » (p. 115) — et séparer ce qui change à des moments ou pour des raisons différents.

### 2.3 CRP — Common Reuse Principle

> « Don't force users of a component to depend on things they don't need. » (p. 115)

Les classes et modules qui sont réutilisés ensemble appartiennent au même composant (p. 115). Les classes sont rarement réutilisées isolément : elles collaborent avec d'autres classes de la même abstraction réutilisable, et l'on s'attend à beaucoup de dépendances **internes** au composant. L'exemple canonique est la classe conteneur et ses itérateurs (p. 115).

Le CRP dit surtout ce qu'il ne faut **pas** mettre ensemble. Dès qu'un composant en utilise un autre, la dépendance existe au niveau des composants : utiliser une seule classe d'un composant suffit à dépendre de tout le composant (p. 115). Donc :

- à chaque changement du composant utilisé, le composant utilisateur devra probablement s'adapter ;
- même sans adaptation, il devra être recompilé, revalidé et redéployé ;
- cela vaut même s'il ne se soucie pas du changement (p. 115-116).

D'où le critère des classes **inséparables** : on veut dépendre de chaque classe du composant, ou d'aucune. « The CRP says that classes that are not tightly bound to each other should not be in the same component » (p. 116). Le CRP est plus prescriptif sur les séparations que sur les regroupements.

Le lien avec l'ISP est explicite : « The CRP is the generic version of the ISP » (p. 116). L'ISP dit de ne pas dépendre d'une classe dont on n'utilise pas toutes les méthodes ; le CRP dit de ne pas dépendre d'un composant dont on n'utilise pas toutes les classes. Les deux se résument par : « Don't depend on things you don't need » (p. 116).

### 2.4 Le triangle de tension

```
                    REP
                   /   \
             (a)  /     \  (b)
                 /       \
              CCP ------- CRP
                    (c)
```

- (a) **REP–CCP** : abandonner le CRP → trop de releases inutiles (p. 117).
- (b) **REP–CRP** : abandonner le CCP → trop de composants impactés par un changement simple (p. 117).
- (c) **CCP–CRP** : abandonner le REP → conséquence non explicitée dans le texte ; la figure 13.1 est une image, cette arête reste [texte illisible].

Les trois phrases du triangle :

1. Le REP et le CCP sont **inclusifs** — ils font grossir les composants — tandis que le CRP est **exclusif** — il les fait maigrir ; le triangle matérialise cette opposition (p. 116).
2. Chaque arête porte le **coût d'abandon du principe situé au sommet opposé**, et le livre n'en documente explicitement que deux (p. 117).
3. Le bon point n'est pas fixe : il doit répondre aux préoccupations **actuelles** de l'équipe, tout en sachant qu'elles changeront (p. 117).

### 2.5 Choisir selon la maturité

Le livre donne une chronologie type, et c'est peut-être son conseil le plus opérationnel :

- **Début de projet** : le CCP domine le REP, parce que la *develop-ability* — la facilité à faire évoluer le projet pendant qu'on le construit — compte plus que la réutilisation (p. 117).
- **Projet qui mûrit** : d'autres projets commencent à en dépendre ; le curseur glisse vers le REP (p. 117).
- **En pratique** : les projets partent du pôle où le seul sacrifice est la réutilisation, puis se déplacent vers le REP à mesure qu'ils sont réutilisés (p. 117).

La structure des composants varie donc avec le temps et la maturité. Elle a « more to do with the way that project is developed and used, than with what the project actually does » (p. 117). Conclusion du chapitre : la cohésion n'est plus « un module fait une seule chose » ; c'est un compromis dynamique entre réutilisabilité et develop-ability, et le découpage « will likely jitter and evolve » (p. 117-118).

---

## 3. Couplage — quelles dépendances autoriser (p. 119-139)

Trois principes, une même finalité : isoler la volatilité. Les forces en jeu sont « technical, political, and volatile » (p. 119), et l'équilibre est entre develop-ability et design logique.

### 3.1 ADP — Acyclic Dependencies Principle

> « Allow no cycles in the component dependency graph. » (p. 119)

**Le symptôme** est raconté avant la règle : travailler toute la journée, rentrer chez soi, revenir le lendemain et constater que « your stuff no longer works » parce qu'un collègue resté plus tard a modifié ce dont on dépend (p. 119-120). Martin l'appelle le « morning after syndrome » (p. 120).

Le phénomène est bénin sur un petit projet ; il devient cauchemardesque quand l'équipe grandit : des semaines passent sans qu'une version stable puisse être construite, chacun modifiant son code pour suivre les changements des autres (p. 120).

**La première solution historique** est le *weekly build* : quatre jours d'isolement sur des copies privées, intégration le vendredi (p. 120). Son avantage est réel — quatre jours sur cinq dans un monde isolé —, son coût aussi : la pénalité d'intégration du vendredi. À mesure que le projet grossit, l'intégration déborde sur le samedi, puis commence le jeudi, puis glisse au milieu de la semaine ; le *duty cycle* développement/intégration baisse, l'efficacité baisse, on passe au build bihebdomadaire, puis à la crise : allonger le cycle accroît le risque et fait perdre le feedback rapide (p. 120-121).

**La seconde solution** est l'ADP. On partitionne l'environnement en **composants releasables**, unités de travail d'un développeur ou d'une équipe :

- une équipe termine un composant, lui donne un numéro de release et le dépose dans un répertoire partagé ;
- elle continue à le modifier dans sa zone privée ; les autres utilisent la version **released** ;
- chaque équipe décide **quand** adopter une nouvelle release ; personne n'est à la merci des autres ;
- l'intégration se fait par petits incréments, sans point de rendez-vous unique (p. 121).

Pour que ce processus fonctionne, il faut **gérer** la structure de dépendances : « There can be no cycles » (p. 121). Un cycle réintroduit le morning after syndrome.

**Le graphe sain** est un graphe orienté acyclique (DAG) : composants = nœuds, dépendances = arêtes orientées (p. 121-122). Ses propriétés sont directement opérationnelles :

| Question | Réponse dans un DAG | Page |
|---|---|---|
| Qui est affecté par une release de `Presenters` ? | on remonte les flèches : `View` et `Main` | 122 |
| Une release de `Main` affecte-t-elle les autres ? | non : personne ne dépend de `Main` | 122 |
| Peut-on tester `Presenters` seul ? | oui, avec `Interactors` et `Entities` seulement | 122 |
| Dans quel ordre construire et publier les composants ? | de bas en haut : `Entities`, `Database`, `Interactors`, `Presenters`, `View`, `Controllers`, `Authorizer`, `Main` | 122-123 |

**Ce qu'un cycle casse.** Une nouvelle exigence fait que `User`, dans `Entities`, utilise `Permissions`, dans `Authorizer` (p. 123). Alors :

- `Database`, qui doit être compatible avec `Entities`, doit aussi l'être avec `Authorizer`, lequel dépend d'`Interactors` : la release devient beaucoup plus difficile ;
- `Entities`, `Authorizer` et `Interactors` deviennent de fait **un seul gros composant**, avec le morning after syndrome pour tous leurs développeurs (p. 123) ;
- tester `Entities` exige de construire et d'intégrer `Authorizer` et `Interactors` (p. 123) ;
- l'ordre de build devient indéterminé — « there probably is no correct order » — avec des problèmes graves dans les langages comme Java qui lisent les déclarations dans des binaires compilés (p. 124) ;
- les problèmes de build croissent « geometrically with the number of modules » (p. 124).

C'est l'explication d'un phénomène courant : pourquoi faut-il embarquer tant de bibliothèques pour tester une seule classe ? Parce que le graphe contient des cycles (p. 124).

**Briser un cycle** est toujours possible ; deux mécanismes principaux (p. 124-125) :

1. **Appliquer le DIP** : créer dans `Entities` une interface contenant les méthodes dont `User` a besoin, et la faire implémenter par `Authorizer`. La dépendance `Entities → Authorizer` est inversée, le cycle disparaît.
2. **Créer un nouveau composant** dont `Entities` et `Authorizer` dépendent tous les deux, et y déplacer la ou les classes partagées.

**Conséquence assumée** : la structure des composants est volatile. Elle « jitters and grows » avec les exigences ; il faut la surveiller en permanence, et chaque cycle brisé peut ajouter un composant (p. 125).

**Conséquence plus radicale** : « The component structure cannot be designed from the top down » (p. 125). On attend intuitivement qu'un découpage à gros grain soit une décomposition fonctionnelle de haut niveau ; c'est faux. Un diagramme de dépendances de composants n'a que très peu à voir avec la description de la fonction de l'application : c'est « a map to the buildability and maintainability of the application » (p. 126). Au début, il n'y a rien à construire ni à maintenir, donc pas besoin de carte ; la structure émerge à mesure que les modules s'accumulent.

Ce qui pilote cette émergence :

- garder les changements localisés → SRP et CCP (p. 126) ;
- **isoler la volatilité** : les changements cosmétiques de l'interface ne doivent pas toucher les règles métier, l'ajout d'un rapport ne doit pas toucher les politiques de haut niveau (p. 126) ;
- quand la réutilisation devient un enjeu, le CRP influence la composition (p. 126) ;
- quand des cycles apparaissent, l'ADP les casse et le graphe se déforme (p. 126).

Concevoir la structure avant les classes échouerait : on ignorerait la fermeture commune, on ne verrait aucun élément réutilisable, et on créerait presque certainement des cycles (p. 126).

### 3.2 SDP — Stable Dependencies Principle

> « Depend in the direction of stability. » (p. 126)

Un design ne peut pas être entièrement statique : une certaine volatilité est nécessaire pour qu'il reste maintenable (p. 126). Le CCP crée des composants sensibles à certains changements et immunisés à d'autres ; certains sont **conçus** pour être volatils, et on s'attend à ce qu'ils changent. La règle en découle :

- un composant volatil ne doit pas servir de dépendance à un composant **difficile à changer** ;
- sinon, le volatil devient lui aussi difficile à changer (p. 127).

C'est la « perversité » du logiciel : un module conçu pour être facile à changer devient difficile à changer dès que quelqu'un « simply hangs a dependency on it », sans qu'une seule ligne de son code change (p. 127).

**Stabilité ne veut pas dire fréquence de changement.** La pièce de monnaie posée sur la tranche ne change pas, mais elle n'est pas stable : le moindre choc la renverse (p. 127). La stabilité se mesure au **travail nécessaire pour changer** : une table est stable, une pièce sur la tranche ne l'est pas. En logiciel, le facteur retenu est le nombre de composants qui dépendent du composant : beaucoup de dépendances entrantes = beaucoup de travail pour réconcilier un changement = grande stabilité (p. 127).

| Composant | Dépendants | Dépendances sortantes | Qualificatif | Page |
|---|---|---|---|---|
| `X` | 3 | 0 | *responsible* et *independent* : très stable | 127-128 |
| `Y` | 0 | 3 | *irresponsible* et *dependent* : très instable | 128 |

**Les métriques positionnelles** (p. 128-129) :

- **Fan-in** : nombre de classes **hors** du composant qui dépendent de classes **dans** le composant.
- **Fan-out** : nombre de classes **dans** le composant qui dépendent de classes **hors** du composant.
- **I** (instabilité) : `I = Fan-out ÷ (Fan-in + Fan-out)`, dans `[0, 1]`.

`I = 0` : composant maximalement stable (beaucoup de dépendants, aucune dépendance sortante). `I = 1` : maximalement instable (aucun dépendant, des dépendances sortantes) (p. 129). L'exemple du livre : `Cc` a un fan-in de 3 et un fan-out de 1, donc `I = 1/4` (p. 129). En C++, on compte les `#include` ; en Java, les `import` et les noms qualifiés ; le calcul est plus simple avec une classe par fichier (p. 129).

**La règle** : le `I` d'un composant doit être **supérieur** au `I` des composants dont il dépend ; les valeurs de `I` doivent **décroître** dans la direction des dépendances (p. 130).

**Tout ne doit pas être stable.** Un système dont tous les composants seraient maximalement stables serait inchangeable (p. 130). La configuration idéale place les composants changeants en haut et le composant stable en bas ; par convention, toute flèche qui pointe **vers le haut** viole le SDP — et, plus tard, l'ADP (p. 130).

**La violation type** : `Flexible` est conçu pour être facile à changer, donc instable ; un développeur de `Stable` ajoute une dépendance de `Stable` vers `Flexible`. Le `I` de `Stable` étant bien plus petit que celui de `Flexible`, ce dernier perd sa facilité de changement (p. 131).

**La correction** passe encore par le DIP : si `U` (dans `Stable`) a besoin de `C` (dans `Flexible`), on crée une interface `US` dans un composant `UServer`, déclarant les méthodes dont `U` a besoin, et `C` l'implémente (p. 131-132). Les deux composants dépendent alors de `UServer`, dont `I = 0`, et `Flexible` retrouve `I = 1`. Toutes les dépendances vont dans le sens du `I` décroissant (p. 132).

**Les composants abstraits** : un composant qui ne contient qu'une interface, sans code exécutable, peut surprendre ; c'est pourtant une tactique « very common, and necessary » en Java ou C# (p. 132). Ces composants très stables sont des cibles idéales pour les composants moins stables. En Ruby ou Python, ils n'existent pas — ni les dépendances qui les viseraient : l'inversion de dépendance n'y exige ni déclaration ni héritage d'interface (p. 132).

### 3.3 SAP — Stable Abstractions Principle

> « A component should be as abstract as it is stable. » (p. 132)

Le problème que le SAP résout est celui des politiques de haut niveau. Elles ne doivent pas changer souvent ; on les place donc dans des composants stables (`I = 0`). Mais un composant stable est difficile à changer : comment rester flexible ? La réponse est dans l'OCP — des classes abstraites, extensibles sans modification (p. 133).

- Un composant **stable** doit être **abstrait**, pour que sa stabilité n'empêche pas son extension.
- Un composant **instable** doit être **concret**, puisque son instabilité permet de changer facilement le code concret qu'il contient (p. 133).

**SDP + SAP = le DIP pour les composants** (p. 133). Le SDP dit que les dépendances vont vers la stabilité ; le SAP dit que la stabilité implique l'abstraction ; donc les dépendances vont vers l'abstraction. Nuance : le DIP parle de classes, et une classe est abstraite ou ne l'est pas ; le couple SDP/SAP parle de composants, qui peuvent être **partiellement** abstraits et **partiellement** stables (p. 133).

**La métrique A** (p. 134) : `Nc` = nombre de classes du composant, `Na` = nombre de classes abstraites et d'interfaces, `A = Na ÷ Nc`, dans `[0, 1]`. `A = 0` : aucune abstraction ; `A = 1` : uniquement des abstractions.

**La Main Sequence.** En portant `A` en ordonnée et `I` en abscisse, les deux bons extrêmes sont `(0, 1)` — stable et abstrait — et `(1, 0)` — instable et concret (p. 134). Tous les composants ne sont pas aux extrémités : une classe abstraite qui dérive d'une autre classe abstraite est maximalement abstraite mais pas maximalement stable, puisqu'elle a une dépendance (p. 134-135). On infère donc une **ligne de positions raisonnables** en identifiant d'abord les zones à éviter (p. 135).

| Zone | Position | Défaut | Exemple | Page |
|---|---|---|---|---|
| **Zone of Pain** | proche de `(0, 0)` : stable et concret | rigide : ni extensible (pas abstrait), ni modifiable (trop stable) | schéma de base de données ; bibliothèque utilitaire concrète | 135-136 |
| **Zone of Uselessness** | proche de `(1, 1)` : abstrait sans dépendant | inutile : abstractions que personne n'implémente | classes abstraites abandonnées | 136 |

Nuance importante sur la Zone of Pain : elle n'est douloureuse que si le composant est **volatile**. Une bibliothèque utilitaire concrète peut avoir un `I` de 1 et rester non volatile ; `String` en est l'exemple : toutes ses classes sont concrètes, mais il est si communément utilisé que le changer créerait le chaos (p. 135-136). Personne ne veut le changer, donc il est inoffensif à `(0, 0)`. La volatilité est un troisième axe implicite ; la figure ne montre que le plan le plus douloureux, où volatilité = 1 (p. 136).

La **Main Sequence** est la droite qui relie `(1, 0)` et `(0, 1)`, lieu des points les plus éloignés des deux zones (p. 136). Un composant dessus n'est ni « trop abstrait pour sa stabilité », ni « trop instable pour son abstraction » : d'autres dépendent de lui dans la mesure où il est abstrait, et il dépend des autres dans la mesure où il est concret. Les bons architectes placent la majorité de leurs composants aux extrémités ; une petite fraction reste au milieu, et doit être **sur** ou **proche** de la droite (p. 136-137).

**La métrique D** : `D = |A + I – 1|`, dans `[0, 1]`. `D = 0` : sur la Main Sequence ; `D = 1` : aussi loin que possible (p. 137). Un composant dont `D` n'est pas proche de zéro mérite un réexamen. On peut aussi analyser la distribution : moyenne et variance proches de zéro pour un design conforme ; la variance fournit des limites de contrôle et signale les composants « exceptionnels » (p. 137).

Le livre donne deux lectures du même outil :

- **le nuage de points** : la majorité des composants suit la droite, quelques-uns sont à plus d'un écart-type (`Z = 1`) — soit très abstraits avec peu de dépendants, soit très concrets avec beaucoup de dépendants (p. 137) ;
- **la série temporelle** : tracer `D` par composant au fil des releases. L'exemple `Payroll` montre des dépendances étranges qui s'accumulent ; avec un seuil de contrôle à `D = 0.1`, le point `R2.1` dépasse la limite et mérite une enquête (p. 138).

Conclusion du chapitre, à garder comme garde-fou : ces métriques mesurent la conformité à un « bon » motif de dépendances et d'abstractions, fondé sur l'expérience, mais elles restent imparfaites. « A metric is not a god » (p. 139).

---

## Tableau des six principes

| Acronyme | Nom | Ce qu'il protège | Ce qu'il coûte | Page |
|---|---|---|---|---|
| **REP** | Reuse/Release Equivalence | la décision informée de l'utilisateur : versions, changements, compatibilité | un processus de release complet : numéros, notes, notifications | 113-114 |
| **CCP** | Common Closure | la localisation des changements ; un seul composant à redéployer | des composants plus gros, donc moins réutilisables | 114-115 |
| **CRP** | Common Reuse | l'absence de dépendances et de redéploiements inutiles | des composants plus petits et plus nombreux, donc plus de releases | 115-116 |
| **ADP** | Acyclic Dependencies | la testabilité, l'ordre de build, l'autonomie des équipes | du travail pour briser les cycles et des composants supplémentaires | 119-125 |
| **SDP** | Stable Dependencies | la facilité de changement des composants volatils | des abstractions et des composants-interface pour inverser | 126-132 |
| **SAP** | Stable Abstractions | l'extensibilité des composants stables | de l'abstraction à maintenir ; risque d'abstractions sans implémentation | 132-139 |

## Signaux d'alerte

| Signal observé | Ce que le livre en dit | Page |
|---|---|---|
| Un composant est un dossier de classes sans thème ni version | Violation du REP ; les utilisateurs ne peuvent pas décider d'adopter | 113-114 |
| Deux classes changent toujours ensemble mais vivent dans deux composants | Le CCP demande de les réunir | 114 |
| Une exigence simple touche cinq composants | Le CCP n'a pas joué ; la closure n'est pas stratégique | 115, 117 |
| Un composant force ses clients à embarquer des classes inutilisées | Violation du CRP ; redéploiements inutiles | 115-116 |
| Deux équipes se bloquent mutuellement sur les mêmes releases | Morning after syndrome ; cycle ou absence de composants releasables | 120 |
| Tester un composant exige d'en construire trois autres | Cycle dans le graphe de dépendances | 123-124 |
| L'ordre de build n'est pas déterminable | Cycle ; problème aggravé en Java | 124 |
| Le graphe de composants est figé depuis le début du projet | La structure ne peut pas être conçue top-down | 125-126 |
| Un composant stable dépend d'un composant volatil | Violation du SDP ; le volatil devient difficile à changer | 131 |
| Toutes les flèches du graphe pointent vers le haut | Configuration inverse de l'idéale ; SDP et ADP violés | 130 |
| Un composant stable et concret (`I = 0`, `A = 0`) | Zone of Pain, si le composant est volatil | 135-136 |
| Un composant abstrait sans aucun dépendant (`I = 1`, `A = 1`) | Zone of Uselessness ; abstractions mortes | 136 |
| `D` supérieur à 0.1, ou dérive sur plusieurs releases | Composant hors Main Sequence ; à réexaminer | 137-138 |
| Les métriques servent à classer les équipes | « A metric is not a god » ; elles mesurent, elles ne jugent pas | 139 |

## Ce que le livre interdit

- **Traiter un composant comme un simple regroupement de classes**, sans thème, sans version ni documentation de release (p. 113).
- **Sacrifier la maintenabilité à la réutilisation en début de projet** : le CCP prime alors sur le REP (p. 117).
- **Laisser un cycle dans le graphe de dépendances** : il réintroduit le morning after syndrome (p. 119, 121).
- **Concevoir la structure des composants de haut en bas, avant les classes** : elle émerge et doit être surveillée (p. 125-126).
- **Faire dépendre un composant stable d'un composant volatil** (p. 127, 131).
- **Rendre tous les composants stables** : le système deviendrait inchangeable (p. 130).
- **Placer les politiques de haut niveau dans des composants instables** (p. 133).
- **Créer un composant-interface par réflexe dans un langage dynamique** : la tactique est propre aux langages statiques et n'y a pas d'objet (p. 132).
- **Prendre les métriques `I`, `A`, `D` pour des verdicts** : elles sont « imperfect, at best » (p. 139).

## Note d'extraction

- p. 135 : « Figure 11.13 » — lire **14.13** (numérotation erronée dans le fichier).
- p. 129 : « depenencies » (lire *dependencies*) et « Fan-ou t » coupé par la mise en page.
- p. 132 : « since it its instability » — lire *since its instability* ; le texte alterne « UServer » (composant) et « UService » (même composant) — lire `UServer`.
- p. 126 : « have very little do to do » — lire *very little to do*.
- p. 139, note 1 : `Fan-out` / `Fan-in` s'appelaient auparavant `Ce` / `Ca` (*Efferent* / *Afferent*) ; note 3 : `D` s'appelait `D′`.
- p. 111, note 3 : la loi de Moore a tenu jusque vers 2000, puis s'est arrêtée pour les fréquences d'horloge — nuance de l'auteur, pas une correction.
