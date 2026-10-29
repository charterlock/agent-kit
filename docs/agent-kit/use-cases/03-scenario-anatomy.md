# Anatomie d'un scénario

## Les trois conditions du gabarit

### Précondition

La précondition est ce que le système **garantit** être vrai avant le cas d'usage. Elle ne sera **jamais revérifiée** dans le scénario (p. 54).

Test de passage : « voulez-vous que les programmeurs se donnent du mal pour que ce cas d'usage ne démarre absolument pas si la condition est fausse ? » Si oui, c'est une précondition (p. 54).

Sont donc exclues les conditions « souvent vraies mais pas garanties » : « la personne a déjà déposé une demande » n'est pas une précondition, le système doit gérer la demande vide (p. 54). Ces conditions vont dans le **contexte d'utilisation** (p. 55).

**Test de cohérence** : si une extension nomme l'échec d'une précondition, l'un des deux textes est faux (p. 132).

### Condition de fin de succès

Elle énonce **quels intérêts des parties prenantes sont satisfaits** à la fin. Elle s'écrit au présent ou au passé composé : « the claimant has been paid, the claim is closed, the settlement is logged » (p. 55).

Test de passage : chaque partie prenante, à la lecture, reconnaît que son intérêt est satisfait (p. 55).

Le livre signale le plus souvent oublié : **la journalisation et la comptabilité** (p. 55, 133).

### Protection en cas d'échec

Ce qui reste vrai si le but est abandonné. Souvent vide quand il n'y a rien d'intéressant à dire — une commande interrompue n'envoie rien et ne débite rien (p. 56).

Forme typique : « The account was only debited if the cash was successfully dispensed » (p. 56, 133).

Le livre recommande de l'écrire **avant** le scénario nominal : on pense ainsi aux protections en écrivant, au lieu de les découvrir après (p. 133).

## Scénario nominal

> The main success scenario is the most common, or perhaps easiest to understand, scenario. […] it definitely will contain no failures. (p. 56)

Ce n'est pas forcément le plus court : c'est celui qui sert de base. Les autres succès s'y raccrochent comme extensions (p. 56).

### Trois sortes d'actions

1. une **interaction** entre deux acteurs ;
2. une **validation** ;
3. un **changement d'état interne** (p. 45, 57).

Chaque action existe pour servir ou protéger l'intérêt d'une partie prenante (p. 44-45).

### Forme de base

```
At time z, actor y does x to actor w with data v
```

Trois formes canoniques (p. 57) :

- `Actor1 verbs actor2 with some data.`
- `The system verifies that the something meets some criteria.`
- `The system changes the something to reflect something.`

### Cinq règles d'écriture

**1. L'étape fait avancer le processus.** Le degré d'avancement dépend du niveau : une étape de cas blanc avance d'un but utilisateur entier (p. 57). Si une étape avance trop peu — « User hits the tab key » —, poser la question « pourquoi ? » jusqu'à obtenir le but réel : « User enters name and address » (p. 58).

**2. Dire qui a le ballon.** À chaque étape, un acteur a le ballon ; il est le sujet de la phrase. À la fin de l'étape, un autre l'a (p. 58).

**3. Grammaire de huitième année.** « Noun… verb… direct object… prepositional phrase. » Si le premier nom manque, on ne sait plus qui a le ballon (p. 58).

**4. Point de vue de l'oiseau.** Écrire la pièce de théâtre, pas le regard du système vers l'extérieur. Non : « Get ATM card and PIN. Deduct amount. » Oui : « The customer puts in the ATM card and PIN. The system deducts the amount » (p. 59).

**5. « Verify », pas « check ».** « Checks » appelle immédiatement « if the check passed… », qui n'est pas un but. Utiliser *verifies*, *validates*, *ensures*, *establishes* (p. 59).

### L'intention, pas l'interface

