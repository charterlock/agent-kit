---
name: clean-code
description: Écrire et relire du code au niveau de l'unité selon Robert C. Martin — noms, fonctions, commentaires, formatage, objets et structures de données, exceptions, frontières avec le code tiers, qualité des tests, classes, composition, concurrence, catalogue des smells. Use when writing or reviewing a function, a class, a name, a comment, an error path, the quality of a test, or a concurrent block; when code is hard to read and the cause must be named; when deciding whether to extract, rename, wrap a third-party API, return null, or add a comment. Ne couvre ni le cycle test-first (tdd-by-example), ni la mécanique des transformations (refactoring), ni les frontières de composants (clean-architecture).
---

# Clean Code — la discipline de l'unité

Référence complète : `docs/agent-kit/clean-code/` (`01` pour la posture, `02`-`06` pour les règles par unité, `07` pour les études de cas, `08` pour le catalogue des 66 smells, `09` pour la concurrence avancée).

**Périmètre** : ce skill possède la **qualité au niveau de l'unité** (nom, fonction, classe, commentaire, test comme artefact, concurrence locale). Il ne possède pas : le cycle test-first (`tdd-by-example`), la mécanique des transformations (`refactoring`), les frontières entre composants (`clean-architecture`), le modèle métier (`ddd`). Sa section « frontières » traite des API tierces, pas des frontières architecturales ; sa section « systèmes » traite de la composition (`main`, DI, AOP), pas de la direction des dépendances. En cas de désaccord, voir `docs/agent-kit/skills-map.md`.

**Postulat de lecture** : « clean code » n'est pas un style esthétique. C'est le coût de lecture et de modification. Une règle de ce skill se justifie par un lecteur qui comprend plus vite, ou par un changement qui casse moins. Si elle ne fait ni l'un ni l'autre, elle n'est pas une règle : c'est une préférence.

**Frontières avec les autres skills** :
- **Ce skill** : noms, fonctions, commentaires, formatage, classes, tests unitaires, erreurs, concurrence au niveau du code.
- **`refactoring`** : la mécanique des transformations, la préservation du comportement, le rythme des petits pas. Clean Code dit *quoi* améliorer ; Refactoring dit *comment* le déplacer sans casser.
- **`clean-architecture`** : les frontières entre composants, la Dependency Rule, les détails (base, web, framework). Ne pas confondre une classe trop grosse avec une frontière architecturale manquante.
- **`tdd-by-example`** : le rythme rouge-vert-refactor. Clean Code dit *à quoi* doit ressembler le test ; TDD dit *quand* l'écrire.

## 1. Les règles dures

1. **Laisser le code plus propre qu'on ne l'a trouvé.** « Leave the campground cleaner than you found it » (p. 14). Un passage dans un fichier est une occasion de nettoyage local, pas un mandat de réécriture.
2. **Un commentaire ne compense jamais du mauvais code.** « Comments Do Not Make Up for Bad Code » (p. 54-55). D'abord renommer, extraire, simplifier ; le commentaire ne vient qu'après.
3. **Le code commenté se supprime.** « When you see commented-out code, delete it! » (p. 68, 287). L'historique Git le retrouve.
4. **Une fonction fait une chose, à un seul niveau d'abstraction.** (p. 35-37). Si ses instructions mélangent « quoi » et « comment », elle en fait plusieurs.
5. **Une fonction est petite — et plus petite que ça.** « Functions should hardly ever be 20 lines long » (p. 34). Le seuil est un signal, pas une norme : une fonction de 15 lignes qui mélange deux abstractions reste trop grosse.
6. **Pas d'argument booléen.** « Flag arguments are ugly » (p. 41) : ils annoncent deux fonctions dans une. Découper (`renderForSuite()` / `renderForSingleTest()`).
7. **Zéro, un ou deux arguments ; trois à éviter, au-delà refuser.** (p. 40-42). Le livre concède une justification exceptionnelle au-delà de trois, puis conclut qu'il ne faut pas l'utiliser ; introduire un objet de paramètres ou revoir la responsabilité de la fonction.
8. **Pas d'effet de bord caché.** « Side effects are lies » (p. 44). Une fonction qui promet une chose et en fait une autre est un piège, même si le code « marche ».
9. **Command Query Separation** : une méthode change l'état *ou* répond à une question, pas les deux (p. 45).
10. **Exceptions plutôt que codes d'erreur** (p. 46, 104). Une erreur qui n'est pas une valeur ne doit pas voyager comme une valeur.
11. **Ne jamais retourner `null`, ne jamais passer `null`** (p. 110-111). Retourner un objet vide, une `Optional`/un `Maybe` ou lever une exception ; pour l'argument, une surcharge explicite.
12. **Les tests sont du code de première classe.** « Tests enable the -ilities » (p. 124) ; des tests sales pourrissent et finissent par être abandonnés (p. 123).
13. **La duplication est l'ennemi principal.** DRY (p. 48), duplication classée parmi les smells majeurs (p. 289), et règle n° 2 du design simple (p. 173).
14. **Une classe change pour un seul acteur.** SRP (p. 138-140) ; une classe qui répond à plusieurs causes de changement se découpe.
15. **Suivre la convention de l'équipe, pas son goût.** Le formatage appartient à l'équipe (p. 90) ; un agent qui impose son style produit du bruit dans le diff.
16. **La concurrence est un sujet à part.** Elle exige des principes, des modèles d'exécution et des tests dédiés (p. 178-190) ; ajouter un thread n'est pas une optimisation neutre.
17. **Ne pas appliquer les 66 heuristiques comme une checklist.** Le catalogue sert à nommer un symptôme et à ouvrir une question (p. 285-286, 314). Une heuristique n'est pas une violation prouvée.

