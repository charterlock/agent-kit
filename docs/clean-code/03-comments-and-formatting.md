# Chapitres 4 et 5 — Commentaires et formatage (p. 53-92)

Le chapitre 4 renverse une intuition : un commentaire n'est pas un ornement mais l'aveu d'un échec d'expression, et il ment dès qu'il vieillit. Martin en tire non pas une interdiction mais une discipline : d'abord essayer de dire la même chose en code (renommage, extraction de fonction ou de variable), puis, si cela échoue vraiment, écrire le meilleur commentaire possible. Le chapitre 5 déplace la même exigence sur la géométrie du fichier : la mise en page est un acte de communication, pas une préférence esthétique, et elle se règle au niveau de l'équipe plutôt qu'au niveau de l'individu. Les deux chapitres partagent une thèse : ce qui survit d'un programme, ce n'est pas sa fonctionnalité mais la lisibilité de sa structure. Le chapitre 5 est aussi l'un des plus normatifs du livre, tout en distinguant mal ce qui relève de la règle et ce qui relève de la convention.

Repères de pagination : chapitre 4, p. 53-74 (bonnes pratiques p. 55-59, mauvaises p. 59-71, exemple refactoré p. 71-74, bibliographie p. 74) ; chapitre 5, p. 75-92 (formatage vertical p. 76-85, horizontal p. 85-90, règles d'équipe p. 90, listing final p. 90-92).

---

## Chapitre 4 — Comments

### 1. La thèse : le commentaire est un aveu

L'épigraphe du chapitre, empruntée à Kernighan et Plaugher, donne le ton : « Don't comment bad code—rewrite it. » (p. 53). Martin refuse le statut de bien moral : les commentaires ne sont pas *pure good*, ils sont au mieux un mal nécessaire. Un commentaire bien placé aide ; un commentaire dogmatique encombre ; un commentaire périmé propage des mensonges.

Le raisonnement tient en trois temps :

1. **Le commentaire compense une défaillance.** Le bon usage du commentaire est de compenser notre échec à nous exprimer en code, et Martin insiste sur le mot *failure*. Il ne s'agit pas de honte, mais d'un diagnostic : si l'on doit expliquer, c'est que le code n'a pas su dire. D'où la formule, que l'auteur assume comme un jugement global : « Comments are always failures. » (p. 54)
2. **Le commentaire ne survit pas à la maintenance.** Le code se déplace, se scinde, se recompose ; les commentaires ne suivent pas. Martin en donne une illustration clinique (p. 54) : dans une classe, plusieurs champs (`response`, `context`, `responder`, `saveLocale`) ont été insérés entre la constante `HTTP_DATE_REGEXP` et le commentaire qui l'expliquait, `// Example: "Tue, 02 Apr 2003 22:18:49 GMT"`. Le commentaire est devenu orphelin, à plusieurs dizaines de lignes de sa cible.
3. **Le code est la seule vérité.** « Truth can only be found in one place: the code. » (p. 54). Conséquence pratique : « Inaccurate comments are far worse than no comments at all. » (p. 54) — un commentaire faux crée une attente qui ne sera jamais satisfaite et impose des règles qui ne devraient plus être suivies.

Le programme d'effort qui en découle est explicite : on ne demande pas aux programmeurs de maintenir leurs commentaires avec discipline (Martin concède qu'ils le devraient), on préfère dépenser cette énergie à rendre le code assez expressif pour se passer d'eux (p. 54).

### 2. Comments Do Not Make Up for Bad Code

La motivation la plus fréquente du commentaire est un code mauvais. Le réflexe consistant à se dire *je ferais mieux de commenter ça* reçoit une réponse sèche : il faut nettoyer le code, pas le commenter (p. 55). Le critère comparatif est net : du code clair avec peu de commentaires vaut mieux que du code confus abondamment commenté.

### 3. Explain Yourself in Code

Martin corrige une lecture abusive de son propre chapitre : si le code est parfois un mauvais véhicule pour l'explication, il l'est bien moins qu'on ne le prétend. La démonstration tient en deux versions (p. 55) :

```java
// Check to see if the employee is eligible for full benefits
if ((employee.flags & HOURLY_FLAG) &&
(employee.age > 65))
```

puis :

```java
if (employee.isEligibleForFullBenefits())
```

« It takes only a few seconds of thought to explain most of your intent in code » (p. 55). Le mouvement est toujours le même : créer une fonction qui dit exactement ce que le commentaire voulait dire. C'est le geste central du chapitre, et il revient quatre fois sous des formes différentes (p. 55, p. 56, p. 67, p. 71-74).

### 4. Tableau de triage des commentaires

Le chapitre classe les commentaires en deux familles, mais la frontière n'est pas celle de la syntaxe : c'est celle du **remplacement possible par du code** et de la **fiabilité de l'information**. Le tableau ci-dessous reprend chaque type traité, avec le verdict que Martin lui applique.

