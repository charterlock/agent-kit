# L'ensemble des cas d'usage et les exigences

## Un récit qui se déploie

Tous les cas d'usage forment ensemble une histoire continue (p. 83). Deux ou trois acteurs primaires portent quelques buts très hauts ; chaque cas stratégique nomme les buts utilisateur ; ceux-ci se déploient en sous-fonctions (p. 83).

Un dirigeant peut lire les niveaux hauts et s'arrêter ; un développeur commence au niveau bleu et descend (p. 83).

**Quand a-t-on fini ?** Quand tous les acteurs primaires et tous leurs buts bleus sont identifiés, et que tous les cas bleus — plus les stratégiques et sous-fonctions nécessaires — sont écrits (p. 83).

## Processus métier

Un cas d'usage métier décrit comment l'organisation répond à un événement déclencheur pour satisfaire le but d'un acteur externe et les intérêts des parties prenantes (p. 84). Il s'écrit **exactement** comme un cas d'usage système (p. 84).

### Le risque de mélange des niveaux

Comme les deux se ressemblent, auteurs et lecteurs traversent les niveaux sans le voir : on écrit du comportement système dans un cas métier, ou des opérations métier dans un cas système (p. 84-85).

Remèdes : **étiqueter portée et niveau**, et les relire avant toute lecture (p. 85). Le livre propose aussi un signe visuel (icône, police) pour distinguer les deux (p. 85).

### Ne pas dériver la spécification du processus

> Doing "business system modeling" and then "deriving" the system specification directly will leave you with the same business process you had before. (p. 85)

Le processus cible s'**invente** à partir du processus cœur et des idées technologiques. La spécification système n'en découle pas mécaniquement (p. 85-87).

Le livre préfère écrire le processus **sans technologie**, puis replacer les étapes de contexte dans le cas d'usage système (p. 87).

## Boîte blanche

Deux occasions d'ouvrir le système (p. 88) :

- décrire un processus métier avant de le réorganiser ;
- documenter la conception d'un système ou d'un framework.

Tout le reste des règles s'applique ; on parle simplement aussi des acteurs internes.

## Les exigences manquantes

Les cas d'usage ne contiennent **ni** performances, **ni** règles métier, **ni** conception d'interface, **ni** descriptions de données, **ni** machines à états, **ni** priorité (p. 88).

Trois façons de les rattacher :

1. **en fin de cas d'usage** : priorité, fréquence, performance, date de livraison, acteurs secondaires, questions ouvertes (p. 88) ;
2. **dans un tableau** : une colonne par information, triable par acteur, priorité, avancement (p. 88-89) ;
3. **par lien** : les cas d'usage sont le moyeu, les autres exigences les rayons (p. 89).

### Ne pas forcer la forme

« Use cases are for describing interactions. » Un algorithme de fusion de deux bandes se décrit par une forme algébrique ou tabulaire, pas par un cas d'usage (p. 89). Le livre estime qu'environ **25 %** du fichier d'exigences se prête à la forme cas d'usage (p. 89).

## Descriptions de données

Trois niveaux de précision (p. 90) :

| Niveau | Contenu | Où |
|---|---|---|
| 1 | surnom d'information (« nom, adresse, téléphone ») | dans le cas d'usage |
| 2 | liste des champs | page liée |
| 3 | détails et contrôles de chaque champ | page par champ |

Écrire les surnoms garde le cas d'usage court et robuste : les détails changent sans réécrire le scénario (p. 90).

## Relations UML

Le livre est explicite : « if you spend very much time studying and worrying about the graphics and the relations, then you are spending your energy in the wrong place » (p. 92).

### `includes`

Le cas de base **nomme** le cas inclus dans une étape. C'est la relation normale : chaque étape est un but, et tout but peut devenir un cas d'usage (p. 93). C'est l'équivalent d'un appel de sous-programme (p. 93).

### `extends`

Le cas étendant nomme un point interne du cas de base, une condition, reprend le récit, puis rend la main (p. 93). C'est une **extension qui a débordé** de son cas d'usage (p. 94).

Critique du livre (p. 94-95) :

- UML 1.3 oblige à nommer dans le cas de base les points d'extension — ce qui annule l'intérêt de la relation, qui était de ne pas toucher au document de base ;
- éditer le cas de base déplace les points, donc casse les extensions ;
- exposer les points d'extension dans le diagramme publie les internes et masque le nom du but.

Verdict : « extension points » est une erreur d'UML 1.3 ; ne pas utiliser les cas d'usage d'extension sans très bonne raison, et ne jamais exposer les points d'extension (p. 95).

### `generalizes`

Un cas spécialisé contient tout ce que contient le cas général et participe à ses relations (p. 95). Test : le cas spécialisé peut remplacer le cas général partout (p. 97).

Piège classique : combiner spécialisation d'acteur et spécialisation de cas d'usage. Le dessin « Sales clerk — Close a deal », « Senior Agent — Close a big deal » annonce qu'un vendeur ordinaire peut conclure un gros contrat, ce qui n'est pas l'intention (p. 97).

### Règle pratique

> I always use the "includes" relation between use cases. (p. 133)

En cinq ans, le livre a vu **trois** occasions où `extends` était approprié (p. 134). Écrire en texte rend ces relations naturelles : elles ne deviennent un problème que si l'on se concentre sur elles (p. 92-93).

## Ce que le diagramme peut et ne peut pas

Le diagramme UML de cas d'usage ne montre **ni la séquence, ni les données, ni l'acteur qui agit** (p. 71). Il sert de :

- table des matières ;
- diagramme de contexte (acteurs et buts) ;
- vue d'ensemble de la décomposition, sur un ou deux niveaux.

Le texte porte le cas d'usage ; le diagramme aide à localiser le texte à lire (p. 71, 139).
