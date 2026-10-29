# Partie III (2/2) — Design souple, patterns d'analyse et de conception (p. 170-232)

La partie III a deux moitiés. La première (`03`) cherche **quel** concept manque. Celle-ci cherche **comment** rendre le code qui l'exprime agréable à utiliser et à modifier. Les deux tours sont indissociables : un concept profond dans un code raide reste inexploitable.

---

## 1. La thèse : le logiciel doit d'abord servir ceux qui le modifient (p. 170-171)

> « Le but ultime du logiciel est de servir les utilisateurs. Mais d'abord il doit servir les développeurs. » (p. 170)

Le diagnostic de l'absence de design (p. 170) : la duplication apparaît quand un développeur n'est plus sûr de prévoir toutes les implications d'un calcul ; elle est **forcée** quand les éléments sont monolithiques et ne peuvent être recombinés ; à l'inverse, un découpage trop fin rend le suivi impossible. Les développeurs redoutent alors de lire le désordre, plus encore de le modifier. « Cela place un plafond sur la richesse de comportement qu'il est faisable de construire » — et ce plafond arrête le refactoring.

**Deux rôles du même développeur** (p. 171), qu'un design doit servir :

| Rôle | Ce qu'il attend |
|---|---|
| Développeur **client** | Exprimer une gamme de scénarios avec un minimum de concepts, avec un résultat prévisible et robuste |
| Développeur qui **modifie** le design | Comprendre vite, voir le modèle sous-jacent, plier le code aux points flexibles |

Deux avertissements à garder ensemble :
- « Beaucoup de sur-ingénierie a été justifiée au nom de la flexibilité. Mais, le plus souvent, des couches excessives d'abstraction et d'indirection gênent » (p. 170).
- « Simple n'est pas facile » : un design souple exige une compétence réelle, y compris pour écrire le code client (p. 170, 191).

Evans précise aussi les limites : les premières versions sont raides, beaucoup n'acquièrent jamais de souplesse, et il n'a jamais vu un grand programme souple **partout**. L'effort se concentre là où la complexité bloque.

### La carte des patterns (p. 171)

| Pattern | Effet |
|---|---|
| SIDE-EFFECT-FREE FUNCTIONS, ASSERTIONS | Rendre la composition sûre |
| CONCEPTUAL CONTOURS | Permet d'**utiliser** des INTENTION-REVEALING INTERFACES |
| INTENTION-REVEALING INTERFACES, STANDALONE CLASSES, CLOSURE OF OPERATIONS | Simplifier ; les deux derniers réduisent aussi le coût du changement |

---

## 2. INTENTION-REVEALING INTERFACES (p. 172-174)

**Problème.** Un code qui produit l'effet d'une règle sans énoncer la règle force à penser en procédures. Si l'interface ne dit pas ce qu'il faut savoir, le développeur client doit creuser les internes : « si un développeur doit considérer l'implémentation d'un composant pour l'utiliser, la valeur de l'encapsulation est perdue » (p. 172). Pire, il peut inférer un but que l'opération ne remplit que par hasard : « la base conceptuelle du design est corrompue, et les deux développeurs travaillent en sens contraire ».

**Therefore (p. 172)** :
> Nommer les classes et opérations pour décrire **effet et but**, sans référence aux **moyens**. Les noms se conforment à l'UBIQUITOUS LANGUAGE. Écrire le test d'un comportement avant de le créer, pour forcer la réflexion en mode développeur client.

**Règle concrète** : dans une interface publique de domaine, on
- énonce relations et règles, pas leur application ;
- décrit événements et actions, pas leur exécution ;
- formule l'équation, pas la méthode numérique ;
- pose la question, pas le moyen de trouver la réponse.

