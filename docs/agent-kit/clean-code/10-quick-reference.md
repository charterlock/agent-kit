# Clean Code — référence rapide

Synthèse écrite par le kit à partir des chapitres 2 à 17 du livre. **Ce n'est pas un chapitre du livre** : les pages citées (`p. 34`) renvoient à la page imprimée, comme dans les autres fichiers de ce dossier (voir `00-index.md`).

Le skill `clean-code` charge ce fichier à la demande : il porte le détail (noms, fonctions, commentaires, formatage, objets et erreurs, tests et classes, systèmes, triage des smells, checklist, refus et limites). La numérotation des sections est celle de l'ancien `SKILL.md`, pour que les renvois `clean-code § 9` (tests et classes) restent valables.

## 2. Avant d'écrire : cinq questions

| Question | Si la réponse est non |
|---|---|
| Puis-je nommer l'unité par son intention, sans commentaire ? | Le nom est à revoir avant d'écrire le corps. |
| La fonction fait-elle une seule chose, à un niveau d'abstraction ? | La découper ou changer son nom. |
| Les erreurs sont-elles exprimées comme des exceptions, avec leur contexte ? | Revoir le chemin d'erreur avant de coder le chemin nominal. |
| Puis-je tester ce comportement sans démarrer l'UI, la base ou le réseau ? | La dépendance est au mauvais endroit : frontière ou injection. |
| Le changement est-il couvert par un test qui échoue aujourd'hui ? | Écrire le test d'abord (ou charger `tdd-by-example`). |

**Quand ne pas toucher** : si le code fonctionne, que le changement demandé n'exige pas cette zone, et qu'aucun test ne couvre la modification, ne pas « nettoyer en passant ». Le Boy Scout Rule autorise un nettoyage local et sûr, pas un chantier.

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
- Le SRP est ici celui de la **classe** ; sa version composant/architecture est dans `clean-architecture` § 5 (`docs/agent-kit/clean-architecture/09-quick-reference.md`).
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
| Pas de mutation testing | T2 (couverture) révèle le code non exécuté, pas les assertions faibles ; la sensibilité des tests est dans `mutation-testing`. |
