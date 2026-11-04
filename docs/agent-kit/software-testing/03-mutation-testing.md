# Mutation testing — le cœur

Chapitre 9 (p. 318-339 du PDF), sections 9.1 et 9.2. C'est le chapitre central de la tranche : la mutation appliquée au code. Les applications (intégration, spécification, grammaires) et la subsumption sont dans `04-mutation-applications.md`.

## Ce qu'est la mutation

La mutation part d'une idée simple : un mutant est une **variation syntaxique** d'un artefact — le plus souvent un programme. Si les tests ne font pas échouer le mutant, c'est qu'ils ne « voient » pas le changement qu'il introduit (p. 323).

> Mutation is always based on a set of "mutation operators," which are expressed with respect to a "ground" string. (p. 323)

Trois définitions fondent la mécanique (p. 323) :

| Définition | Contenu |
|---|---|
| *Ground string* (9.44) | Une chaîne qui est **dans** la grammaire (pour un programme : le programme sous test). |
| *Mutation operator* (9.45) | Une règle qui spécifie des variations syntaxiques d'une chaîne. |
| *Mutant* (9.46) | Le résultat d'**une** application d'un opérateur de mutation. |

Un mutant = une seule application d'un seul opérateur. La preuve théorique et expérimentale recommande de **ne muter qu'un élément à la fois** ; les « higher order mutants » (plusieurs changements) sont une exception avancée, pas la règle (p. 324).

## Tuer un mutant, et le score

Un test **tue** un mutant si la sortie du mutant diffère de la sortie du programme original (p. 325) :

> Definition 9.47 Killing Mutants: Given a mutant m … and a test t, t is said to kill m if and only if the output of t on P is different from the output of t on m. (p. 329)

La couverture par mutation est donc définie par le fait de tuer (p. 325) :

| Critère | Exigence |
|---|---|
| *Mutation Coverage* (9.34) | Pour chaque mutant m : le tuer. |

La couverture se résume au **mutation score** : le rapport des mutants tués sur le total des mutants (p. 325). Un ensemble de tests qui tue tous les mutants est dit **adequate** relativement à ces mutants (p. 334).

Le livre classe la mutation parmi les critères « high-end » : plus efficace que la plupart, mais plus coûteux, et utilisé comme « gold standard » dans les études qui comparent les critères (p. 325). Le nombre de mutants est généralement **plus grand que pour tout autre critère** (p. 325).

## Les trois mutants à écarter

Avant de compter le score, il faut écarter trois catégories (p. 328) :

| Catégorie | Définition | Sort |
|---|---|---|
| **Stillborn** | Syntaxiquement illégal, attrapé par le compilateur. | Ne pas générer, ou jeter aussitôt. |
| **Trivial** | Tué par presque n'importe quel test. | N'apporte rien. |
| **Equivalent** | Fonctionnellement identique au programme : toujours la même sortie, aucun test ne peut le tuer. | Infeasible test requirement ; doit être détecté et écarté. |

> Detecting equivalent mutants, just like detecting infeasible paths, is an undecidable problem. (p. 332)

Le mutant équivalent est le miroir exact de l'infaisabilité du chapitre 5 : indécidable en général, mais **prouvable** cas par cas par manipulation algébrique ou *program slicing* (p. 332). C'est la partie de la mutation qui reste humaine.

## Kill fort et kill faible

On distingue deux forces de kill (p. 330-331) :

| Notion | Définition | Critère |
|---|---|---|
| *Strong kill* (9.48) | La **sortie** du mutant diffère. | Strong Mutation Coverage (9.37) |
| *Weak kill* (9.49) | L'**état** immédiatement après la ligne mutée diffère, sans exiger la propagation. | Weak Mutation Coverage (9.38) |