**Exemple (p. 172-174)** : `Paint` expose `double v, int r, y, b` et `paint(Paint)`. Seule la lecture du code révèle qu'il s'agit d'un mélange. La démarche est test-first : on réécrit le test tel qu'on **voudrait** parler aux objets (`mixIn(blue)`, `getVolume()`, `getYellow()`) — il ne compile pas — puis on refactore la classe pour le faire passer. Le nom ne dit pas tout (d'où ASSERTIONS), mais il suffit pour lire le code client.

Des sous-domaines entiers peuvent être encapsulés derrière de telles interfaces (renvoi à COHESIVE MECHANISMS et GENERIC SUBDOMAINS).

---

## 3. SIDE-EFFECT-FREE FUNCTIONS (p. 175-178)

**Vocabulaire.** *Queries* (obtenir de l'information) vs *commands* / *modifiers* (changer l'état). « Side effect » ne veut pas dire « conséquence non voulue » mais tout effet sur l'état du système ; Evans restreint à **tout changement d'état qui affectera les opérations futures** (p. 175).

**Pourquoi c'est grave.** Les opérations s'appellent en cascade sur une profondeur arbitraire. Anticiper les conséquences devient impossible ; le développeur subit des effets de deuxième et troisième niveau qu'il n'a pas voulus. Il doit alors comprendre l'implémentation de l'opération **et de toutes ses délégations** : l'abstraction est perdue. Sans abstraction prévisible, il faut limiter l'explosion combinatoire — d'où le plafond.

**Deux atténuations** (p. 175) :
1. **Ségréguer strictement** commandes et queries : les commandes ne renvoient pas de données du domaine et restent triviales ; les calculs vivent dans des méthodes sans effet observable (Meyer 1988).
2. **Changer de modèle plutôt que d'état** : renvoyer un nouveau VALUE OBJECT. Immuable, donc toutes ses opérations sont des fonctions. Une opération qui mêle logique et changement d'état se scinde en deux, puis le calcul migre dans le VALUE OBJECT.

**Therefore (p. 175)** :
> Placer autant de logique que possible dans des fonctions sans effet de bord observable. Ségréguer les commandes dans des opérations très simples, sans retour d'information du domaine. Déplacer la logique complexe dans des VALUE OBJECTS dont la définition conceptuelle correspond à la responsabilité.

**Exemple (p. 176-178)** : le concept de couleur est explicité en **`Pigment Color`** — pas `Color`, car le mélange des pigments n'est pas le mélange RVB des écrans. `mixedWith(other, ratio) : PigmentColor` renvoie une nouvelle couleur ; `Paint.mixIn` se réduit à trois lignes (volume, ratio, réaffectation).

**Question de refactoring à poser systématiquement** : « L'effet de bord peut-il être éliminé en dérivant un VALUE OBJECT au lieu de changer l'état existant ? Toute la responsabilité peut-elle être déplacée dans un VALUE OBJECT ? »

---

## 4. ASSERTIONS (p. 179-181)

**Problème.** Après extraction des fonctions, il reste « un résidu de commandes » sur les ENTITIES. Une commande qui en invoque d'autres oblige à suivre chaque conséquence : « adieu l'encapsulation ». Et comme une interface n'interdit pas les effets de bord, deux sous-classes peuvent avoir des effets différents : « adieu l'abstraction et le polymorphisme ». Quand les effets ne sont définis que par l'implémentation, « la nécessité de tracer l'exécution concrète défait l'abstraction » (p. 179).

**Design by contract (Meyer 1988)** :

| Élément | Rôle |
|---|---|
| **Post-condition** | Ce que l'opération garantit à la sortie : les effets de bord et le résultat |
| **Pré-condition** | « Les petits caractères du contrat » : ce qui doit être vrai pour que la garantie tienne |
| **Invariant de classe / d'AGGREGATE** | Ce qui est vrai de l'état à la fin de **toute** opération |

Les assertions décrivent des **états**, pas des procédures — donc elles s'analysent. Si l'on fait confiance à une post-condition, on n'a plus à connaître le fonctionnement, **à condition que les délégations soient incorporées dans l'énoncé**.

**Therefore (p. 179)** :
> Énoncer les post-conditions des opérations et les invariants des classes et des AGGREGATES. Si le langage ne les code pas, écrire des tests unitaires automatisés. Chercher des modèles dont les concepts conduisent naturellement à inférer les assertions voulues.

Nuance anthropologique à retenir : « Théoriquement, n'importe quel ensemble non contradictoire d'assertions ferait l'affaire. Mais les humains ne compilent pas simplement des prédicats dans leur tête » (p. 179).

**L'exemple des peintures, deuxième round (p. 179-181)** — le plus instructif du livre sur les assertions. Post-condition littérale de `p1.mixIn(p2)` : le volume de `p1` augmente, celui de `p2` ne change pas. Or cette post-condition **contredit les concepts** invités chez le développeur. Le correctif naïf (vider `p2`) est une mauvaise pratique mais intuitif, avec l'invariant « le volume total est inchangé ». Puis la découverte de la vraie raison : le programme doit afficher les peintures **non mélangées** ajoutées, pour aider l'utilisateur à composer son mélange. Rendre le volume cohérent rendrait le modèle inadapté. « Tout n'est pas intuitif en ce monde, et parfois c'est la meilleure réponse. Mais ici, la gêne semble indiquer des concepts manquants » (p. 180).

Le nouveau modèle sépare `Paint` (abstrait) / `Stock Paint` / `Mixed Paint`. `mixIn()` devient **la seule commande** : elle ajoute à une collection. `getVolume()` et `getColor()` deviennent des fonctions sur les constituants. « Il n'y a plus qu'une seule commande […] effet apparent à la compréhension du modèle. Toutes les autres opérations sont des SIDE-EFFECT-FREE FUNCTIONS. »

**Critère d'un bon modèle** : les invariants et post-conditions **relèvent du sens commun**. C'est ce qui les rend maintenables.

---

## 5. CONCEPTUAL CONTOURS (p. 183-187)

**Problème : le grain.** Trois sur-simplifications qui ne marchent pas comme règles générales : découper finement pour recombiner, regrouper pour encapsuler, chercher une granularité uniforme. Le monolithe fait dupliquer ; le découpage excessif « peut perdre complètement un concept ». Et surtout : ce n'est pas la **taille** du grain qui compte, c'est **où va le fil** (métaphore du bois).

**Fondement** : « Les règles de cuisine ne marchent pas. Mais il y a une cohérence logique profonde dans la plupart des domaines, sinon ils ne seraient pas viables dans leur sphère » (p. 183). Un modèle qui résonne avec une partie du domaine a plus de chances d'être cohérent avec ce qu'on découvrira ensuite — c'est pourquoi le refactoring répété finit par produire de la souplesse.

**Critère à appliquer à chaque décision de découpe** :
> « Est-ce un expédient fondé sur un ensemble particulier de relations dans le modèle et le code actuels, ou cela fait-il écho à un contour du domaine sous-jacent ? » (p. 183)

**Therefore (p. 183)** :
> Décomposer en unités cohésives en tenant compte de l'intuition des divisions importantes du domaine. Observer les axes de changement et de stabilité à travers les refactorings, chercher les contours sous-jacents qui expliquent ces motifs de cisaillement. Aligner le modèle sur les aspects cohérents du domaine.

**Test opérationnel** : si « l'addition » de deux objets a un sens cohérent dans le domaine, implémenter les méthodes à ce niveau — ne pas casser `add()` en deux étapes, ne pas enchaîner l'étape suivante dans la même opération. Chaque objet doit être une **WHOLE VALUE** (Ward Cunningham). Symétriquement : là où le détail n'intéresse pas les utilisateurs, regrouper. « Un mélangeur de peinture ne voudrait jamais ajouter du pigment rouge ou bleu ; il combine des peintures complètes. »

**Diagnostic de *model fit*** : quand les refactorings successifs restent **localisés** et n'ébranlent pas plusieurs grands concepts, le découpage est bon. Une exigence qui force des changements étendus est « un message » : la compréhension du domaine doit être affinée.

**Exemple (p. 184-186)** : les accruals. Le modèle initial a `Interest Calculator` / `Fee Calculator` et deux historiques de paiement. Le nouveau éclate les échéanciers en classes par type (`Daily Compound Interest`, `Monthly Fee`) et **regroupe** les paiements. Puis arrive un changement non anticipé — les règles de paiement anticipé/retard sont les mêmes pour frais et intérêts — et il se branche naturellement sur une classe `Payment` unique. « Cette facilité d'extension ne vient pas de ce qu'elle avait anticipé le changement. Ni d'un design assez versatile pour tout accueillir. Elle vient de ce que le design avait été aligné sur les concepts sous-jacents du domaine » (p. 186).

---

## 6. STANDALONE CLASSES (p. 188-189)

**Problème : l'arithmétique des dépendances.** « Avec une dépendance, il faut penser à deux classes à la fois » ; avec deux, à trois classes et leurs relations ; « avec trois… ça boule de neige » (p. 188). **Les concepts implicites pèsent autant que les références explicites.**

**Règle** : « Toute dépendance est suspecte jusqu'à preuve qu'elle est fondamentale au concept derrière l'objet » (p. 188). Dans un sous-ensemble important des modèles distillés, le nombre de dépendances tombe à **zéro** : la classe est compréhensible seule, avec des primitives et la bibliothèque de base. « Pratiquement, les entiers n'ajoutent pas à la charge intellectuelle » ; au-delà, chaque concept pèse.

**Therefore (p. 189)** :
> Factoriser les calculs les plus délicats dans des STANDALONE CLASSES, éventuellement en modélisant en VALUE OBJECTS ceux que portent les classes les plus connectées.

**Garde-fou explicite** : éliminer les dépendances ne doit pas « niveler le modèle vers le bas » en réduisant tout à des primitives. « Le but n'est pas d'éliminer toutes les dépendances, mais toutes les non essentielles. »

Exemple : en explicitant `Pigment Color`, on n'ajoute **aucun** concept nouveau — on rend explicites et plus simples ceux qui étaient déjà là. À l'inverse, `Collection.size()` renvoie un entier qui n'implique aucun concept.

---

## 7. CLOSURE OF OPERATIONS (p. 190-191)

**Définition** (empruntée aux mathématiques) : une opération est **close** sur un ensemble si son résultat appartient au même ensemble — multiplier deux réels donne un réel, « aucun moyen de s'échapper de l'ensemble ». Le chaînage et la composition deviennent pensables sans concept supplémentaire (une transformation XSLT rend un document XML).

**Therefore (p. 190)** :
> Définir, là où cela convient, une opération dont le type de retour est celui de ses arguments. Si l'implémenteur a un état utilisé dans le calcul, l'implémenteur est **un argument** de l'opération : arguments et retour doivent être de son type.

**Où l'appliquer** : surtout aux **VALUE OBJECTS**. « En général les ENTITIES ne sont pas le genre de concepts susceptibles d'être le résultat d'un calcul » — le cycle de vie d'une ENTITY a un sens dans le domaine, on ne convoque pas une nouvelle instance pour répondre à une question.

**Demi-clôtures** : argument du même type avec retour différent, ou l'inverse. Avantage partiel, mais « quand le type supplémentaire est une primitive ou une classe de bibliothèque de base, cela libère l'esprit presque autant que la clôture » (p. 190).

**Exemple (p. 191)** : en Java, sélectionner un sous-ensemble oblige à demander un `Iterator`, boucler, accumuler. En Smalltalk, `employees select: [...]` renvoie une nouvelle collection : les opérations **se chaînent comme une série de filtres**. Le bloc est un type de bibliothèque de base, donc il ne coûte conceptuellement rien.

---

## 8. Design déclaratif (p. 192-193)

Les assertions écrites à la main ne garantissent rien formellement. Le design déclaratif vise « une sorte de spécification exécutable » : une description précise de propriétés **contrôle effectivement le logiciel** (par réflexion ou génération de code). Evans l'appelle « une sorte de Saint Graal du model-driven design ».

**Deux échecs observés plus d'une fois** (p. 192) :
1. un langage de déclaration **pas assez expressif**, dans un framework qui rend l'extension très difficile ;
2. des techniques de génération de code qui **estropient le cycle itératif** en fusionnant le code généré dans le code écrit à la main — la régénération devient destructrice.

Résultat typique : **appauvrissement du modèle**, développeurs « piégés par les limites du framework », pratiquant un *design triage* pour livrer quelque chose. Ce qui marche : un **framework étroitement délimité** qui automatise un aspect précis et fastidieux (persistance, mapping), en laissant la conception libre.

**Rule-based programming** (encadré, p. 192) : les moteurs de règles ajoutent souvent des *control predicates* pour la performance ; ce code de contrôle réintroduit des effets de bord, le comportement n'est plus dicté par les règles, et réordonner les règles produit des résultats inattendus. « Tout le monde doit suivre les règles du framework pour obtenir les bénéfices d'un programme déclaratif. »

**DSL** (p. 192-193) : expressivité maximale et **connexion la plus forte avec l'UBIQUITOUS LANGUAGE**, mais affiner le modèle exige de modifier le langage (grammaire, interprétation, bibliothèques), et le code client devient difficile à refactorer. Usage pertinent : des **modèles très mûrs**, éventuellement avec un client écrit par une autre équipe — avec le risque d'une « distinction empoisonnée entre bâtisseurs de framework très techniques et bâtisseurs d'application techniquement non qualifiés » (Evans précise que ce n'est pas une fatalité).

