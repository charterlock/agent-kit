# Lexique TDD

Les termes sont ceux du texte. La colonne « page » renvoie à ce fichier (voir `00-index.md`). Quand le livre ne définit pas un terme, c'est signalé.

## Les états et le cycle

| Terme | Définition dans le livre | Page |
|---|---|---|
| **red bar** | Barre rouge de l'outil de test : le test échoue. « Failure is progress. » | 18 |
| **green bar** | Barre verte : tous les tests passent. « the green bar, fabled in song and story » | 18 |
| **red/green/refactor** | Le mantra : écrire un test qui échoue, le faire passer vite, éliminer la duplication | 9 |
| **TDD** | « an awareness of the gap between decision and feedback during programming, and control over that gap » | 10 |
| **test-first** | Écrire le test avant le code testé. « You won't test after. » | 98-99 |
| **assert first** | Écrire les assertions avant le reste du test | 99-100 |
| **ratchet** | Cliquet : chaque test vert est un cran définitif | 10 |
| **known-to-unknown** | Formulation du processus : les programmes grandissent du connu vers l'inconnu | 107 |

## Listes et pilotage

| Terme | Définition | Page |
|---|---|---|
| **Test List** | Liste de tous les tests connus, tenue avant et pendant la session | 97-98 |
| **One Step Test** | Choisir un test qui enseigne quelque chose et qu'on est sûr de pouvoir implémenter | 106 |
| **Starter Test** | Commencer par une variante d'opération qui ne fait rien | 107 |
| **Child Test** | Test plus petit représentant la partie cassée d'un test trop gros | 111 |
| **Regression Test** | Plus petit test qui échoue et dont le passage répare le défaut | 108-109 |
| **Another Test** | Noter une idée parasite sous forme de test et revenir au sujet | 108 |
| **Explanation Test** | Demander et donner des explications en termes de cas de test | 108 |

## Strategies d'implémentation

