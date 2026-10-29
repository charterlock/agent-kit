# DDD — carte de lecture

Référence de travail pour les agents qui modélisent et codent un domaine métier.

**Source** : Eric Evans, *Domain-Driven Design: Tackling Complexity in the Heart of Software*, manuscrit final du 15 avril 2003 (359 pages). Les numéros de page cités (`p. 142`) renvoient à **ce** PDF. Dans l'édition Addison-Wesley reliée, la pagination diffère : se fier aux titres de chapitre, pas aux numéros.

## Ce que ce kit contient

| Fichier | Contenu | Pages du livre |
|---|---|---|
| `01-language-and-model.md` | Domaine, modèle, knowledge crunching, UBIQUITOUS LANGUAGE, MODEL-DRIVEN DESIGN | 12-48 |
| `02-building-blocks.md` | Couches, associations, ENTITY, VALUE OBJECT, SERVICE, MODULES, AGGREGATE, FACTORY, REPOSITORY | 49-114 |
| `03-deep-modeling.md` | Refactoring vers l'insight, percées, concepts implicites, contraintes, processus, SPECIFICATION | 133-169 |
| `04-supple-design.md` | Design souple, design déclaratif, patterns d'analyse et de conception | 170-232 |
| `05-strategic-design.md` | BOUNDED CONTEXT, CONTEXT MAP, relations entre contextes, distillation, structure à grande échelle | 233-348 |
| `06-glossary.md` | Dictionnaire des termes du livre | 353-355 |
| `07-pattern-catalog.md` | Table unique de tous les patterns : page, question, quand l'utiliser, quand s'abstenir | — |

## Les quatre parties du livre, et ce qu'elles servent à faire

| Partie | Titre | Question à laquelle elle répond | Pages |
|---|---|---|---|
| I | Putting the Domain Model to Work | Pourquoi le modèle doit vivre dans le code, et comment l'équipe en parle | 12-48 |
| II | Building Blocks of a Model-Driven Design | Comment exprimer un modèle au niveau des éléments : objets, agrégats, cycles de vie | 49-114 |
| III | Refactoring Toward Deeper Insight | Comment trouver un modèle *meilleur* : implicite → explicite, design souple | 133-232 |
| IV | Strategic Design | Comment découper et coordonner quand un modèle ne suffit plus | 233-348 |
| V | Conclusions | Ce qui survit à un projet, et ce que le DDD ne promet pas | 349-359 |

## Où chercher quoi

| Question concrète | Chapitre | Fichier |
|---|---|---|
| « Ce concept est-il une ENTITY ou un VALUE OBJECT ? » | 5 | `02-building-blocks.md` |
| « Où couper mon agrégat ? Qui a le droit de référencer quoi ? » | 6 | `02-building-blocks.md` |
| « Puis-je sauvegarder cet objet sans revalider le total ? » | 6 | `02-building-blocks.md` |
| « Une règle métier qui ne rentre dans aucun objet » | 9 | `03-deep-modeling.md` |
| « Ce service doit-il exister ? » | 5 | `02-building-blocks.md` |
| « Le nom de cette méthode dit-il ce qu'elle fait ? » | 10 | `04-supple-design.md` |
| « Pourquoi ce code est-il pénible à modifier ? » | 10 | `04-supple-design.md` |
| « Faut-il un deuxième modèle/service pour cette partie ? » | 14 | `05-strategic-design.md` |
| « Comment intégrer ce legacy sans qu'il contamine le modèle ? » | 14 | `05-strategic-design.md` |
| « Qu'est-ce qui est vraiment le cœur de mon produit ? » | 15 | `05-strategic-design.md` |
| « Mon architecture globale est-elle trop rigide ? » | 16 | `05-strategic-design.md` |
| « Par où commencer ? » | 17 | `05-strategic-design.md` |

## Trois parcours de lecture

**Agent qui écrit du code de domaine** — `01` (langage et modèle), `02` (building blocks), `04` (design souple). Le reste à la demande.

**Agent qui conçoit une découpe de système ou intègre un legacy** — `01`, `05`, puis `03` pour les concepts implicites.

**Agent qui relit du code** — `07` (catalogue) comme index, puis le fichier correspondant au pattern suspecté ; `02` pour les invariants d'agrégat, `04` pour les odeurs de design.

## Les cinq idées que le livre répète

1. **Le modèle doit être dans le code**, pas dans un document à côté (MODEL-DRIVEN DESIGN, p. 38).
2. **Le langage de l'équipe est le modèle** : un terme absent du code est un signal d'alarme (UBIQUITOUS LANGUAGE, p. 25 ; p. 145).
3. **La connaissance se broie** : beaucoup d'essais, des concepts abandonnés, des modèles retournés (p. 19-23).
4. **Les frontières sont un choix de conception**, pas une donnée du réel : ni pour l'agrégat (p. 90), ni pour le contexte (p. 238).
5. **Le DDD coûte cher et se mérite** : sur-ingénierie, couches inutiles et frameworks déclaratifs sont des échecs aussi fréquents que l'absence de modèle (p. 170, 192).

## Ce que le livre ne donne pas

- **Aucune méthode pas à pas.** Evans refuse explicitement le « livre de recettes » (p. 133) : la modélisation est « aussi intrinsèquement non structurée que n'importe quelle exploration ».
- **Aucun catalogue exhaustif de refactorings de modèle** : il juge qu'un catalogue complet n'est pas près d'exister (p. 133).
- **Aucune garantie de résultat** : les percées « ne sont pas une technique, c'est un événement » (p. 136).
- **Aucune prescription d'outil.** UML, DSL, frameworks déclaratifs : le livre en donne les usages et les dangers, jamais un choix par défaut.

Un agent qui applique ce livre doit donc produire des **jugements argumentés et traçables**, pas des procédures.
