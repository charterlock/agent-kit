---
name: outside-in-tdd
description: Développement piloté par les tests chez Freeman & Pryce — WALKING SKELETON, test d'acceptation en langage métier, double boucle extérieur/intérieur, mocks aux frontières, design qui émerge des messages. Use when entering a feature or a project test-first and you do not know where to start, when choosing between acceptance and unit tests, when the acceptance test is hard to write, or when you must decide when the feature is done. Pour le prochain test unitaire d'un comportement déjà choisi, tdd-by-example ; pour la qualité d'un test existant, clean-code ; pour la direction des dépendances, clean-architecture.
---

# Outside-in TDD — Freeman & Pryce

Référence complète : `docs/agent-kit/goos/` (`02-walking-skeleton.md` pour le démarrage et le cycle, `03-object-oriented-style.md` pour le design, `06-listen-to-the-tests.md` pour les smells révélés par les tests).

**Périmètre** : ce skill possède **l'entrée d'une fonctionnalité dans le cycle** — le test d'acceptation, le WALKING SKELETON, l'ordre de descente vers les unités, le rôle des mocks aux frontières. Le cycle unitaire lui-même appartient à `tdd-by-example` ; la qualité du test comme unité de code à `clean-code` ; la direction des dépendances entre composants à `clean-architecture`.

**Postulat de lecture** : GOOS ne remplace pas Beck, il l'encadre. Beck fournit la boucle interne, GOOS fournit la boucle externe et le critère de fin. Un agent qui applique l'un sans l'autre produit soit des unités propres dans un système jamais intégré, soit des tests d'acceptation sans design fin.

**Répartition — qui juge quoi.** Les trois skills de test se recouvrent ; ce tableau tranche.