| Terme | Définition | Page |
|---|---|---|
| **Fake It ('Til You Make It)** | Retourner une constante, puis remplacer progressivement les constantes par des variables | 102-103 |
| **Triangulate** | Ne généraliser qu'à partir de deux exemples ou plus | 103-104 |
| **Obvious Implementation** | Taper directement l'implémentation réelle | 104 |
| **One to Many** | Implémenter sans collection, puis généraliser à la collection | 104 |
| **hardwired** | Fonctionnalité écrite en dur, avant généralisation | 79 |

## Tests et fixtures

| Terme | Définition | Page |
|---|---|---|
| **test case** | Une méthode dont le nom commence par « test », exécutée sur une instance de `TestCase` | 119 |
| **TestSuite** | Groupe de tests exécutés ensemble, répondant aux mêmes messages qu'un test seul (Composite) | 90-93 |
| **TestResult** | Objet qui collecte le nombre de tests lancés et échoués | 87-89 |
| **fixture** | Les objets communs créés avant chaque test | 82, 117 |
| **setUp / tearDown** | Création de l'environnement avant le test, destruction après | 82-86 |
| **External Fixture** | Fixture qui ouvre et ferme une ressource externe dans `setUp`/`tearDown` | 118-119 |
| **test coupling** | Dépendance entre tests : un test cassé entraîne les autres, ou l'ordre change le résultat | 82 |
| **order independent** | Propriété d'un test qui peut s'exécuter seul, dans n'importe quel ordre | 76, 97 |
| **deterministic** | Propriété d'un test qui donne toujours le même résultat | 76 |
| **failure** | Échec d'assertion | 94 |
| **error** | Exception non prévue | 94 |

## Doubles et simulation

| Terme | Définition | Page |
|---|---|---|
| **Mock Object** | Faux objet qui répond des constantes à la place d'une ressource coûteuse | 111-112 |
| **Self Shunt** | Le cas de test sert lui-même de collaborateur à l'objet testé | 112-113 |
| **Log String** | Journal de chaînes concaténées pour vérifier l'ordre des appels | 114 |
| **Crash Test Dummy** | Objet qui lève une exception à la place d'une opération réelle, pour tester un chemin d'erreur | 114-115 |
| **Parallel Testing** | Comparaison de la sortie du système courant avec celle d'un système précédent | 100 |

## Design patterns cités

| Terme | Définition | Page |
|---|---|---|
| **Value Object** | Objet dont l'état est fixé à la construction et ne change jamais ; toute opération retourne un nouvel objet | 122-123 |
| **Null Object** | Objet représentant le cas particulier, avec le même protocole que les objets normaux | 120-121 |
| **Collecting Parameter** | Paramètre dans lequel une opération répartie sur plusieurs objets collecte son résultat | 121 |
| **Composite** | Traiter un élément seul et une collection d'éléments de la même façon | 90-93 |
| **Imposter** | Objet avec le même protocole externe mais une implémentation différente | 51 |
| **Pluggable Selector** | Invocation dynamique d'une méthode par son nom. « should be used sparingly » | 79 |
| **Template Method** | `run()` appelle `setUp`, la méthode de test, puis `tearDown` | 85, 114 |
| **Command**, **Pluggable Object** | Cités comme patterns TDD, sans corps de texte dans ce fichier | 121 |
| **SBPP** | Terme listé au glossaire, **non défini** dans ce fichier | 135 |

## Refactorings

| Terme | Définition | Page |
|---|---|---|
| **refactoring** | En TDD : transforme le code sans changer **les tests qui passent** | 123 |
| **Reconcile Differences** | Rapprocher progressivement deux morceaux de code, unifier seulement quand ils sont identiques | 123-124 |
| **Isolate Change** | Isoler la partie à changer avant de la changer | 124 |
| **Migrate Data** | Dupliquer temporairement la donnée pour changer de représentation | 125-126 |
| **Method Object** | Transformer une méthode compliquée en objet | 126-127 |
| **Add Parameter** | Ajouter un paramètre, en suivant les erreurs du compilateur | 127 |
| **Method Parameter to Constructor Parameter** | Déplacer un paramètre de méthode vers le constructeur | 127-128 |
| **Extract Method** | Extraire un morceau de méthode. Cité, sans corps de texte ici | 124, 126 |
| **Inline Method / Inline (variable)** | Remettre le corps ou l'expression à la place de l'appel ou de la variable | 27, 45, 126 |
| **Extract Interface** | Extraire une interface d'une classe. Cité, sans corps de texte ici | 113, 126 |
| **Move Method** | Déplacer une méthode. Cité, sans corps de texte ici | 126 |

## Problèmes et odeurs

| Terme | Définition | Page |
|---|---|---|
| **dependency** | « the key problem in software development at all scales » : le code et le test ne peuvent pas changer indépendamment | 19-20 |
| **duplication** | Symptôme d'une dépendance. Peut être de la logique ou de la **donnée** | 20, 55 |
| **duplicate logic** | Même expression conditionnelle répétée à plusieurs endroits | 20 |
| **data duplication** | Même valeur présente dans le test et dans le code | 55 |
| **smell / stinky / smelly** | Défaut pressenti, noté, traité plus tard | 17, 35 |
| **aliasing** | Deux références vers le même objet ; modifier l'une modifie l'autre | 24, 122 |
| **over-engineering** | Introduire un design sans test qui le demande | 35, 88 |
| **speculative** | Qualificatif que Beck s'applique quand il travaille « en avant » sans chemin de retour évident | 55 |

## Mesures et propriétés

| Terme | Définition | Page |
|---|---|---|
| **MTBF** | Mean Time Between Failure : critère de choix du nombre de tests | 129-130 |
| **cyclomatic complexity** | Mesure de complexité du flux ; vaut 1 pour du code de test sans branche | 73-74 |
| **coverage** | Couverture ; Beck l'annonce comme chantier, sans la traiter | 75 |
| **fat tail** | Distribution du nombre de changements par refactoring : quelques cas très longs | 75 |
| **black box testing** | Tester sans regarder l'implémentation ; « different than TDD » | 131 |
| **white box testing** | Tester en regardant l'implémentation ; Beck y voit un problème de design, pas de test | 117 |
| **Realistic Data** | Données du monde réel, utiles pour les traces, le parallèle et les simulations | 100 |
| **Evident Data** | Données dont la relation entre entrée et résultat attendu est visible dans le test | 101 |

## Termes organisationnels

| Terme | Définition | Page |
|---|---|---|
| **pair programming** | Cadre d'écriture revendiqué pour les exemples du livre | 11 |
| **Test Infected** | Expression d'Erich Gamma pour le changement durable de pratique après l'apprentissage de TDD | 11 |
| **Clean Check-in** | En équipe, ne checker qu'avec tous les tests verts | 116 |
| **Broken Test** | En solo, laisser le dernier test cassé pour reprendre le fil | 115 |
| **Do Over** | Jeter le code et recommencer | 110 |
| **Break** | Prendre une pause, y compris une douche | 109-110 |
| **Shower Methodology** | « If you know what to type, type. If you don't know what to type, take a shower. » | 110 |
| **Cheap Desk, Nice Chair** | Investir dans la chaise, pas dans le bureau | 110-111 |
| **One Step Test rule** (séquençage) | Commencer par sa propre pratique avant de vouloir changer l'organisation | 133 |

## Faux amis et pièges de vocabulaire

- **« unit test »** : Beck emploie le terme pour ses tests de programmeur, tout en reconnaissant qu'ils « don't match the accepted definition of unit tests very well » (p. 133). Ne pas conclure qu'il prône le test unitaire isolé au sens strict.
- **« refactoring »** : dans TDD, le mot est relatif aux **tests existants**, pas à la sémantique absolue du programme (p. 123). C'est plus faible, et cela impose d'écrire plus de tests.
- **« fake »** : chez Beck, Fake It est une **stratégie de départ**, pas un double de test. Le double de test s'appelle Mock Object ou Crash Test Dummy.
- **« pattern »** : la section III mélange patterns de test, patterns de processus, patterns de design et refactorings. Le mot n'a pas le sens uniforme du GoF (p. 95).
- **« simple »** : Beck ne dit pas « do the simplest thing » dans ce fichier. Les formulations présentes sont « don't code it until you need it » (p. 84), « the tests don't demand it » (p. 88) et « Make it run, make it right » (p. 30).
- **« once and only once »** : la formule apparaît p. 4 dans les notes de travail, mais la règle opérationnelle du livre est « Eliminate duplication » (p. 9) et « Remove duplication » (étape 4, p. 74).