**Conclusion pragmatique (p. 193)** : INTENTION-REVEALING INTERFACES + SIDE-EFFECT-FREE FUNCTIONS + ASSERTIONS donnent déjà l'essentiel. « Un design souple peut rendre possible, pour le code client, un *style déclaratif* de design. » C'est le **style** qu'on vise, pas le framework.

---

## 9. Étendre la SPECIFICATION en style déclaratif (p. 193-199)

`and`, `or`, `not` sont **clos sur les prédicats** : les combinaisons de SPECIFICATIONS exhibent une CLOSURE OF OPERATIONS. On type alors l'argument sur une abstraction :

```java
public interface Specification { boolean isSatisfiedBy(Object candidate); }
```

`ventilated.and(armored)` décrit un produit à la fois volatil et explosif ; `(ventilated.not()).and(armored.not())` interdit de stocker du sable dans un conteneur spécialisé. « La capacité de construire des spécifications complexes à partir d'éléments simples augmente l'expressivité du code. »

**Implémentation** (fig. 10.13) : `Composite Specification` (COMPOSITE) avec `Leaf Specification` et les nœuds `And` / `Or` / `Not` (DECORATOR pour `not`). Evans assume la simplicité : efficace ou non, « l'important est un modèle qui capture les concepts clés du domaine, avec une implémentation fidèle à ce modèle ».