Une étape dit ce que l'acteur veut accomplir, pas les gestes qu'il fait. Une description de dialogue rend les exigences plus longues, fragiles et contraintes ; elle appartient à la conception d'interface (p. 59). Constantine et Lockwood appellent *essential use cases* ceux qui capturent la sémantique de l'interface (p. 60).

### Taille

Le livre n'a jamais vu un bon cas d'usage avec plus de **11 étapes** ; il recommande **2 à 11** (p. 58, 116). Au-delà, fusionner les étapes ou remonter le niveau de but.

## Idiomes

| Idiome | Usage |
|---|---|
| `User has System A kick System B` | l'acteur contrôle le moment, le système délègue à un acteur secondaire (p. 60) |
| `Do steps x-y until condition` | répétition ; la note de répétition n'est pas numérotée (p. 60-61) |
| `Steps 3-5 can happen in any order` | ordre partiel explicite (p. 62) |

Le livre rappelle que « séquence » est un euphémisme pour **ordre partiel** (p. 41-42). Numéroter ne signifie pas que l'ordre est imposé.

## Numérotation

Les numéros servent **à référencer une étape** dans les extensions, pas à imposer une séquence (p. 62).

Coût : l'énergie de rédaction. Bénéfice : la précision du renvoi. Sur un projet à forte communication directe, la forme *casual* sans numéros suffit ; sur un projet critique, la forme *fully dressed* numérotée aide à vérifier la qualité (p. 63).

Les notes au lecteur ne sont pas numérotées (p. 62).

## Styles acceptables et inacceptables

| Style | Verdict |
|---|---|
| phrase complète (« The customer enters… ») | acceptable (p. 63) |
| théâtre (`Customer: enters…`) | acceptable (p. 64) |
| théâtre avec abréviations (C:, S:) | acceptable si défini en tête (p. 64) |
| liste d'items en virgules | acceptable en brouillon (p. 64) |
| liste d'items tabulée | acceptable quand la liste s'allonge (p. 64) |
| `3. Enter "withdrawal" and amount` | **refusé** : l'acteur manque (p. 64) |
| `3. The customer checks to see whether…` | **refusé** : ce n'est pas le but (p. 64) |
| `if … then … else` dans le scénario nominal | **refusé** : illisible dès le deuxième `if` (p. 69) |

## Gabarit *fully dressed*

```
Use Case: <numéro> <but, groupe verbal actif>
Context of use: <occurrence normale, si nécessaire>
Scope: <portée de conception>
Level: <Strategic | User-goal | Subfunction>
Primary Actor: <rôle>
Stakeholders & Interests: <partie prenante — intérêt>
Precondition: <ce que le SuD garantit>
Success End Condition: <état du monde en cas de succès>
Failed End Protection: <état du monde si le but est abandonné>
Trigger: <ce qui déclenche, y compris un événement temporel>

Main Success Scenario
1. …

Extensions
<étape><lettre>. <condition> : <action ou sous-cas d'usage>

I/O Variations
<variations qui bifurquent le scénario>
```

Reproduit d'après p. 65. Le gabarit *casual* contient les mêmes informations en paragraphes, sans numéros (p. 63, 66).

## Formats alternatifs

| Format | Ce qu'il apporte | Limite |
|---|---|---|
| une colonne numérotée | références précises aux étapes | énergie de rédaction |
| tableau une colonne | lisibilité visuelle | bruit visuel des lignes (p. 66) |
| deux colonnes de Wirfs-Brock | sépare acteur et système | long, ne gère pas les acteurs secondaires (p. 67) |
| RUP, paragraphes | familier en entreprise | verbeux (p. 67-68) |
| diagramme de séquence | outils de navigation | illisible pour le sponsor, texte caché (p. 70, 136) |
| diagramme UML de cas d'usage | table des matières | ni séquence, ni données, ni acteur émetteur (p. 71) |

Le livre conclut : « use cases are fundamentally a text form » (p. 71, 139). Les diagrammes **augmentent** le texte, ils ne le remplacent pas.