| Type | Utile ou nuisible | Règle énoncée | Page |
|---|---|---|---|
| **Legal** (copyright, licence) | Utile, imposé | Rester bref ; renvoyer à une licence ou un document externe plutôt que recopier les clauses | p. 55-56 |
| **Informative** | Utile mais souvent évitable | Préférer un nom de fonction qui porte l'information (`responderBeingTested`) | p. 56 |
| **Explanation of Intent** | Utile | Documenter une décision et son pourquoi, pas le fonctionnement | p. 56-57 |
| **Clarification** | Utile sous conditions strictes | Seulement quand l'argument ou le retour ne peut pas être rendu clair (lib standard, code non modifiable) ; vérifier l'exactitude | p. 57 |
| **Warning of Consequences** | Utile | Avertir d'un coût ou d'un danger ; aujourd'hui, préférer `@Ignore("...")` à un test désactivé par un commentaire | p. 58 |
| **TODO** | Toléré, à durée limitée | « it is not an excuse to leave bad code in the system » ; balayer et éliminer régulièrement | p. 58-59 |
| **Amplification** | Utile | Signaler l'importance d'un détail qui paraît anodin (le `trim()` qui évite de fabriquer un autre élément de liste) | p. 59 |
| **Javadoc in Public APIs** | Attendu | À écrire pour toute API publique, avec les mêmes exigences de véracité que le reste | p. 59 |
| **Mumbling** | Nuisible | Si l'on écrit, écrire le meilleur commentaire possible ; un commentaire obscur renvoie à un autre module | p. 59-60 |
| **Redundant** | Nuisible | Ne pas répéter le code ; un commentaire moins précis que le code fait accepter cette imprécision | p. 60-61 |
| **Misleading** | Nuisible, pire que rien | Chaque affirmation doit être exacte ; l'à-peu-près sur un comportement temporel coûte des heures de debug | p. 63 |
| **Mandated** | Nuisible | Refuser la règle de la javadoc sur chaque fonction et du commentaire sur chaque variable | p. 63 |
| **Journal** | Nuisible | L'historique des modifications appartient au système de gestion de version ; à supprimer entièrement | p. 63-64 |
| **Noise** | Nuisible | Ne pas redire le nom (`/** The day of the month. */ private int dayOfMonth;`) | p. 64-65 |
| **Scary Noise** | Nuisible | Relire ce qu'on colle ; le copier-coller produit un commentaire *The version.* sur un champ `info` | p. 66 |
| **Comment au lieu d'une fonction/variable** | Nuisible | Extraire une variable (`moduleDependees`, `ourSubSystem`) ou une fonction | p. 67 |
| **Position Markers** | Toléré, rarement | Bannière utile si rare ; les trains de slashs deviennent du bruit | p. 67 |
| **Closing Brace Comments** | Nuisible | `} //while`, `} //try` : raccourcir la fonction plutôt que marquer les accolades | p. 67-68 |
| **Attributions / Bylines** | Nuisible | `/* Added by Rick */` : le système de version sait qui a ajouté quoi et quand | p. 68 |
| **Commented-Out Code** | Nuisible | Supprimer ; le code est dans l'historique, personne n'osera effacer plus tard | p. 68-69 |
| **HTML Comments** | Nuisible | La décoration HTML est la responsabilité de l'outil (Javadoc), pas du programmeur | p. 69 |
| **Nonlocal Information** | Nuisible | Décrire le code proche ; un commentaire sur le port par défaut ne dépend pas de `setFitnessePort` | p. 69-70 |
| **Too Much Information** | Nuisible | Pas d'historique ni de RFC recopiée ; le numéro de RFC suffit | p. 70 |
| **Inobvious Connection** | Nuisible | Le lien commentaire-code doit être évident ; un commentaire qui exige son propre commentaire est un échec | p. 70 |
| **Function Headers** | Nuisible | Un bon nom sur une petite fonction qui fait une chose vaut mieux qu'un en-tête | p. 70 |
| **Javadoc in Nonpublic Code** | Nuisible | La javadoc interne est *anathema* : formalisme inutile, cruft et distraction | p. 71 |

Le constat d'ensemble est dur : la plupart des commentaires tombent dans la catégorie des mauvais, béquilles ou excuses pour du code insuffisant (p. 59).

### 5. Les cas ambigus

Le chapitre est plus utile là où il hésite que là où il tranche. Quatre cas méritent d'être dépliés.

#### 5.1 Le commentaire de clarification (p. 57)

C'est le seul type que Martin autorise explicitement à exister malgré l'existence d'une meilleure solution. Le cas type est un test de `compareTo` où chaque assertion est annotée de sa signification (`// a == a`, `// a < b`, `// ba < bb`). La clarification est utile parce que la sémantique de `compareTo` est encodée dans des entiers et que le lecteur doit traduire mentalement.

Mais Martin retourne immédiatement l'argument : ces commentaires sont aussi **difficiles à vérifier** que le code est difficile à lire. Il en tire une double conclusion (p. 57) : c'est à la fois ce qui rend la clarification nécessaire et ce qui la rend risquée. La règle opératoire est donc double : d'abord chercher une meilleure façon, ensuite — et seulement ensuite — garantir l'exactitude. Un commentaire de clarification est un aveu localisé, pas un blanc-seing.

#### 5.2 Le TODO (p. 58-59)

Le TODO est traité comme une dette explicite, pas comme une pratique propre. Le modèle donné est `//TODO-MdM these are not needed` suivi de `// We expect this to go away when we do the checkout model`, sur une méthode qui retourne `null` : le commentaire explique pourquoi l'implémentation est dégénérée et à quelle condition elle disparaîtra. Trois usages légitimes sont cités : rappeler de supprimer une fonctionnalité dépréciée, demander à quelqu'un d'étudier un problème, ou marquer un changement dépendant d'un événement planifié.

Deux limites : le TODO ne justifie jamais de laisser du mauvais code en place ; et il ne faut pas en parsemer le code. Les IDE savent les retrouver, donc ils ne se perdent pas — ce qui n'est pas une raison pour les accumuler. Le critère implicite de qualité d'un TODO est qu'il soit **actionnable et borné par une condition**, pas une plainte.

#### 5.3 La Javadoc (p. 59, p. 63, p. 71)

Martin distingue trois situations, et c'est la distinction la plus fine du chapitre :

- **API publique** : la javadoc est attendue, et la javadoc standard de Java est citée comme modèle. Mais elle n'est pas exemptée des défauts des autres commentaires : elle peut être trompeuse, non locale et malhonnête (p. 59).
- **Javadoc imposée partout** : c'est l'abomination. Le listing 4-3 (`addCD(String title, String author, int tracks, int durationInMinutes)`) répète chaque paramètre dans un `@param` qui n'apprend rien. La règle de la javadoc obligatoire sur chaque fonction est jugée « just plain silly » (p. 63).
- **Code non public** : la javadoc y est *anathema* (p. 71). Générer des pages de documentation pour l'intérieur d'un système n'apporte rien ; la formalité supplémentaire devient du bruit.