**Deux mises en garde de coût, à citer en revue** :
- N'implémenter que les opérateurs réellement nécessaires ; `and` suffit souvent, c'est « le plus utilisé et le moins complexe ».
- Contre-exemple vécu : une version plus élaborée « a produit des millions d'objets très fins qui ont contribué à plomber le système » (p. 196). L'alternative (spécification encodée en chaîne interprétée, opérateurs en FLYWEIGHT) économise objets et mémoire mais « exige des développeurs plus sophistiqués ».

**Subsumption** (p. 197-199) : `boolean subsumes(Specification other)` — une spécification plus stricte pourrait remplacer l'autre sans négliger aucune exigence. Équivaut à l'**implication logique**. Usage : lister les produits dont les exigences réglementaires se sont **durcies**, sans revalider tout l'inventaire. Facile pour un seuil (`threshold >= other.getThreshold()`, d'où `votingAge.subsumes(drivingAge)`), simple avec `and` seul, mais « quand `or` et `not` entrent en jeu, ces preuves deviennent bien plus lourdes ». Règle : renoncer à certains opérateurs **ou** à la subsumption ; si les deux sont nécessaires, évaluer si le bénéfice justifie la difficulté.

---

## 10. Découper des sous-domaines, s'appuyer sur des formalismes (p. 200)