## 2. Avant d'écrire : cinq questions

| Question | Si la réponse est non |
|---|---|
| Puis-je nommer l'unité par son intention, sans commentaire ? | Le nom est à revoir avant d'écrire le corps. |
| La fonction fait-elle une seule chose, à un niveau d'abstraction ? | La découper ou changer son nom. |
| Les erreurs sont-elles exprimées comme des exceptions, avec leur contexte ? | Revoir le chemin d'erreur avant de coder le chemin nominal. |
| Puis-je tester ce comportement sans démarrer l'UI, la base ou le réseau ? | La dépendance est au mauvais endroit : frontière ou injection. |
| Le changement est-il couvert par un test qui échoue aujourd'hui ? | Écrire le test d'abord (ou charger `tdd-by-example`). |

**Quand ne pas toucher** : si le code fonctionne, que le changement demandé n'exige pas cette zone, et qu'aucun test ne couvre la modification, ne pas « nettoyer en passant ». Le Boy Scout Rule autorise un nettoyage local et sûr, pas un chantier.

## 3. Arbre de décision

```
Le code gêne un changement ou une relecture précise ?
├─ Non → ne pas intervenir. Pas de nettoyage décrété.
└─ Oui → quel est le symptôme dominant ?
   ├─ Le nom ne dit pas l'intention / ment / encode le type
   │  → Renommer (doc 02, p. 18-27)
   ├─ La fonction est longue, a plusieurs sections, mélange les niveaux
   │  → Extraire par intention, appliquer le stepdown rule (doc 02, p. 34-39)
   ├─ Un booléen ou un sélecteur choisit le comportement
   │  → Découper en fonctions nommées, ou polymorpher (doc 02, p. 41 ; doc 08 G15/G23)
   ├─ Trop d'arguments / données qui voyagent ensemble
   │  → Objet de paramètres, préserver l'objet entier (doc 02, p. 40-43)
   ├─ Un commentaire explique un bloc
   │  → Extraire une fonction ou une variable nommée (doc 03, p. 54-55, 67)
   ├─ Un commentaire est obsolète, redondant, bavard ou du code commenté
   │  → Supprimer ou mettre à jour (doc 03, p. 59-71 ; doc 08 C1-C5)
   ├─ Le code expose des données et le comportement est ailleurs
   │  → Déplacer le comportement vers l'objet (doc 04, p. 93-101)
   ├─ Une chaîne `a.getB().getC()` / des `null` testés partout
   │  → Law of Demeter, Special Case / Null Object (doc 04, p. 97-100, 109-111)
   ├─ Des codes d'erreur, des `catch` dupliqués, une exception fourre-tout
   │  → Exceptions avec contexte, classes par besoin de l'appelant (doc 04, p. 104-109)
   ├─ Une API tierce fuit dans tout le code
   │  → Adapter à la frontière + learning tests (doc 04, p. 114-120)
   ├─ Les tests sont absents, lents, fragiles ou illisibles
   │  → Trois lois, F.I.R.S.T., DSL de test (doc 05, p. 121-133 ; skill tdd-by-example)
   ├─ Une classe est grosse, change pour plusieurs acteurs, a peu de cohésion
   │  → SRP, extraire des classes cohésives (doc 05, p. 136-149)
   ├─ La construction du système est mêlée à son usage
   │  → `main`, factories, injection de dépendances (doc 06, p. 154-157)
   ├─ Le design accumule les cas particuliers et la duplication
   │  → Quatre règles du design simple (doc 06, p. 171-176)
   ├─ Un bug dépend du timing, du partage d'état, d'un verrou
   │  → Principes de concurrence, puis annexe A (doc 06 p. 180-190 ; doc 09 p. 317-348)
   └─ Le problème est une frontière entre composants ou un framework
      → Charger `clean-architecture`, pas ce skill.
```