Autrement dit, le critère n'est pas *documenté / non documenté* mais **qui lit**. Une javadoc publique est un contrat pour un inconnu ; une javadoc interne est un rituel pour un lecteur qui a déjà le code sous les yeux.

#### 5.4 Le commentaire supplétif

On peut nommer ainsi le commentaire qui tient lieu de ce que le code devrait porter : un nom, une fonction, une variable. C'est la cible principale du chapitre, et elle apparaît sous trois formes :

1. **Supplée au nom** (p. 55) : `isEligibleForFullBenefits()` remplace le commentaire et la condition composée.
2. **Supplée à la variable** (p. 67) : `moduleDependees` et `ourSubSystem` remplacent le commentaire qui précédait un `if` à deux appels chaînés.
3. **Supplée à la structure** (p. 65-66) : le `//Give me a break!` de `startSending` ne décrit rien ; il exprime une frustration. La réponse est d'extraire le `try/catch` imbriqué dans `addExceptionAndCloseResponse`, ce qui supprime le besoin de commenter.

Le commentaire supplétif n'est pas toujours nuisible au moment où il est écrit ; il le devient parce qu'il **absorbe** une information que le code aurait pu porter et qu'il la garde hors de portée des outils (renommage, recherche, refactoring). C'est l'argument le plus solide du chapitre, et le plus opérationnel.

Deux commentaires échappent à cette critique et sont, dans les faits, des supplétifs acceptés : l'**amplification** (p. 59), quand un détail anodin en apparence porte une contrainte forte — le `trim()` qui évite qu'un item soit interprété comme un nouvel élément de liste — et l'**avertissement de conséquence** (p. 58), quand le code correct est piégeux — `SimpleDateFormat` n'est pas thread-safe, donc pas d'instance statique.

### 6. L'exemple de refactoring (p. 71-74)

Le module `GeneratePrimes.java` (listing 4-7) a une histoire : écrit pour le premier XP Immersion comme exemple de mauvais style, refactoré par Kent Beck devant plusieurs dizaines d'étudiants, puis réutilisé dans *Agile Software Development* et dans les premiers articles *Craftsman* (p. 71). Martin en tire une remarque de relativité historique : « there was a time when many of us would have considered it "well documented." Now we see it as a small mess » (p. 71).

Les transformations, décrites sans recopier le listing :