- **Carve off Subdomains** : « Vous n'avez pas à traiter tout le design d'un coup. Picorez. » Isoler une partie du modèle qui est une mathématique spécialisée, sortir la gestion d'erreurs dans un framework. À chaque étape, non seulement le module est propre, mais **ce qui reste est plus petit et plus clair**. Renvoi à GENERIC SUBDOMAINS.
- **Draw on Established Formalisms** : la comptabilité, la logique des prédicats, les mathématiques spécialisées. « Beaucoup de domaines en contiennent quelque part. Cherchez-la. Extrayez-la. La mathématique spécialisée est propre, combinable par des règles claires, et les gens la trouvent facile à comprendre. »

### Étude de cas intégratrice : Shares Math (p. 200-206)

Le parcours complet, en quatre étapes — c'est le meilleur exemple du livre pour montrer que le design souple **s'obtient par paliers**, pas d'un coup.

1. **Design initial.** `Loan` détient une `Map` de `Share` (`owner`, `amount`) ; `distributePrinciplePayment(double)` **calcule et modifie**. Ça marche.
2. **Séparer commandes et fonctions.** `calculatePrinciplePaymentShares(double) : Map` et `applyPrinciplePaymentShares(Map)`. Mieux — mais le code se multiplie à chaque type de transaction (`applyDrawdown`, `calculateFeePaymentShares`…). « C'est peut-être le point où la granularité est trop grossière. »
3. **Expliciter un concept implicite.** Les règles ne portent pas sur des parts isolées mais sur des **groupes** de parts : naissance de **`Share Pie`**, ENTITY à identité locale dans l'AGGREGATE `Loan`. Le `Loan` délègue. « Le Loan est simplifié […] Pourtant les calculs ne sont pas vraiment devenus plus versatiles ni plus faciles à utiliser. »
4. **VALUE OBJECT + clôture.** `Share Pie` devient un VALUE OBJECT : `increase` / `decrease` sont interdits, on remplace le Pie entier. Puis on va jusqu'à la clôture : au lieu d'« augmenter » un Pie, on **additionne deux Pies**. Résultat, quatre opérations : `prorate(Money) : SharePie`, `plus(SharePie) : SharePie`, `minus(SharePie) : SharePie`, `getAmount() : Money` — chacune énoncée par une assertion du sens commun (« le tout est la somme de ses parties », « la différence entre deux Pies est la différence entre la part de chaque propriétaire »).

Le gain final (p. 205-206) : le code du `Loan` se lit comme une **définition du métier**, pas comme un calcul.

```text
calculatePrinciplePaymentDistribution = getShares().prorated(paymentAmount)
applyPrinciplePayment               = setShares(shares.minus(paymentShares))
```

Trois propriétés rendent la recombinaison facile : logique complexe encapsulée dans des VALUE OBJECTS spécialisés ; absence d'effet de bord (donc usage libre en calcul intermédiaire, y compris analytique) ; clôture (chaque opération produit un Pie ou un montant).

---