**Règle de tri** : traiter le symptôme qui **bloque le changement demandé**, pas le plus visible. Un code très laid mais stable et hors périmètre n'est pas une priorité.

## 4. Noms

| Règle | Mauvais | Bon | Page |
|---|---|---|---|
| Révéler l'intention | `d`, `elapsed` | `elapsedTimeInDays` | 18 |
| Éviter la désinformation | `hp`, `accountList` (un `Map`) | `hitsPerPage`, `accounts` | 19 |
| Distinctions réelles | `a1`, `a2`, `data`, `data2` | `source`, `destination` | 20 |
| Prononçable | `genymdhms` | `generationTimestamp` | 21 |
| Recherchable | `7` | `MAX_CLASSES_PER_STUDENT` | 22 |
| Pas d'encodage | `m_dsc`, `strName`, `iCount` | `description`, `name`, `count` | 23-24 |
| Pas de carte mentale | `r` pour l'URL racine | `rootUrl` | 25 |
| Classe = nom ; méthode = verbe | `Manager`, `Processor` | `Customer`, `calculatePay` | 25 |
| Un mot par concept | `fetch`, `retrieve`, `get` pour la même idée | un seul verbe | 26 |
| Pas de calembour | `add` qui concatène et additionne | `append` / `add` | 26 |
| Domaine solution puis problème | `AccountVisitor` | `Customer` si le métier le dit | 27 |
| Contexte explicite | `state` seul | `addressState` | 27-29 |
| Pas de contexte gratuit | `GSDAccountAddress` | `Address` dans `GSDAccount` | 29 |

**Test rapide** : un nom est bon si un lecteur qui ne connaît pas le module peut dire ce que fait l'unité, sans ouvrir son corps. Si un commentaire est nécessaire pour expliquer le nom, le nom a échoué.

## 5. Fonctions

- **Petite** : rarement plus de 20 lignes (p. 34) ; chaque fonction doit tenir dans une hauteur d'écran et raconter une seule histoire.
- **Une chose** : « Do One Thing » (p. 35). Critère : on ne peut pas en extraire une autre fonction sans décrire ce qu'elle fait par un nom qui n'est pas une reformulation de la fonction.
- **Un niveau d'abstraction** : ne pas mélanger politique et détail dans le même corps (p. 36).
- **Stepdown rule** : lire le fichier de haut en bas, chaque fonction appelant les fonctions du niveau inférieur, déclarées juste après (p. 37).
- **Sections** : une fonction qui a des sections (`// setup`, `// compute`, `// cleanup`) fait plusieurs choses (p. 36).
- **`switch`** : acceptable à un seul endroit, pour créer des objets polymorphes ; ailleurs, préférer le polymorphisme (p. 37-39, 299).
- **Arguments** : 0 idéal, 1 bien, 2 acceptable, 3 à justifier, au-delà refuser (p. 40-42). Un booléen est un sélecteur déguisé (p. 41).
- **Pas d'effet de bord** : une fonction qui change l'état global, un paramètre ou l'heure système doit le dire (p. 44).
- **CQS** : `boolean set(...)` est un piège ; séparer la commande de la requête (p. 45).
- **Erreurs** : exceptions, `try/catch` extrait dans une fonction, une seule chose par fonction de traitement d'erreur (p. 46-48).
- **DRY** : toute duplication est une abstraction manquée (p. 48).
- **Pas de `goto`/de sortie structurée fragile** : une seule entrée, une seule sortie si possible (p. 48-49).

## 6. Commentaires