| La question posée | Skill |
|---|---|
| Ce test est-il bien écrit comme **unité de code** ? (nom, taille, un concept, duplication, F.I.R.S.T.) | `clean-code` § 9 |
| Ce test est-il le **bon pas du cycle** ? (rouge d'abord, plus petit vert, duplication retirée) | `tdd-by-example` |
| Ce test est-il la **spécification d'une fonctionnalité** ? (acceptation, suites, diagnostic, critère de fin) | ce skill |

Une revue qui applique les trois grilles dans la même passe produit un rapport illisible. Choisir une grille, nommer les autres comme signaux.

**Trou nommé.** Aucun des trois skills ne mesure la **sensibilité** des assertions : la couverture dit quel code a été exécuté, pas si un défaut serait détecté. Le mutation testing n'est couvert par aucun livre du kit.

## 1. Les règles dures

1. **Aucune fonctionnalité sans test d'acceptation rouge.** Le test démontre que le système ne sait pas encore faire ; c'est lui qui définit « fini » (p. 39-40).
2. **Le test d'acceptation parle le langage du domaine**, jamais celui de la base, du serveur web ou d'un protocole (p. 39).
3. **Séparer la mesure du progrès de la détection de régression.** Un test d'acceptation neuf est rouge et mesure l'avancement ; un test d'acceptation vert ne redevient rouge que par régression (p. 40).
4. **Un test unitaire ne remplace jamais un test d'acceptation, et réciproquement.** L'un fait le design, l'autre pousse le projet (p. 40).
5. **On ne mocke que les types qu'on possède** (p. 69). Un type tiers s'adapte derrière une interface mince, il ne se mocke pas.
6. **On ne mocke que les pairs, jamais les internes** de l'objet testé : dépendances, notifications, ajustements (p. 58).
7. **Une notification est unidirectionnelle** : elle ne rend pas de valeur, ne rappelle pas l'appelant, ne lève pas (p. 53).
8. **Il n'existe pas de défaut sûr pour une dépendance** (p. 53). Une dépendance se passe au constructeur ; une notification peut avoir un défaut vide.
9. **Un test difficile à écrire est un défaut de design.** Refactorer avant de continuer, pas après (p. 44, 229).
10. **Un test nomme un comportement, pas une méthode** (p. 43, 248).

## 2. L'arbre de décision — par où commencer ?

```
Je démarre une fonctionnalité
├─ le système n'existe pas encore
│   └─ WALKING SKELETON d'abord (p. 32) :
│      la plus fine tranche réelle, construite, déployée et testée automatiquement
├─ le système tourne
│   ├─ je sais ce que « fini » veut dire ..... test d'acceptation rouge (p. 39)
│   └─ je ne le sais pas .................... le test EST la définition de fini : l'écrire
└─ le test d'acceptation est rouge, je descends
    ├─ par où commencer ? ................... par les entrées du système (p. 43)
    ├─ quel pair me manque ? ................ budding off : extraire l'interface au besoin (p. 59)
    ├─ le test unitaire résiste ............. écouter le test : corriger le design (p. 44)
    └─ je ne sais pas si c'est fini ......... la liste des cas restants, pas l'intuition (p. 41)
```

**Ordre de descente** : événements externes → objets de frontière → couches intermédiaires → modèle de domaine → objets de sortie. L'ordre inverse est explicitement déconseillé : on construit alors des fonctionnalités inutiles en recevant le mauvais feedback (p. 43).

## 3. Le test d'acceptation

| Règle | Pourquoi |
|---|---|
| Vocabulaire métier uniquement (p. 39) | Il survit aux changements d'infrastructure et clarifie le besoin |
| Un test par fonctionnalité, pas par écran ni par méthode | C'est l'unité de progression (p. 39-40) |
| Le cas de succès le plus simple d'abord (p. 41) | Les cas d'échec donnent peu de feedback et démoralisent |
| Écrire le test qu'on aimerait lire (p. 42) | Il sera relu dans six mois ; le diagnostic fait partie du design |
| Le regarder échouer, et lire le message (p. 42) | Un rouge inattendu signale une mécompréhension |
| Tenir la liste des échecs et refactorings à faire (p. 41) | La fonctionnalité n'est finie que liste vide |

Le test d'acceptation **ne doit pas** connaître la base, le protocole, ni le framework d'interface. S'il en dépend, il ne teste plus la fonctionnalité mais l'infrastructure.

## 4. La double boucle, concrètement

1. Écrire le test d'acceptation. Le voir rouge **pour la bonne raison**.
2. Descendre : quel est le premier objet à la frontière qui reçoit l'événement ?
3. Boucle unitaire (`tdd-by-example`) : un test, un rouge, le plus petit vert, duplication retirée.
4. Remonter : relancer le test d'acceptation. S'il progresse, continuer ; s'il ne progresse pas, un test unitaire manque.
5. Répéter jusqu'au vert d'acceptation.
6. Revoir les tests : la difficulté rencontrée est-elle un signal de design ? (p. 44)
7. Déplacer le test d'acceptation dans la suite de régression (p. 40).

**Point d'arrêt** : la fonctionnalité est finie quand son test d'acceptation passe **et** que la liste des cas notés en chemin est vide ou explicitement abandonnée (p. 41). Pas quand le code « a l'air de faire » ce qu'on voulait.

**Découper une fonctionnalité trop grosse.** GOOS ne donne pas de méthode de découpe — il le dit explicitement (p. 34). Il donne un **critère de validité** pour juger une découpe proposée :

- chaque tranche a son propre test d'acceptation en langage métier (p. 39) ;
- chaque tranche est un « end-to-end slice » à travers les parties concernées du système, pas une couche (p. 4) ;
- une tranche est finie quand son acceptation est verte et sa liste vide (p. 41).

Une découpe qui produit des tranches non démontrables de bout en bout n'est pas une découpe : c'est un plan de construction. Pour la **méthode** de découpe (story splitting), charger `story-slicing` : il possède les gestes et leur moment ; ce skill ne garde que le critère de validité de GOOS.

## 5. Le design qui émerge

| Signal observé | Gestes | Page |
|---|---|---|
| Un objet a besoin d'une valeur globale (temps, configuration, singleton) | Injecter une abstraction au constructeur ; le test révèle la dépendance | 229-231 |
| Le test a besoin de mocker une classe concrète | Extraire une interface du besoin réel du client, pas de la classe | 235-237 |
| Le constructeur prend trop d'arguments | Chercher ceux qui sont co-utilisés ou de même durée de vie et extraire un concept | 238-240 |
| Trop d'attentes dans un test | Distinguer *allow* (lecture) et *expect* (commande) | 242-243, 278 |
| Un objet teste et notifie dans la même méthode | Notification plutôt que logging : séparer le domaine de l'infrastructure | 234 |
| Le test est couplé à un type de production générique | Écrire des GUINEA PIG OBJECTS, indépendants du domaine | 284 |

**Stéréotypes de pairs** (p. 50-53) : DEPENDENCY (indispensable, pas de défaut sûr), NOTIFICATION (unidirectionnelle, défaut vide possible), ADJUSTOR (adaptateur de politique ou de présentation). Cette classification sert à décider *où* passer un pair et *comment* le doubler — pas à étiqueter les classes.

## 6. Signaux d'alerte

- Le test d'acceptation mentionne une table, un endpoint ou un sélecteur CSS → il teste l'infrastructure.
- Un test unitaire commence par tester le modèle de domaine alors que le test d'acceptation n'existe pas → ordre inversé (p. 43).
- Un mock apparaît pour un type tiers → il faut un adaptateur (p. 69).
- Un test échoue pour une raison imprévue et on le répare en assouplissant l'assertion → on répare le symptôme, pas le design.
- Un test d'acceptation reste rouge « en attendant » → il faut le sortir de la suite de régression (p. 40).
- Le nom du test contient `test` + un nom de méthode → il décrit l'API, pas le comportement (p. 43).
- Deux `build()` successifs d'un TEST DATA BUILDER partagent un état mutable → défaut sûr mal isolé (p. 260).

## 7. Checklist de revue

1. Le test d'acceptation est-il écrit en vocabulaire métier, sans détail technique ?
2. Le système est-il testé de bout en bout par le processus réel (build, déploiement compris), ou contre un double ?
3. La suite est-elle séparée : unitaires rapides, acceptation vertes, acceptation en cours ?
4. Les mocks portent-ils sur des pairs qu'on possède, et non sur des internes ou des types tiers ?
5. Les attentes distinguent-elles lectures (allow) et commandes (expect) ?
6. Un test difficile a-t-il produit un refactor, ou un contournement ?
7. Le nom du test décrit-il un comportement de fonctionnalité ? (qualité du nom comme code : `clean-code` § 9)
8. La liste des cas restants est-elle vide ou explicitement abandonnée ?

Ne sont **pas** revus ici : le rouge d'abord et la taille du pas (`tdd-by-example`), la propreté du test comme unité de code (`clean-code` § 9).

## 8. Refus explicites

| Demande | Réponse |
|---|---|
| « Écris le code, on fera le test d'acceptation après » | Refuser : le test définit ce que « fini » veut dire (p. 39-40). |
| « Commence par le modèle de domaine, c'est plus simple » | Refuser : on descend des entrées vers les sorties (p. 43). |
| « Mocke la classe du fournisseur » | Refuser : on ne mocke que ce qu'on possède ; écrire un adaptateur (p. 69). |
| « Ce test est trop dur, passe par un outil de manipulation de bytecode » | Signaler que l'outil masque le feedback ; corriger la dépendance (p. 233). |
| « Un test par méthode, pour la couverture » | Refuser : tester le comportement, pas les méthodes (p. 43). |
| « La couverture suffit à prouver la suite » | Refuser : une couverture élevée n'est pas un critère de maintenabilité (p. 44-45) ; le mutation testing n'est pas couvert par GOOS. Trou nommé du kit. |
| « On verra l'intégration à la fin » | Signaler le coût observé de l'intégration tardive (p. 33). |
| « La fonctionnalité est finie, le test d'acceptation passera plus tard » | Refuser : vert d'acceptation **et** liste vide (p. 41). |

## 9. Format de réponse

À chaque fonctionnalité, montre :

1. **Le test d'acceptation** proposé, en vocabulaire métier, avec son rouge.
2. **L'ordre de descente** : quel objet de frontière, quel pair découvert, quelle interface extraite.
3. **Les cycles unitaires** : test, rouge, implémentation, duplication retirée.
4. **La progression de l'acceptation** : ce qui est vert, ce qui reste.
5. **Les signaux de design** rencontrés et le refactor qui y répond.
6. **Le verdict de fin** : acceptation verte, liste vide, ou cas explicitement abandonnés.

Si le test d'acceptation ne peut pas exister — pas d'environnement déployable, pas de bout en bout possible —, l'écrire explicitement comme dette et dire quel risque reste couvert par rien (p. 32-33).