## 11. Analysis patterns (ch. 11, p. 207-217)

**Définition citée (Fowler 1997)** : « des groupes de concepts qui représentent une construction courante en modélisation métier » (p. 207).

Position d'Evans, en trois points :
- « Ce ne sont **pas** des solutions prêtes à l'emploi » : ils court-circuitent un essai-erreur coûteux, puis on refactore.
- Ils portent une **discussion d'implémentation**, pas seulement des concepts.
- Danger : les discuter **hors contexte** « ouvre la funeste coupure entre analyse et design, qui est la motivation première du MODEL-DRIVEN DESIGN ».

**Exemple 1 — Account / Entry / Accrual (p. 208-212).** Un batch nocturne transmet des montants au grand livre legacy. Le pattern *Account* dit : ne pas suivre un solde, suivre chaque **Entry**, jamais supprimée ; le solde est l'effet combiné. Le dialogue avec l'expert est le cœur : `Entry` est adopté immédiatement (« on pourrait voir un historique de toutes les accumulations ») ; `Transaction` (double entrée) est **rejeté** — les paiements peuvent être différés, et le pattern suppose une création atomique. Puis l'expert corrige le cadrage : « ces paiements ne sont pas nécessairement en retard, il y a beaucoup de flexibilité ». Le mot **accrual** est adopté : « on comptabilise une dépense ou un revenu au moment où il est engagé, peu importe quand l'argent change effectivement de mains ».

Deux distinctions de nature différente, explicitement séparées (p. 212) :
- `Payment` vs `Accrual` : **concepts du domaine**, responsabilités réellement différentes ;
- `Fee Payment` vs `Interest Payment` : **compromis d'implémentation** (tables séparées interprétables sans exécuter le programme). « J'ai glissé ceci pour représenter le *rub of reality* que nous rencontrons tout le temps. Nous devons faire le compromis qui a un effet acceptable sur notre MODEL-DRIVEN DESIGN, puis continuer sans nous laisser déstabiliser. »

**Exemple 2 — Posting Rules (p. 212-216).** « Parfois il y a des parties de nos programmes dont nous ne soupçonnons même pas qu'elles recèlent des modèles de domaine utiles. […] Les analysis patterns sont particulièrement utiles pour nous montrer ces angles morts. » Le batch nocturne, « l'endroit où on balayait les choses sous le tapis », contenait de la logique de domaine implicite.

