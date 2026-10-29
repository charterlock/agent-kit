# Glossaire — *Growing Object-Oriented Software, Guided by Tests*

Les termes sont ceux du livre. La page renvoie à la **page imprimée**. Quand le livre emploie une expression sans la définir formellement, c'est signalé.

## Démarrage et pilotage

| Terme | Définition | Page |
|---|---|---|
| **WALKING SKELETON** | « an implementation of the thinnest possible slice of real functionality that we can automatically build, deploy, and test end-to-end » | 32 |
| **First-feature paradox** | On ne peut pas construire l'outillage et la première fonctionnalité en même temps : les changements de l'un perturbent l'autre, et rien n'indique où chercher l'échec | 32 |
| **End-to-end** | Le « bout » désigne le *processus* autant que le système : partir de zéro, construire, déployer, puis tester à travers le système déployé | 32 |
| **Mappa Mundi** | Dessin public de la structure du système, affiché dans l'espace de travail, pour garder l'équipe orientée | 34 |
| **Chartering** | Cadrage initial du projet : but du système, exigences fonctionnelles et non fonctionnelles. Explicitement hors du périmètre du livre | 34 |
| **Acceptance test** | Test qui démontre qu'une fonctionnalité est absente, puis qu'elle est présente. Écrit en vocabulaire du domaine, jamais en vocabulaire technique | 39-40 |
| **Regression suite** | Tests d'acceptation des fonctionnalités terminées, toujours verts. Un rouge y signale une régression, pas un travail en cours | 40 |

## Objets et design

| Terme | Définition | Page |
|---|---|---|
| **Follow the messages** | Le design se lit dans les messages échangés entre objets, pas dans la classification statique des classes | 14 |
| **Tell, Don't Ask** | Un objet doit recevoir une instruction et l'exécuter, non être interrogé sur son état puis manipulé de l'extérieur | 17 |
| **OBJECT PEER** | Objet avec lequel l'objet sous test collabore pour remplir sa responsabilité | 50 |
| **DEPENDENCY** (stéréotype de pair) | Pair que l'objet ne peut pas fonctionner sans : son absence empêche le service, elle ne le dégrade pas | 50 |
| **NOTIFICATION** (stéréotype de pair) | Pair que l'objet informe d'un événement, sans en attendre de valeur ni d'exception | 50-53 |
| **ADJUSTOR** (stéréotype de pair) | Pair qui transforme ou adapte une valeur pour le compte de l'objet | 52-53 |
| **VALUE TYPE** | Objet sans identité, comparé par sa valeur, immuable dans l'usage qu'on en fait | 59-60 |
| **Budding off** | Extraire une interface à partir du besoin exprimé par le client, au moment où le test le réclame, plutôt que de la concevoir d'avance | 59, 61-62 |
| **Ports and adapters** | Architecture où le domaine définit des ports et où l'infrastructure les adapte ; conséquence des heuristiques de style objet | 48 |
| **Third-party code** | Code qu'on ne possède pas et qu'on ne peut pas modifier ; traité par une couche d'adaptation mince, testée séparément | 69-72 |

## Tests

| Terme | Définition | Page |
|---|---|---|
| **Mock object** | Objet qui remplace un pair et permet de spécifier, dans le test, les interactions attendues. Chez les auteurs, sert d'abord à rendre visible une relation entre objets | 18-20 |
| **Support logging** | Journal destiné au support, aux administrateurs ou aux opérateurs : partie de l'interface du système, donc piloté par des exigences et testé | 233-234 |
| **Diagnostic logging** | Journal de débogage destiné aux programmeurs, considéré comme de l'échafaudage, non test-driven par défaut | 234 |
| **Canonical test structure** | Squelette Setup / Execute / Verify / Teardown, commun à tous les tests d'une suite | 251-252 |
| **TEST DATA BUILDER** | Objet de test qui construit une valeur complexe avec des défauts sûrs et des surcharges ciblées, au lieu d'une fabrique figée | 258-259 |
| **SELF-DESCRIBING VALUE** | Valeur de test dont le contenu dit ce qu'elle représente, pour que l'échec soit lisible sans ouvrir le code | 269 |
| **OBVIOUSLY CANNED VALUE** | Valeur de test volontairement invraisemblable, impossible à confondre avec une valeur réelle | 270 |
| **TRACER OBJECT** | Objet qui enregistre les appels reçus, nommé d'après ce qu'il trace, pour rendre un échec explicite | 270-271 |
| **GUINEA PIG OBJECTS** | Types dédiés au test, indépendants du modèle applicatif, qui exercent un mécanisme générique sans coupler le test au domaine | 284 |
| **Allow queries, expect commands** | Les appels qui *lisent* sont autorisés sans contrainte ; les appels qui *commandent* sont attendus explicitement | 278 |
| **Listening to the tests** | Traiter la difficulté à écrire un test comme un signal sur le design du code de production, avant de chercher un outil ou un contournement | 44, 229 |

## Ce que le glossaire ne couvre pas

Le livre n'a pas de glossaire propre. Les définitions ci-dessus sont reconstituées à partir des passages qui emploient le terme, pas d'une liste des auteurs. Deux expressions restent sans définition formelle : *outside-in* (le livre décrit la pratique sans la nommer systématiquement) et *walking skeleton* au-delà de sa définition opérationnelle de la page 32.