**Décision** : avant d'écrire, tenter de remplacer par un nom, une variable ou une fonction. Si le remplacement réussit, pas de commentaire.

| Commentaire | Verdict | Page |
|---|---|---|
| Légal, informatif, intention, clarification, avertissement, TODO actionnable, amplification, Javadoc public | Autorisé, avec parcimonie | 55-59 |
| Redondant, bavard, trompeur, obligatoire, journal, bruit, code commenté, marqueur de position, accolade fermante, byline, HTML, information non locale, trop d'information, en-tête de fonction, Javadoc non public | À supprimer ou réécrire | 59-71 |
| Explication d'un bloc de code | Remplacer par une fonction/variable nommée | 54-55, 67 |
| TODO | Doit porter une condition de disparition et un responsable | 58 |

Un commentaire utile dit **pourquoi**, pas **quoi**. Le modèle est le commentaire sur la racine carrée (p. 73) : une décision, sa justification, son coût.

## 7. Formatage

- **Conformer, pas imposer** : détecter `.editorconfig`, le formateur et le style du dépôt (p. 90). Un diff de formatage global masque le vrai changement.
- **Vertical** : concepts séparés par des blancs, code lié densifié, distance courte entre déclaration et usage, ordre de haut niveau vers bas niveau (p. 76-85).
- **Horizontal** : largeur raisonnable (pas 150 colonnes, p. 85), pas d'alignement des déclarations (p. 87), indentation systématique, pas de portée factice (p. 88-90).
- **Fichier** : les petits fichiers sont plus faciles à comprendre ; un fichier de 500 lignes est un signal, pas une faute automatique (p. 76-77).
- **Règle de l'agent** : ne pas reformater hors périmètre ; ne pas introduire son style dans un dépôt existant.

## 8. Objets, erreurs, frontières

**Ici, « frontières » signifie frontières avec le code tiers** (API, bibliothèque, code non écrit). Les frontières entre composants et le sens des dépendances sont dans `clean-architecture`.

**Objets vs structures de données** (p. 93-101) :
- Une structure expose ses données et n'a pas de comportement ; un objet cache ses données et expose du comportement.
- Ne pas produire d'hybride (données publiques + méthodes métier) : il cumule les inconvénients.
- **Law of Demeter** : un module ne connaît que ses collaborateurs immédiats (p. 97-99). `a.getB().getC().doSomething()` est un train wreck ; demander à `a` de faire l'action.
- DTO : structure sans logique, pour transporter ; Active Record : DTO + accès base, à ne pas laisser devenir le modèle métier (p. 100-101). Pour la lecture Fowler — objet de domaine avec accès base — et ses conditions d'emploi, voir `enterprise-persistence`.

**Erreurs** (p. 103-112) :
- Exception plutôt que code de retour (p. 104).
- Écrire `try/catch/finally` d'abord : le chemin d'erreur fait partie du contrat (p. 105).
- Unchecked par défaut ; checked seulement si l'appelant peut réellement réagir (p. 106).
- Fournir le contexte : l'opération, les valeurs, l'identifiant (p. 107).
- Classes d'exception définies par le besoin de l'appelant, pas par la source technique (p. 107-109).
- Flux normal séparé : Special Case pattern plutôt que `if (x == null)` partout (p. 109-110).
- Ne pas retourner `null`, ne pas passer `null` (p. 110-111).

**Frontières** (p. 113-120) :
- Envelopper l'API tierce dans une interface au vocabulaire du projet (p. 114-115).
- Écrire des **learning tests** : ils documentent le comportement réel de la dépendance et servent de tests de régression au changement de version (p. 116-118).
- Pour du code qui n'existe pas encore, définir l'interface dont on a besoin et un adaptateur de test (p. 118-119).
- Une frontière propre isole le détail ; elle ne fuit pas dans le domaine (p. 120).

## 9. Tests et classes