Le pattern **Posting Rule** : une nouvelle `Entry` dans un compte d'entrée déclenche une règle qui dérive une Entry et l'insère dans un compte de sortie. Trois modes de déclenchement, à faire entrer dans l'UBIQUITOUS LANGUAGE — « aussi important pour le succès du pattern que les définitions des objets » :
- *eager firing* (immédiat, « le plus évident mais typiquement le moins pratique ») ;
- *account-based firing* (différé, déclenché par un message à l'Account) ;
- *posting rule-based firing* (un agent externe déclenche, la règle va chercher ses entrées).

Le dialogue montre l'appropriation critique : le `Posting Service` devient une FAÇADE sur l'API comptable (« lui donne aussi une INTENTION-REVEALING INTERFACE pour poster vers le legacy ») ; la classe `Method` est **supprimée** après examen du vocabulaire (le montant est toujours plein, c'est la règle qui connaît le compte de destination).

**Compromis assumés, et l'inconfort conservé** : les développeurs s'écartent du pattern, font chercher les règles par SINGLETON plutôt que par les comptes. « Ils sentaient tous deux que conceptuellement il aurait été meilleur d'associer les Posting Rules uniquement aux Accounts […] Ils espéraient que des refactorings ultérieurs et un insight plus profond les ramèneraient là » (p. 216). **Un compromis documenté n'est pas un compromis oublié.**

**Règle finale sur le vocabulaire (p. 217)** : quand on emploie le terme d'un analysis pattern connu, **garder intact le concept de base** quelle que soit l'évolution de la forme. Sinon changer aussi le nom. Raison : le pattern embarque une compréhension qui évite des problèmes, et « votre UBIQUITOUS LANGUAGE est enrichi quand il inclut des termes largement compris ».

Et la distinction avec la réutilisation de code : « Un modèle, même un framework généralisé, est un tout complet et fonctionnel, tandis qu'une analyse est un kit de fragments de modèle. »

---

## 12. Design patterns comme domain patterns (ch. 12, p. 218-229)

**Thèse** : *certains* design patterns peuvent servir de **domain patterns**, à condition d'un **décalage d'accent**. Il faut les lire sur **deux niveaux simultanément** : « au premier niveau, ce sont des design patterns techniques dans le code. Au second, ce sont des patterns conceptuels dans le modèle » (p. 218).

### STRATEGY, alias POLICY (p. 219-222)

**Therefore (p. 219)** :
> Factoriser la partie variable d'un processus dans un objet « strategy » séparé **dans le modèle**. Séparer une règle et le comportement qu'elle gouverne. Implémenter la règle substituable en suivant STRATEGY. Plusieurs versions représentent différentes manières de faire le processus.

**Nuance essentielle** : « la vue conventionnelle du STRATEGY met l'accent sur la capacité de substituer différents algorithmes ; son usage comme *domain pattern* met l'accent sur sa capacité d'**exprimer un concept**, généralement un processus ou une règle de politique » (p. 219-220).

**Exemple (p. 220-222)** : le routage. Symptôme diagnostique : « un examen détaillé du code de routage révélerait des conditionnelles dans chaque calcul, faisant apparaître la décision rapide/moins cher partout ». Solution : `find(Specification, LegMagnitudePolicy) : Itinerary` avec `Leg Time Magnitude` et `Leg Money Magnitude`. Le service traite toutes les requêtes de façon inconditionnelle.

Le vrai gain n'est pas la flexibilité mais **l'énoncé du domaine** : « Le Routing Service choisit un Itinéraire de magnitude totale minimale des Legs selon la STRATEGY choisie. » Et les conséquences techniques du pattern restent valables : les clients doivent connaître les stratégies disponibles (préoccupation de modélisation), et les stratégies sans état peuvent être partagées si le nombre d'objets devient un problème.

### COMPOSITE (p. 223-228)

**Le test préalable, à appliquer avant tout usage** :
> « Vous pouvez trouver un cas où il est commode de se déplacer récursivement parmi des objets associés, mais est-ce une vraie hiérarchie tout-partie ? Avez-vous trouvé une abstraction sous laquelle toutes les parties sont vraiment du même type conceptuel ? » (p. 223)

**Critère de puissance, souvent négligé** : « C'est un pattern relativement évident sur le plan structurel, mais les designers ne se poussent souvent pas à étoffer le niveau opérationnel. […] **Cette symétrie rigoureuse est la clé de la puissance du pattern.** » Autrement dit : des questions signifiantes doivent pouvoir être posées indifféremment à une feuille ou à un conteneur.

**Exemple (p. 224-228)** : les itinéraires. Le modèle initial voit une « chaîne arbitraire et indifférenciée de legs » ; les experts voient **cinq segments logiques** (origine porte, pré-acheminement, haute mer, post-acheminement, destination porte), planifiés par des personnes différentes. Le modèle qui respecte ces distinctions perd « l'uniformité de traitement du plan opérationnel » et complique toutes les traversées. D'où « des itinéraires faits d'itinéraires » : `Route` abstrait, `Composite Route`, `Transport Leg` et `Door Leg` en feuilles.

**Mise en garde finale** : « Un design pattern ne devrait être appliqué que lorsqu'il est nécessaire » (p. 228). Avant d'avoir besoin de segments distincts, le projet se débrouillait très bien sans COMPOSITE.

### Pourquoi pas FLYWEIGHT ? (p. 229)

Bon exemple de pattern qui n'a **aucune correspondance avec le modèle de domaine**. Réutiliser un VALUE OBJECT coûteux en FLYWEIGHT est « une **option d'implémentation** disponible pour les VALUE OBJECTS et non pour les ENTITIES ». COMPOSITE, lui, s'applique aux **deux** vues — c'est le trait essentiel d'un domain pattern.

**Critère unique de sélection (p. 229)** :
> « La seule exigence est que le pattern dise quelque chose du domaine conceptuel, et ne soit pas seulement une solution technique à un problème technique. »

---

## 13. Bringing the Pieces Together (ch. 13, p. 230-232)

**Trois foyers d'attention** (p. 230) : vivre dans le domaine ; continuer à regarder les choses autrement ; maintenir un dialogue ininterrompu avec les experts.

**Initiation** : le refactoring vers l'insight peut partir d'un problème de code, mais aussi « alors que le code semble propre », si le langage du modèle paraît déconnecté des experts ou si de nouvelles exigences ne s'insèrent pas naturellement. « Voir le point de trouble est souvent la partie la plus difficile et la plus incertaine. »

**Exploration teams** (p. 230-231) : quatre ou cinq personnes, dont un expert, **trente minutes à une heure et demie** de brainstorming avec croquis et parcours de scénarios. Puis coder — ou laisser reposer quelques jours. Trois clés :
- **auto-détermination** : l'équipe s'assemble à la volée et se dissout ;
- **scope and sleep** : « deux ou trois réunions courtes espacées de quelques jours devraient produire un design qui vaut la peine d'être essayé. Faire traîner n'aide pas. Si vous êtes bloqué, vous prenez peut-être trop de choses à la fois » ;
- **exercer l'UBIQUITOUS LANGUAGE** : le résultat de l'effort est un **raffinement du langage**, que les initiateurs formaliseront dans le code.

**Prior art** : littérature du domaine, analysis patterns, design patterns, formalismes établis. Le fil : traiter modèle et design **en parallèle**, sans tout inventer.

**Définition récapitulative du design souple (p. 231)** — la plus compacte du livre :
> « Un design souple communique son intention. Il est facile d'anticiper l'effet de l'exécution du code, et donc facile d'anticiper les conséquences de le changer. Il aide à limiter la surcharge mentale, principalement en réduisant les dépendances et les effets de bord. Il est fondé sur un modèle profond du domaine qui n'est fin que là où c'est le plus critique pour les utilisateurs. Cela produit de la flexibilité là où le changement est le plus fréquent, et de la simplicité ailleurs. »

**Quand refactorer — Therefore (p. 232)** :
> Remanier quand : la conception n'exprime pas la compréhension actuelle de l'équipe ; des concepts importants y sont implicites et vous voyez comment les rendre explicites ; vous voyez une occasion de rendre une partie importante plus souple.

**Les limites, aussi explicites (p. 232)** :
> « Ne remaniez pas la veille d'une release. N'introduisez pas de "supple designs" qui ne sont que des démonstrations de virtuosité technique et ne touchent pas au cœur du domaine. N'introduisez pas de "modèle plus profond" que vous ne pourriez pas convaincre un expert du domaine d'utiliser, si élégant qu'il paraisse. »

Sur la justification : exiger un calcul de bénéfice avant tout refactoring « rend une chose déjà difficile impossiblement difficile, et tend à étouffer le refactoring (ou à le pousser dans la clandestinité) ». « Si vous attendez de pouvoir justifier complètement un changement, vous avez attendu trop longtemps. »

**Crisis as opportunity** (p. 232) : le rythme du refactoring vers l'insight est celui de l'**équilibre ponctué** — longues périodes d'affinage régulier, puis une percée qui ébranle tout. La situation ressemble à une crise : inadéquation évidente, trou béant, zone opaque, énoncés faux. « Cela signifie que l'équipe a atteint un nouveau niveau de compréhension. Depuis leur point de vue désormais élevé, l'ancien modèle paraît pauvre. »

---

## Table odeur → remède

| Odeur observée | Pattern à examiner | Page |
|---|---|---|
| Il faut lire l'implémentation pour utiliser une classe | INTENTION-REVEALING INTERFACES | 172 |
| Une méthode calcule **et** modifie l'état | SIDE-EFFECT-FREE FUNCTIONS | 175 |
| Impossible d'anticiper l'effet d'un appel | ASSERTIONS | 179 |
| Les mêmes règles éclatées entre plusieurs classes | CONCEPTUAL CONTOURS | 183 |
| Une classe de calcul traîne dix dépendances | STANDALONE CLASSES | 188 |
| Le client manipule `Iterator`, boucles, accumulateurs | CLOSURE OF OPERATIONS | 190 |
| Une règle de validation dupliquée en sélection | SPECIFICATION | 158, 193 |
| Des `if` sur un critère de choix dispersés dans un service | STRATEGY | 219 |
| Récursion manuelle pour agréger une hiérarchie | COMPOSITE | 223 |
| Une classe `Manager` sans concept de domaine | SERVICE (dérive) | 75 |
| Un framework déclaratif qui appauvrit le modèle | Design déclaratif — mise en garde | 192 |

## Checklist de revue — design souple

- [ ] Les noms disent-ils l'**effet**, jamais le **moyen** ? Sont-ils dans le langage du domaine ?
- [ ] Les commandes sont-elles séparées, triviales, sans retour de données du domaine ?
- [ ] Les calculs complexes vivent-ils dans des VALUE OBJECTS ?
- [ ] Les post-conditions et invariants sont-ils énoncés (code, test, ou document) — et **de sens commun** ?
- [ ] Le découpage suit-il un contour du domaine, ou un expédient du code actuel ?
- [ ] Chaque dépendance restante est-elle défendable comme fondamentale ?
- [ ] Les opérations de valeur sont-elles closes (retour = type des arguments) ?
- [ ] Un design pattern employé dit-il quelque chose du domaine, ou seulement de la technique ?
- [ ] Le pattern employé est-il **nécessaire**, ou anticipé ?