1. **Renommage du type et du fichier.** `GeneratePrimes` devient `PrimeGenerator`, ce qui déplace l'accent du procédé (générer) vers l'objet (le générateur).
2. **Purge de l'apparat documentaire.** La javadoc de classe perd la biographie d'Ératosthène (dates, lieu de naissance, bibliothèque d'Alexandrie), les balises `<p>`, l'`@author Alphonse` et le `@version 13 Feb 2002 atp`. Il reste une description de l'algorithme en quatre phrases, qui sert d'introduction et non de contrat.
3. **Découpage de la fonction-monolithe.** La méthode unique `generatePrimes`, longue d'une quarantaine de lignes et parsemée de commentaires de section, devient sept méthodes privées nommées : `uncrossIntegersUpTo`, `crossOutMultiples`, `determineIterationLimit`, `crossOutMultiplesOf`, `notCrossed`, `putUncrossedIntegersIntoResult`, `numberOfUncrossedIntegers`. Chaque ancien commentaire de section devient un nom de fonction.
4. **Inversion de la condition d'entrée.** Le test initial `if (maxValue >= 2) { ... } else return new int[0];` devient une garde `if (maxValue < 2) return new int[0];` suivie du chemin nominal. Le cas dégénéré est traité d'abord, le corps principal n'est plus englobé dans un `if`.
5. **Remplacement des tableaux parallèles par un état nommé.** Le tableau local `f`, les compteurs `i`, `j`, `count` et la variable `s` deviennent deux champs statiques `crossedOut` et `result`, plus des variables locales à portée courte. Le nom `crossedOut` porte la sémantique : `true` signifie *barré*, alors que `f[i] = true` signifiait *premier* dans la version d'origine. Le sens est inversé et le nom le dit.
6. **Suppression des cas particuliers redondants.** `f[0] = f[1] = false;` et le commentaire `// get rid of known non-primes` disparaissent : les boucles commencent à l'indice 2.
7. **Extraction des prédicats.** `if (f[i])` devient `if (notCrossed(i))` ; le test acquiert un nom, et la négation du champ (`crossedOut[i] == false`) est isolée derrière un prédicat au nom positif.
8. **Réduction du nombre de commentaires à deux.** La version refactorée n'en contient que deux, tous deux explicatifs (p. 72) : la javadoc de classe, et le commentaire sur la racine carrée comme limite d'itération.

Le résultat est un module où les commentaires restants ne décrivent plus *ce que fait* le code mais *pourquoi* il le fait ainsi. C'est exactement le partage que le chapitre recommande : au code le quoi, au commentaire le pourquoi — et seulement quand le pourquoi résiste au nommage.

Martin discute ensuite ses deux commentaires survivants (p. 74), avec une honnêteté qui tranche sur le ton prescriptif du reste :

- Le premier (la javadoc de classe) est **probablement redondant**, puisqu'il répète `generatePrimes`. Il le garde parce qu'il aide le lecteur à entrer dans l'algorithme.
- Le second (la racine carrée) est **presque certainement nécessaire** : aucun nom de variable ni structure de code simple ne dit pourquoi la boucle s'arrête à √n. Martin avoue n'avoir trouvé aucune alternative.
- Mais il met aussitôt en doute l'optimisation elle-même : le calcul de la racine coûte-t-il moins que les itérations épargnées ? Il reconnaît que cette limite satisfait le vieux programmeur C et assembleur qu'il est resté, sans être convaincu que le gain vaille l'effort d'explication demandé à tous les autres lecteurs (p. 74). Le commentaire est donc justifié *conditionnellement* : il documente une décision dont la valeur est elle-même discutable.

C'est la meilleure page du chapitre : elle montre qu'un bon commentaire peut être le symptôme d'un choix technique douteux, et que la question *faut-il commenter ?* est parfois la mauvaise question — il faut d'abord demander *faut-il garder ce code ?*

### 7. Bibliography (p. 74)

Une seule entrée : `[KP78]` Kernighan et Plaugher, *The Elements of Programming Style*, 2e éd., McGraw-Hill, 1978. C'est la source de l'épigraphe (citée p. 144 de l'ouvrage). Le livre orthographie *Plaugher* ; l'auteur est plus connu sous le nom de Plauger.

---

## Chapitre 5 — Formatting

### 8. The Purpose of Formatting (p. 76)

L'ouverture du chapitre est une scène de visite : si quelqu'un regarde sous le capot, il doit voir de l'ordre, de la consistance, du soin ; sinon il conclura que le même laisser-aller imprègne tout le projet (p. 75). L'argument est réputationnel avant d'être technique.

La thèse est ensuite énoncée sans détour : « Code formatting is about communication, and communication is the professional developer's first order of business » (p. 76). Martin anticipe l'objection (*faire marcher* serait la priorité) et y répond par un argument de durée : la fonctionnalité d'aujourd'hui a de bonnes chances de changer à la prochaine version, alors que la lisibilité affecte *tous* les changements futurs. « Your style and discipline survives, even though your code does not » (p. 76).

La conséquence méthodologique est posée dès la p. 76 : choisir un petit ensemble de règles simples, les appliquer avec constance, et — en équipe — s'accorder sur un seul jeu de règles, avec un outil automatique si possible.

### 9. Vertical vs horizontal : ce que chaque axe contrôle

| Axe | Question posée | Unité | Ce que révèle une violation | Pages |
|---|---|---|---|---|
| **Vertical** | Où les choses sont-elles placées les unes par rapport aux autres ? | le fichier, la classe, l'ordre des déclarations | la distance entre concepts liés ; l'ordre haut niveau → bas niveau | p. 76-85 |
| **Horizontal** | Jusqu'où la ligne s'étend-elle et comment l'espace y est-il réparti ? | la ligne, l'indentation, l'espacement | la largeur, l'alignement, la visibilité de la hiérarchie des portées | p. 85-90 |

Les deux axes ne sont pas symétriques. Le vertical est surtout une question de **distance** (ce qui est proche doit être lié) ; l'horizontal est surtout une question de **densité** (ce qui est lié doit être proche) et de **hiérarchie visible**.

### 10. Vertical Formatting

#### 10.1 La taille des fichiers (p. 76-77)

En Java, la taille du fichier est liée à celle de la classe ; Martin renvoie la question de la taille des classes à plus tard et ne traite ici que le fichier. La figure 5-1 compare sept projets : JUnit, FitNesse, TestNG, Time and Money, JDepend, Ant, Tomcat. Les boîtes sont en échelle logarithmique, la hauteur représente environ un écart-type (± sigma/2), le trait médian la moyenne. FitNesse : moyenne d'environ 65 lignes, un tiers des fichiers entre 40 et 100+, le plus gros à environ 400 lignes, le plus petit à 6.

Lecture : JUnit, FitNesse et Time and Money tiennent sous 500 lignes, la plupart sous 200. Tomcat et Ant ont des fichiers de plusieurs milliers de lignes, et près de la moitié dépassent 200. Conclusion prudente : il est possible de construire un système significatif (FitNesse, près de 50 000 lignes) avec des fichiers typiquement de 200 lignes et un plafond de 500. Martin ajoute la nuance qui compte : « Although this should not be a hard and fast rule, it should be considered very desirable » (p. 77). Et le critère réel : les petits fichiers sont en général plus faciles à comprendre que les gros.

#### 10.2 The Newspaper Metaphor (p. 77-78)

Un article de journal se lit verticalement : titre, puis chapeau qui résume, puis détails croissants. Un fichier source doit faire de même. Le nom doit être simple mais explicatif, et suffire à savoir si l'on est dans le bon module. Le haut du fichier porte les concepts et algorithmes de haut niveau ; le détail augmente en descendant ; les fonctions les plus bas niveau sont en bas. Le journal est aussi composé de nombreux articles courts : un seul long récit aggloméré serait illisible — argument direct pour le découpage en petits fichiers.

#### 10.3 Vertical Openness Between Concepts (p. 78-79)

Règle : chaque groupe de lignes exprime une pensée complète ; les pensées sont séparées par une ligne vide. Le listing 5-1 (`BoldWidget.java`) sépare par des blancs le `package`, les `import`, et chaque fonction. Le listing 5-2 est le même code sans les blancs, et l'effet est qualifié d'*obscuring*. Martin propose un test perceptif : plisser les yeux ; dans le premier cas les groupes ressortent, dans le second c'est une bouillie. Chaque ligne vide est un repère visuel ; l'œil est attiré par la première ligne qui suit un blanc.

#### 10.4 Vertical Density (p. 79-80)

Symétrique : si l'ouverture sépare, la densité associe. Des lignes fortement liées doivent être verticalement denses. Le contre-exemple est le listing 5-3 (`ReporterConfig`) : deux champs d'instance, chacun précédé d'une javadoc inutile (*The class name of the reporter listener*, *The properties of the reporter listener*) qui casse l'association et allonge artificiellement la classe. Le listing 5-4, sans ces commentaires, tient dans un *eye-full*. L'argument est ergonomique : moins de mouvement des yeux et de la tête pour la même compréhension.

C'est le point où les chapitres 4 et 5 se rejoignent le plus concrètement : un commentaire inutile n'est pas seulement du bruit sémantique, c'est un coût de mise en page.

#### 10.5 Vertical Distance (p. 79-84)

Le diagnostic d'ouverture est physique : courir dans la classe, faire défiler, chercher d'où vient une variable, remonter la chaîne d'héritage. Le principe : les concepts étroitement liés doivent être verticalement proches (règle `[G10]`, citée sans être reproduite). Corollaire structurel : si deux concepts liés ne peuvent pas être dans le même fichier, c'est souvent le signe d'un mauvais découpage ; c'est aussi l'une des raisons d'éviter les variables `protected` (p. 80).

**Déclarations de variables (p. 80-82).**

- Les variables locales se déclarent au plus près de leur usage ; comme les fonctions sont courtes, elles apparaissent en haut de chaque fonction. Exemple : `readPreferences()` dans JUnit 4.3.1.
- Les variables de contrôle de boucle se déclarent dans l'instruction de boucle (`for (Test each : tests)`).
- Rarement, une variable peut être déclarée en haut d'un bloc ou juste avant une boucle dans une fonction longue (exemple TestNG avec `TestRunner tr` et `invoker`).
- Les variables d'instance se déclarent en haut de la classe, parce qu'elles sont utilisées par la plupart des méthodes et que leur distance n'augmente donc pas. Martin mentionne la *scissors rule* du C++ (tout en bas) et la convention Java (tout en haut) sans trancher sur le fond : « The important thing is for the instance variables to be declared in one well-known place » (p. 81). Le contre-exemple est `TestSuite` de JUnit 4.3.1, où `fName` et `fTests` sont déclarés à mi-fichier, à un endroit où on ne peut que tomber dessus par accident (p. 81-82).

**Fonctions dépendantes (p. 82-83).** Si une fonction en appelle une autre, elles doivent être proches, et l'appelante au-dessus de l'appelée si possible. Le programme acquiert un flux naturel : le lecteur peut faire confiance au fait que la définition suit peu après l'usage. Le listing 5-5 (`WikiPageResponder`) est l'exemple canonique : `makeResponse` appelle `getPageNameOrDefault`, `loadPage`, `notFoundResponse`, `makePageResponse`, qui sont définies juste en dessous, dans l'ordre d'appel.

Martin en profite pour un aparté sur les constantes (`[G35]`) : `"FrontPage"` est passé depuis `makeResponse` plutôt que caché dans `getPageNameOrDefault`, parce qu'une constante bien connue ne doit pas être enterrée dans une fonction de bas niveau (p. 83).

**Affinité conceptuelle (p. 84).** La proximité ne vient pas seulement des appels : des fonctions qui font des variantes de la même tâche veulent être ensemble. Exemple : `assertTrue` / `assertFalse` en versions avec et sans message, dans `Assert` de JUnit 4.3.1. Elles s'appellent entre elles, mais l'appel mutuel n'est que secondaire : même sans lui, l'affinité de nom et de tâche suffirait.

#### 10.6 Vertical Ordering (p. 84-85)

Les dépendances d'appel doivent pointer vers le bas : l'appelée sous l'appelante. Cela produit un flux du haut niveau vers le bas niveau, conforme à la métaphore du journal : les concepts importants d'abord, avec le moins de détail polluant, les détails techniques à la fin. L'intérêt pratique est explicitement la lecture en diagonale : on peut lire les premières fonctions pour saisir l'essentiel sans s'immerger.

Une note de bas de page importante (p. 84) : c'est l'inverse exact de Pascal, C et C++, qui imposent de définir ou déclarer avant usage. La règle est donc en partie rendue possible par Java, et Martin ne prétend pas qu'elle soit transposable telle quelle.

### 11. Horizontal Formatting

#### 11.1 La largeur des lignes (p. 85-86)

La figure 5-2 donne la distribution des longueurs de ligne sur les mêmes sept projets. Observations : régularité frappante autour de 45 caractères ; chaque taille de 20 à 60 représente environ 1 % des lignes, soit 40 % du total ; environ 30 % de lignes font moins de 10 caractères ; la chute au-delà de 80 est linéaire en échelle log, donc très forte en absolu. Conclusion : les programmeurs préfèrent nettement les lignes courtes.

La limite de 80 colonnes (héritage Hollerith) est jugée arbitraire ; 100 voire 120 sont acceptables ; au-delà, c'est probablement de la négligence. Martin refuse la règle du *jamais de scroll horizontal* (écrans trop larges, polices rétrécies jusqu'à 200 colonnes) et fixe sa propre limite : « I personally set my limit at 120 » (p. 86). Noter le statut : c'est une préférence personnelle assumée, pas une règle universelle.

#### 11.2 Horizontal Openness and Density (p. 86)

L'espace horizontal associe et dissocie, exactement comme la ligne vide verticale. Sur `measureLine` :

- espaces autour des opérateurs d'affectation, parce qu'une affectation a deux parties distinctes (gauche, droite) ;
- pas d'espace entre le nom de fonction et la parenthèse ouvrante, parce que la fonction et ses arguments sont liés ;
- espaces après les virgules dans les arguments, pour marquer la séparation.

Puis l'espacement comme marqueur de **précédence**, dans `Quadratic` : `(-b + Math.sqrt(determinant)) / (2*a)`. Les facteurs (`2*a`) sont collés parce que la multiplication est de précédence haute ; les termes sont séparés parce que l'addition et la soustraction sont de précédence basse. Martin signale la fragilité : la plupart des reformateurs sont aveugles à la précédence et imposent un espacement uniforme, ce qui détruit ces nuances (p. 86). C'est un argument contre l'automatisation intégrale, en tension avec la recommandation d'outil automatique de la p. 76.

#### 11.3 Horizontal Alignment (p. 87-88)

Récit personnel : l'alignement des noms de variables et des valeurs vient de l'assembleur. Martin l'a pratiqué en C, C++ et Java, puis l'a abandonné. Trois raisons :

1. L'alignement met en avant ce qu'il ne faut pas : on lit la colonne des noms sans voir les types, ou la colonne des valeurs sans voir l'opérateur d'affectation.
2. Les outils de reformatage l'éliminent de toute façon.
3. L'alignement masque un problème de taille : « the problem is the length of the lists, not the lack of alignment » (p. 87). Une liste de dix champs dans `FitNesseExpediter` signale que la classe devrait être découpée, pas qu'il faut aligner.

La préférence finale est donc pour des déclarations et affectations non alignées (p. 87-88), l'irrégularité servant de signal.

#### 11.4 Indentation (p. 88-89)

L'indentation rend visible la hiérarchie des portées, comparée à un plan de document : fichier, classes, méthodes, blocs, blocs imbriqués. Chaque niveau est une portée où des noms peuvent être déclarés. La règle est mécanique : les déclarations de classe au niveau du fichier ne sont pas indentées ; les méthodes d'un cran ; le corps des méthodes d'un cran de plus que la déclaration ; les blocs d'un cran de plus que le bloc contenant.

L'enjeu est fort : les programmeurs s'appuient sur l'alignement à gauche pour repérer les portées et sauter ce qui ne les concerne pas. « Without indentation, programs would be virtually unreadable by humans » (p. 88). La démonstration est un `FitNesseServer` compacté en un paragraphe, syntaxiquement et sémantiquement identique à la version indentée, mais pratiquement impénétrable sans étude attentive (p. 89).

**Breaking Indentation (p. 89).** La tentation de compacter les `if`, `while` ou fonctions courtes sur une ligne est condamnée par l'expérience : « Whenever I have succumbed to this temptation, I have almost always gone back and put the indentation back in. » L'exemple est `CommentWidget`, avec `public CommentWidget(ParentWidget parent, String text){super(parent, text);}` et `public String render() throws Exception {return ""; }`, réécrits en portées développées.

#### 11.5 Dummy Scopes (p. 90)

Cas particulier : un corps de boucle vide. Martin n'aime pas ces structures et les évite ; quand il ne peut pas, il rend le point-virgule visible en l'indentant sur sa propre ligne (le texte mentionne aussi l'encadrement par accolades, absent du fragment reproduit) :

```java
while (dis.read(buf, 0, readBufferSize) != -1)
;
```

La justification est concrète : un point-virgule en fin de ligne de `while` est invisible, et il s'est fait piéger plusieurs fois. C'est un cas où la règle de formatage corrige un risque de bug de lecture, pas seulement d'esthétique.

### 12. Règles absolues ou conventions d'équipe ?

Le chapitre 5 mélange deux registres, et il faut les séparer pour l'utiliser.

| Énoncé | Statut explicite dans le texte | Portée |
|---|---|---|
| Le formatage est important, mais pas une religion | affirmé (p. 76) | principe |
| Le formatage relève de la communication | affirmé (p. 76) | principe |
| Fichiers ~200 lignes, plafond 500 | nuancé comme une préférence forte, pas une règle stricte (p. 77) | heuristique |
| Lignes vides entre concepts | présenté comme règle simple à effet profond (p. 78) | règle de lecture |
| Densité verticale des lignes liées | présenté comme règle (p. 79) | règle de lecture |
| Proximité verticale des concepts liés (`[G10]`) | présenté comme règle (p. 80) | règle |
| Variables locales en haut de fonction, boucles dans l'instruction | présenté comme règle (p. 80-81) | règle, adossée à la brièveté des fonctions |
| Variables d'instance en haut de classe | affirmé comme convention sans alternative sérieuse (p. 81) ; l'essentiel est un emplacement unique et connu | convention, avec un invariant |
| Appelante au-dessus de l'appelée | posé comme préférable *si possible* (p. 82) | convention forte, dépendante du langage |
| 80 colonnes | qualifié d'arbitraire (p. 85) | repère historique |
| 100-120 colonnes | acceptable ; au-delà, jugé négligé (p. 85-86) | préférence argumentée |
| 120 colonnes | limite personnelle revendiquée (p. 86) | préférence personnelle |
| Indentation proportionnelle aux portées | présenté comme condition de lisibilité (p. 88) | règle quasi absolue |
| Ne pas compacter les portées | retour d'expérience appuyé (p. 89) | règle forte |
| Point-virgule du corps vide sur sa ligne | préférence assumée, justifiée par le risque (p. 90) | règle locale |
| Placement des accolades, taille d'indentation, schéma de nommage | décidés par l'équipe, encodés dans le formateur (p. 90) | convention d'équipe |

Ce qui reste véritablement **non négociable** dans le chapitre tient en trois points : la cohérence (un seul style par équipe), la visibilité de la hiérarchie (indentation), et la séparation des concepts (blancs verticaux et horizontaux). Le reste — 120 colonnes, accolades, ordre des membres, alignement — est argumenté mais révisable.

### 13. Team Rules (p. 90)

Le titre est un jeu de mots assumé : chaque programmeur a ses règles préférées, mais en équipe *the team rules* — l'équipe gouverne. La règle est simple : une seule norme, appliquée par tous, pour que le logiciel ne semble pas écrit par une série d'individus en désaccord.

L'anecdote de FitNesse (2002) donne la procédure réelle : une réunion d'environ dix minutes pour fixer le placement des accolades, la taille d'indentation, le nommage des classes, variables et méthodes ; puis encodage de ces règles dans le formateur de l'IDE, et application depuis. Le point politique est explicite : « These were not the rules that I prefer; they were rules decided by the team » (p. 90). Martin les a suivies comme membre de l'équipe, pas comme auteur.

L'argument final est celui de la confiance : un bon système est un ensemble de documents qui se lisent bien ; le lecteur doit pouvoir supposer qu'un geste de formatage vu dans un fichier signifie la même chose dans les autres (p. 90).

### 14. Uncle Bob's Formatting Rules (p. 90-92)

La section est paradoxale : elle annonce des règles, et ne contient qu'un listing. Le texte introductif est court : les règles personnelles de Martin sont très simples et illustrées par le code de `CodeAnalyzer.java` (listing 5-6). La phrase clé est un manifeste méthodologique : « Consider this an example of how code makes the best coding standard document » (p. 90). Autrement dit, la règle de formatage n'est pas une liste de prescriptions mais un exemple faisant autorité — ce que le code fait, plutôt que ce qu'un document dit.

Ce que le listing 5-6 montre effectivement, et qui peut être relevé sans être présenté comme une règle énoncée :

- les champs d'instance en tête de classe, non alignés ;
- un constructeur juste après les champs, puis les méthodes ;
- une méthode publique statique (`findJavaFiles`) au-dessus de sa surcharge privée récursive, elle-même au-dessus des méthodes d'instance ;
- l'ordre haut niveau → bas niveau : `analyzeFile` appelle `measureLine`, qui appelle `recordWidestLine` ;
- l'absence de commentaires, y compris pour `getMedianLineWidth` ;
- des indentations régulières, accolades ouvrantes en fin de ligne ;
- l'usage de `while ((line = br.readLine()) != null)` dont le corps d'une seule instruction n'est pas accolé — détail que le chapitre ne commente pas.

Aucune liste numérotée de règles n'est donnée. C'est un choix cohérent avec la thèse, mais cela laisse au lecteur le soin d'inférer les règles — et rend la section peu citable comme norme.

---

## 15. Figures et listings : ce qui manque dans la source

Le fichier source ne contient que le texte : les deux figures sont décrites mais **absentes**. Il faut le signaler pour éviter toute reconstitution inventée.

- **Figure 5-1** (p. 77), *File length distributions LOG scale (box height = sigma)* : décrite par la prose (sept projets, échelle log, boîte = ± sigma/2, médiane = moyenne). Le graphique lui-même n'est pas présent.
- **Figure 5-2** (p. 85), *Java line width distribution* : décrite par la prose (régularité autour de 45, 40 % des lignes entre 20 et 60, etc.). Pas de données brutes, pas de tableau.
- **Listings 4-1 à 4-8** et **5-1 à 5-6** : présents, mais l'extraction du texte a abîmé certains blocs. Les javadocs de 4-2, 4-7 et 5-3 ont des `/**` et `*/` déplacés ; les accolades de 4-5, 4-8 et 5-6 sont parfois déséquilibrées (par exemple `private int lineCountForWidth` semble imbriqué dans `getMedianLineWidth`, et la fermeture de classe manque). Ces artefacts viennent de la source, pas du livre imprimé ; ils ne doivent pas être lus comme des choix de style.
- **Références internes non reproduites** : `[G10]` (proximité verticale) et `[G35]` (niveau des constantes) renvoient à la liste de règles générales du chapitre 17, absent de ce fichier. De même, les renvois au listing 15-5 (p. 263) et au listing 3-7 (p. 50) pointent hors du périmètre.

---

## 16. Ce que les chapitres ne disent pas

**Sur les commentaires.**

- Aucun critère **mesurable** ne distingue un commentaire nécessaire d'un commentaire supplétif. Martin dit de chercher une meilleure façon et de vérifier l'exactitude, mais ne donne ni test, ni heuristique de décision, ni procédure de revue. Le tri repose sur le jugement.
- Le chapitre reconnaît que les commentaires **vieillissent mal** sans proposer de mécanisme pour les garder synchronisés : pas de test, pas de lint, pas de convention de révision. La seule réponse est d'en écrire moins.
- Rien sur les **docstrings** des langages à documentation intégrée (Python, Rust, Go), ni sur les commentaires de type `///` que les outils extraient et vérifient. Le modèle Javadoc est traité comme un cas unique.
- Rien sur la **langue** des commentaires, l'orthographe, la traduction, ni sur les commentaires générés (marqueurs de code généré, directives de formateur, `// eslint-disable`). Ces commentaires-là sont souvent fonctionnels et échappent au cadre.
- Rien sur les commentaires **d'architecture** (ADR, diagrammes), les messages de commit, ni la documentation externe — alors que le chapitre 4 parle de *nonlocal information* sans traiter le lieu où cette information devrait aller.
- La tension entre l'idée que le seul bon commentaire est celui qu'on a évité d'écrire (p. 55) et la liste de huit bons commentaires n'est jamais résolue explicitement. La résolution est implicite : les bons commentaires sont des échecs *assumés*.
- Le chapitre ne dit pas **qui** vérifie l'exactitude d'une clarification, ni à quel moment — revue de code ? tests ? Les exemples donnés (p. 57) sont justement ceux où la vérification est difficile.

**Sur le formatage.**

- Aucune règle **chiffrée et justifiée** : 200 lignes, 500 lignes, 120 colonnes, 10 minutes de réunion. Les chiffres viennent de l'observation de sept projets, sans méthode d'échantillonnage ni test statistique. Martin le concède pour la figure 5-1 (distribution non normale, pas de prétention à la précision, p. 76).
- Le chapitre ne tranche pas sur **espaces vs tabulations**, sur les fins de ligne, l'encodage, la longueur des blocs, l'ordre des modificateurs, le nombre de paramètres. Ces sujets sont laissés aux formateurs et aux guides de style.
- La recommandation d'un **outil automatique** (p. 76) contredit en partie l'argument sur la précédence des opérateurs (p. 86) : les outils uniformisent et détruisent les nuances que Martin valorise. Aucune synthèse n'est proposée.
- La section Uncle Bob's Formatting Rules ne contient **aucune règle énoncée**, seulement un listing. Le titre promet une norme, le contenu livre un exemple.
- Rien sur l'effet du formatage sur les **diffs et la revue** — argument pourtant décisif en pratique, et cohérent avec la thèse de communication.
- Rien sur les **coûts** : temps de reformatage, bruit dans l'historique Git, résistance des équipes, arbitrage entre style local et style global.

---

## 17. Lecture d'agent

Ces deux chapitres sont, pour un agent qui produit du code, les plus directement actionnables du livre — et ceux où il est le plus susceptible de mal faire, parce que sa pente naturelle est exactement celle que Martin dénonce.

**Commentaires.**

1. **Un commentaire est un ticket de refactoring.** Avant d'écrire une ligne de commentaire, l'agent doit tenter le remplacement : nommer la condition (`isEligibleForFullBenefits`), extraire la variable intermédiaire (`moduleDependees`), extraire la fonction (`addExceptionAndCloseResponse`). Si le remplacement réussit, le commentaire disparaît. Si le remplacement échoue pour une raison nommable, le commentaire est légitime.
2. **Ne jamais produire de javadoc de routine.** Les agents génèrent massivement des `@param` qui répètent le nom du paramètre, des `@return` qui répètent le type, et des en-têtes de fonction pour des fonctions de trois lignes. C'est le cas *mandated* (p. 63) et le *noise* (p. 64) réunis. Sur du code non public, c'est explicitement condamné (p. 71).
3. **Ne jamais laisser de code commenté.** La suppression est sûre : l'historique Git conserve tout. Un agent qui commente *au cas où* impose à l'humain une décision de nettoyage et brouille la revue.
4. **Pas de journal, pas de byline, pas de bannière décorative.** L'historique et l'attribution sont dans Git. Les marqueurs de position sont tolérés à dose homéopathique, sans train de slashs.
5. **Un TODO doit être actionnable.** Forme minimale : condition de disparition et portée. Un TODO qui masque un `return null` non traité est une dette cachée ; le chapitre demande explicitement de ne pas s'en servir comme excuse (p. 59).
6. **Les commentaires qui restent doivent dire le pourquoi, pas le quoi.** Le modèle est le commentaire sur la racine carrée (p. 73) : une décision, sa justification, et l'aveu de son coût. Un bon commentaire d'agent ressemble à ça — court, contre-intuitif, vérifiable.
7. **Amplification et avertissement sont les deux formes les plus rentables.** Signaler qu'un `trim()` est fonctionnellement nécessaire, qu'une classe n'est pas thread-safe, qu'un test est désactivé pour une raison précise : ces commentaires évitent des régressions que les tests ne couvrent pas.
8. **Ne pas recopier de spécification.** Un numéro de RFC, un lien, une contrainte en une ligne. Le commentaire RFC 2045 intégral (p. 70) est l'anti-modèle : il vieillit, il est illisible dans l'éditeur, et il détourne l'attention du code testé.
9. **Pas de HTML dans les commentaires.** Si la documentation doit être publiée, l'outil s'en charge. Un agent qui écrit `<p/>` et `&quot;` dans un commentaire reproduit l'abomination de la p. 69.

**Formatage.**

10. **Conformer, pas imposer.** Le style appartient à l'équipe (p. 90). Un agent doit détecter le formateur et la configuration existants (`.editorconfig`, `prettier`, `spotless`, `gofmt`) et s'y plier, même si ses préférences diffèrent. Introduire son propre style dans un dépôt existant est une faute, pas une amélioration.
11. **Ne pas reformater hors périmètre.** Un diff qui change 400 lignes d'espaces pour modifier 3 lignes de logique est illisible et masque le vrai changement. C'est l'application directe de la thèse : un diff est un message.
12. **Respecter les blancs comme des unités de sens.** Séparer les concepts, densifier ce qui est lié. Concrètement : pas de blanc entre un champ et son initialisation, pas de commentaire inutile entre deux champs liés (listing 5-3), un blanc entre les méthodes.
13. **Ordre haut niveau → bas niveau.** L'appelante au-dessus de l'appelée rend le fichier lisible en diagonale et facilite la revue. Un agent qui ajoute une méthode à la fin du fichier casse silencieusement cette propriété : il faut l'insérer près de son appelante.
14. **Signaux de taille.** Un fichier qui dépasse ~500 lignes, une classe à dix champs, une ligne à 140 colonnes : ce ne sont pas des fautes de style, ce sont des indices de découpage. Le chapitre le dit pour l'alignement (p. 87) et pour les fichiers (p. 77).
15. **Indenter, toujours, même les cas courts.** Pas de `if (x) return;` compacté si le style local ne le fait pas ; pas de point-virgule de boucle vide en fin de ligne. Ces micro-choix sont des pièges de lecture, et le livre les traite comme des bugs de communication.
16. **Ne pas aligner.** L'alignement des déclarations et des affectations est explicitement abandonné par Martin (p. 87) et détruit par les formateurs. Un agent qui aligne produit un diff bruyant pour un gain nul.

**Grille d'auto-vérification avant de rendre un patch :**

- [ ] Chaque commentaire ajouté a-t-il résisté à une tentative de remplacement par un nom, une variable ou une fonction ?
- [ ] Les commentaires restants disent-ils *pourquoi*, et sont-ils exacts au regard du code tel qu'il est maintenant ?
- [ ] Aucun code commenté, aucun journal, aucune byline, aucun HTML ?
- [ ] Les TODO éventuels portent-ils une condition de disparition ?
- [ ] Le style suit-il la configuration du dépôt, sans reformatage hors périmètre ?
- [ ] L'ordre des méthodes respecte-t-il le flux appelante → appelée ?
- [ ] Les tailles (fichier, classe, ligne) sont-elles dans les clous, ou signalent-elles un découpage à faire ?

La leçon transversale est inconfortable pour un agent : ses deux productions les plus typiques — la documentation exhaustive générée et le reformatage global — sont précisément les deux anti-patterns que ces chapitres décrivent. La discipline demandée n'est pas d'écrire plus, mais de déplacer l'effort du commentaire vers le nom, et du style personnel vers la convention d'équipe.