**Ici, on juge le test comme unité de code** : nom, taille, un concept, duplication, F.I.R.S.T., DSL. Trois questions voisines appartiennent ailleurs : le **cycle test-first** et la taille du pas sont dans `tdd-by-example` ; l'entrée d'une fonctionnalité (test d'acceptation, WALKING SKELETON) et le critère de fin sont dans `outside-in-tdd` ; la mécanique d'un refactoring est dans `refactoring`. Ne pas appliquer deux grilles dans la même passe : dire laquelle sert de grille, garder l'autre comme signal.

**Tests** (p. 121-133) :
- **Trois lois** : pas de code de production sans test rouge ; pas plus de test qu'il n'en faut pour échouer ; pas plus de code qu'il n'en faut pour passer (p. 122).
- **Tests propres** : même niveau d'exigence que le code de production ; sinon ils pourrissent et sont abandonnés (p. 123-124).
- **Un concept par test** (p. 131-132), pas nécessairement une assertion : « one assert per test » est une heuristique, pas un dogme (p. 130-131).
- **F.I.R.S.T.** : Fast, Independent, Repeatable, Self-Validating, Timely (p. 132-133).
- **DSL de test** : construire un vocabulaire métier pour les tests, plutôt que répéter la mécanique (p. 127).

**Classes** (p. 135-152) :
- Le SRP est ici celui de la **classe** ; sa version composant/architecture est dans `clean-architecture` § 5.
- Un AGGREGATE DDD n'est pas une « grosse classe » : c'est une frontière de consistance transactionnelle, qui peut contenir plusieurs entités. Ne pas le découper pour satisfaire « classe petite » ; voir `ddd-tactical` § 2.
- Petite par les **responsabilités**, pas par le nombre de lignes (p. 136-138).
- **SRP** : une seule raison de changer, c'est-à-dire un seul acteur (p. 138-140).
- **Cohésion** : si une méthode n'utilise presque aucun champ, la classe a plusieurs centres ; extraire (p. 140-141).
- Découper selon les **axes de changement** probables, pas selon une symétrie esthétique (p. 147-149).
- **Isoler du changement** : dépendre d'interfaces stables, pas de classes concrètes volatiles (p. 149-150).

## 10. Systèmes, émergence, concurrence

**Ici, « systèmes » signifie composition au niveau code** : `main`, factories, injection, AOP. La direction des dépendances, les composants et les détails architecturaux sont dans `clean-architecture`.

**Systèmes** (p. 153-170) :
- Séparer **construction** et **usage** : `main` compose, le reste ne connaît que des abstractions (p. 154-155).
- Factories et injection de dépendances pour retarder le choix des implémentations (p. 155-157).
- Ne pas laisser les préoccupations transverses (logs, sécurité, transactions) envahir le domaine : proxies, AOP, AspectJ, avec le coût de chaque option (p. 160-166).
- Tester l'architecture par les scénarios, pas seulement les unités (p. 166-167).
- Standards et DSL seulement s'ils apportent une valeur démontrable (p. 168-169).

**Design émergent** (p. 171-176) — dans cet ordre :
1. **Tous les tests passent** (p. 172).
2. **Pas de duplication** (p. 173).
3. **Expressif** : noms, petites fonctions, tests comme documentation (p. 175).
4. **Minimal** : moins de classes et de méthodes, sans sacrifier les trois premiers (p. 176).

**Concurrence** (p. 177-192) :
- La concurrence ajoute des chemins d'exécution, des interblocages et des échecs non reproductibles (p. 178-180).
- **SRP** : isoler le code concurrent du reste (p. 181).
- **Limiter la portée des données** partagées ; **copier** plutôt que partager ; rendre les threads aussi indépendants que possible (p. 181-182).
- Connaître sa bibliothèque (collections thread-safe) et ses modèles : producteur-consommateur, lecteurs-écrivains, philosophes (p. 182-184).
- Se méfier des dépendances entre méthodes synchronisées ; garder les sections synchronisées courtes (p. 185).
- L'arrêt correct est difficile : gérer l'interruption, les drapeaux, les ressources (p. 186).
- **Tester le code threadé** : d'abord le code non threadé, rendre le thread pluggable et tunable, exécuter plus de threads que de processeurs, sur plusieurs plateformes, instrumenter pour provoquer les échecs (p. 186-190).
- Pour les chemins d'exécution, le verrouillage et le deadlock : annexe A (p. 317-348).

## 11. Triage rapide des smells

**Deux catalogues distincts.** Ici : les 66 heuristiques de Martin (ch. 17), utiles pour **nommer** un symptôme de revue. Les 22 smells de Fowler et les mechanics associées sont dans `refactoring`, utiles pour **choisir une transformation**. Ne pas fusionner les numérotations ; dire laquelle sert de grille.

| Signal | Première question | Premier geste | Doc / page |
|---|---|---|---|
| Nom obscur ou trompeur | Que veut dire ce nom pour un nouveau lecteur ? | Renommer | 02 / 18-27 |
| Fonction longue | Combien d'abstractions dans le corps ? | Extraire par intention | 02 / 34-39 |
| Booléen en argument | Combien de comportements dans la fonction ? | Découper | 02 / 41 |
| Commentaire explicatif | Peut-on l'exprimer par un nom ? | Renommer ou extraire | 03 / 54-55, 67 |
| Code commenté | Qui le réclame ? | Supprimer | 03 / 68 |
| Duplication | Quelle abstraction manque ? | Extraire, puis DRY | 06 / 173 ; 08 / 289 |
| `switch` sur un type | Le type change-t-il souvent ? | Polymorphisme | 02 / 37-39 ; 08 / 299 |
| `null` testé partout | Quel est l'objet neutre ? | Special Case / Null Object | 04 / 109-111 |
| Code d'erreur | L'appelant sait-il quoi faire ? | Exception avec contexte | 04 / 104-109 |
| API tierce partout | Peut-on la remplacer ? | Adapter + learning tests | 04 / 114-120 |
| Classe qui change pour plusieurs acteurs | Qui demande les changements ? | SRP, extraire | 05 / 138-141 |
| Tests lents/fragiles | Que teste-t-on vraiment ? | Isoler, F.I.R.S.T. | 05 / 121-133 |
| Construction mêlée à l'usage | Où est le `main` ? | Factory / DI | 06 / 154-157 |
| Bug de timing | Quelle donnée est partagée ? | Réduire le partage, verrouiller | 06 / 181-190 ; 09 / 317-348 |
| Classe/Module qui fuit une frontière | Est-ce une question d'architecture ? | Charger `clean-architecture` | — |

Le catalogue complet (66 entrées C/E/F/G/J/N/T) est dans `docs/agent-kit/clean-code/08-smells-and-heuristics.md`. Citer le code d'une entrée (`G30`) dans une revue est plus utile qu'une opinion : cela circonscrit le problème et renvoie à une définition partagée.

## 12. Checklist de revue

**Noms**
- [ ] Chaque nom révèle-t-il l'intention, sans commentaire ?
- [ ] Aucun nom ne ment sur le type, le contenu ou l'effet ?
- [ ] Un seul mot par concept dans le module ?
- [ ] Pas d'encodage de type, de préfixe de membre ou de carte mentale ?

**Fonctions**
- [ ] La fonction fait-elle une chose, à un niveau d'abstraction ?
- [ ] Tient-elle dans un écran, sans sections ?
- [ ] Zéro à deux arguments ; aucun booléen de sélection ?
- [ ] Aucun effet de bord non annoncé ; commande et requête séparées ?
- [ ] Le chemin d'erreur est-il une exception, avec contexte ?

**Commentaires**
- [ ] Chaque commentaire restant dit-il *pourquoi*, et est-il exact ?
- [ ] Aucun code commenté, aucun journal, aucune byline, aucun HTML ?
- [ ] Les TODO portent-ils une condition de disparition ?

**Objets et erreurs**
- [ ] Pas d'hybride données + comportement ?
- [ ] Pas de train wreck (`a.getB().getC()`) ?
- [ ] Pas de `null` retourné ou passé ?
- [ ] Les exceptions sont-elles définies par le besoin de l'appelant ?

**Tests et classes**
- [ ] Le test échoue-t-il avant le code ?
- [ ] Le test teste-t-il un concept, pas une méthode ?
- [ ] Les tests sont-ils rapides, indépendants, répétables, auto-validants ?
- [ ] La classe a-t-elle un seul acteur et une cohésion réelle ?

**Concurrence et système**
- [ ] Le code concurrent est-il isolé et la donnée partagée limitée ?
- [ ] Les sections synchronisées sont-elles courtes ?
- [ ] L'arrêt et les interruptions sont-ils traités ?
- [ ] La construction est-elle séparée de l'usage ?

**Diff**
- [ ] Aucun reformatage hors périmètre ?
- [ ] Le style suit-il la configuration du dépôt ?
- [ ] Le changement est-il réversible et testé ?

## 13. Ce que l'agent doit refuser

- **« Je nettoierai plus tard. »** — « Later equals never » (p. 4). Le nettoyage différé n'a pas de date ; ou c'est maintenant, ou c'est un ticket explicite.
- **« Le commentaire explique le code, c'est suffisant. »** — Non : si le code a besoin d'une explication, c'est le code qu'il faut changer (p. 54-55).
- **« J'ai laissé le code commenté au cas où. »** — Supprimer ; Git le retrouve (p. 68).
- **« Les tests marchent, peu importe leur qualité. »** — Des tests sales finissent par être abandonnés (p. 123-124).
- **« J'ajouterai les tests après le refactoring. »** — Ce n'est pas un refactoring sûr ; charger `refactoring` et écrire le filet d'abord.
- **« Plus de trois arguments, mais c'est plus simple. »** — Ce n'est pas plus simple pour l'appelant (p. 40-42) ; objet de paramètres ou découpage.
- **« Je retourne `null`, l'appelant n'a qu'à vérifier. »** — Non (p. 110-111) ; objet vide, `Optional`/`Maybe` ou exception.
- **« J'utilise des exceptions checked partout pour être sûr. »** — Non : elles obligent l'appelant à gérer ce qu'il ne peut pas gérer (p. 106).
- **« La concurrence, c'est juste ajouter des threads. »** — Non : chemins, verrous, deadlocks, tests dédiés (p. 178-190).
- **« Je reformate tout le fichier pendant que j'y suis. »** — Bruit dans le diff, style imposé (p. 90) ; limiter au périmètre.
- **« J'applique les 66 heuristiques à ce fichier. »** — Non : ce sont des signaux à instruire, pas une checklist (p. 285-286, 314). Traiter ce qui bloque le changement.
- **« Clean Code est une norme mesurable. »** — Non : les seuils sont indicatifs, sans étude contrôlée (p. 34, 76) ; le livre assume une part de conviction.

## 14. Format de réponse attendu

Quand tu appliques ce skill, montre :

1. **Le symptôme** : fichier, lignes, ce qui gêne concrètement la lecture ou le changement.
2. **Le nom du smell ou de la règle** : entrée du catalogue (`G30`) ou règle du livre, avec la page.
3. **Le changement minimal** : renommage, extraction, découpage, exception, test — et pourquoi celui-là plutôt qu'un autre.
4. **La preuve** : compilation, tests lancés, comportement observable inchangé. Si le changement modifie le comportement, ce n'est plus du clean code : l'annoncer.
5. **Ce qui n'a pas été touché** : autres smells identifiés mais hors périmètre, dette notée, limites rencontrées.
6. **Le passage de relais** : si le problème est une frontière ou une transformation mécanique, indiquer `clean-architecture` ou `refactoring` plutôt que de l'improviser.

Si une règle ne peut pas être appliquée — pas de test, convention d'équipe contraire, code généré, API publiée —, l'écrire explicitement. Un agent qui prétend avoir « nettoyé » sans preuve produit exactement le désordre que le livre décrit.

## 15. Limites à énoncer, jamais à masquer

| Limite | Conséquence pratique |
|---|---|
| Seuils non empiriques | 20 lignes, 500 lignes, 150 colonnes sont des signaux, pas des normes (p. 34, 76, 85). |
| Exemples datés | Java 5, JUnit 3/4, log4j 1.x, EJB2, AOP par proxies : le raisonnement se transpose, le code non. |
| Contradictions internes | « one assert per test » vs « single concept » (p. 130-132) ; polymorphisme vs `switch` (p. 37-39, 299). |
| Pas de méthode de migration | Le chapitre 16 nettoie une bibliothèque, pas un monolithe ou une base (p. 267-284). |
| Pas de mesure | Aucune étude contrôlée ; l'auteur revendique l'expérience et le « code-sense » (p. 6-7, 34). |
| Pas d'architecture | Les frontières entre composants, la Dependency Rule et les détails sont dans `clean-architecture`. |
| Pas de mécanique de refactoring | Les transformations nommées, les mechanics et la préservation du comportement sont dans `refactoring`. |
| Concurrence partielle | Le chapitre 13 renvoie à l'annexe A pour les chemins, le verrouillage et le deadlock (p. 190, 317-348). |
| Contexte 2008 | Rien sur la sécurité, les performances mesurées, les systèmes distribués, la cohérence des données. |
| Pas de mutation testing | T2 (couverture) révèle le code non exécuté, pas les assertions faibles ; le livre ne mesure pas la sensibilité des tests. Trou nommé du kit. |