La mutation faible vérifie l'infection mais pas la propagation : un état incorrect qui ne se propage pas compte comme tué en faible, pas en fort. L'exemple du chapitre le montre proprement : `X = -6` infecte (l'état diffère) mais ne propage pas (6 et 0 sont tous deux pairs), donc tue en faible, pas en fort (p. 332). Le livre note que la différence entre les deux est **très petite en pratique** (p. 330).

## Le processus de mutation

Le processus type (p. 333-334, Figure 9.2) :

1. **Générer** les mutants du programme sous test (automatique).
2. **Écarter** les mutants équivalents, si possible par heuristique (automatique, partiel).
3. **Exécuter** les tests d'abord sur l'original, puis sur les mutants ; un mutant dont la sortie diffère est **mort** (strongly killed) et n'est plus exécuté.
4. **Éliminer** les tests qui ne tuent aucun mutant (« ineffective »).
5. **Calculer** le mutation score = mutants morts / mutants non équivalents.
6. **Si le score < seuil**, générer des tests visant les mutants survivants, et recommencer.
7. **Examiner** les sorties des tests efficaces et corriger les fautes trouvées.

> In practice, if the software contains a fault, there will usually be a set of mutants that can only be killed by a test case that also detects that fault. (p. 334)

C'est la **prémisse fondamentale** de la mutation : tuer le mutant exige un test qui aurait aussi détecté la faute réelle. Elle justifie tout le procédé, mais elle est une observation empirique, pas un théorème.

## Concevoir les opérateurs

Les opérateurs de mutation sont **par langage**, et conçus dans deux buts (p. 330) : imiter les erreurs typiques des programmeurs, ou forcer des heuristiques de test connues. L'opérateur `failOnZero()` est l'exemple du second but : il force le testeur à donner la valeur zéro à chaque expression (p. 330).

L'ensemble « effectif » d'opérateurs de programme retenu par le livre (p. 335-339) :

| Opérateur | Effet |
|---|---|
| **ABS** | Enveloppe une expression de `abs()`, `negAbs()`, `failOnZero()`. |
| **AOR** | Remplace un opérateur arithmétique par un autre, ou par `leftOp`/`rightOp`/`mod`. |
| **ROR** | Remplace un opérateur relationnel par un autre, ou par `trueOp`/`falseOp`. |
| **COR** | Remplace un opérateur logique par un autre, ou par `trueOp`/`falseOp`/`leftOp`/`rightOp`. |
| **SOR** | Remplace un opérateur de décalage par un autre ou par `leftOp`. |
| **LOR** | Remplace un opérateur bit-à-bit par un autre ou par `leftOp`/`rightOp`. |
| **ASR** | Remplace un opérateur d'affectation par un autre. |
| **UOI** | Insère un opérateur unaire devant une expression. |
| **UOD** | Supprime un opérateur unaire. |
| **SVR** | Remplace une référence de variable par une autre du même type. |
| **BSR** | Remplace une instruction par `Bomb()` (échoue dès qu'elle est atteinte). |

`BSR` est le mutant qui force la couverture d'instruction : le tuer exige d'atteindre l'instruction. C'est par ce genre d'opérateur que la mutation subsume les critères locaux (voir `04`).

### Mutation sélective

Le coût vient du nombre de mutants. Deux stratégies de réduction (p. 335) : **échantillonner** aléatoirement, ou ne garder que les opérateurs **effectifs**. Un opérateur est effectif si les tests qui tuent ses mutants tuent aussi, avec très forte probabilité, les mutants des autres opérateurs (définition 9.50, p. 335). Le livre conclut qu'un ensemble réduit (insertion d'unaires, modification d'unaires/binaires) suffit à l'essentiel.

## Ce que le chapitre ne donne pas

- **Aucun seuil.** Le score 1.00 est « usually impractical » ; le seuil est laissé au testeur (p. 334).
- **Aucun outil actuel.** Mothra, muJava et Jester sont des exemples historiques ou pédagogiques (p. 329, 348).
- **Le nombre de mutants** est donné comme proportionnel à `O(Refs × Vars)` — une borne de complexité, pas un plan de dimensionnement (p. 329).
