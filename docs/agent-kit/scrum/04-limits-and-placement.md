# Limites du guide et place dans le kit

## 1. Un cadre immuable, volontairement incomplet

Le guide se termine par une phrase qui interdit les compromis partiels :

> « The Scrum framework, as outlined herein, is immutable. While implementing only parts of Scrum is possible, the result is not Scrum. Scrum exists only in its entirety and functions well as a container for other techniques, methodologies, and practices. » (p. 13)

Mais il commence par reconnaître qu'il ne dit pas tout :

> « As Scrum is being used, patterns, processes, and insights that fit the Scrum framework as described in this document, may be found, applied and devised. Their description is beyond the purpose of the Scrum Guide because they are context sensitive and differ widely between Scrum uses. » (p. 1)

Les deux limites vont ensemble :

- **Immuable** : on ne peut pas retirer un événement, une redevabilité ou un artefact et appeler le résultat « Scrum » (p. 13).
- **Incomplet** : le guide ne fournit pas les tactiques. Elles sont ailleurs, parce qu'elles dépendent du contexte (p. 1, 3).

**Conséquence pour un agent** : « Scrum » n'est pas un label qu'on pose sur une organisation partielle. Si une pièce manque, il faut le dire — et nommer ce qui manque — plutôt que de compléter le guide par invention.

## 2. Ce que le guide ne définit pas

| Question | Ce que le guide dit — ou ne dit pas | Où la chercher dans le kit |
|---|---|---|
| **Estimation, points, vélocité** | Rien. Il mentionne burn-downs, burn-ups et flux cumulés comme pratiques de prévision utiles, mais subordonnées à l'empirisme (p. 8). | `user-stories` (Cohn, ch. 8) pour l'estimation des stories ; aucun skill ne couvre la vélocité comme règle Scrum. |
| **Format d'un item de backlog** | Rien. Le PO crée et communique les items (p. 6), les Developers les estiment (p. 10-11), mais la forme n'est pas définie. | `user-stories` pour la story ; `use-cases` pour le scénario. |
| **Readiness au-delà d'un Sprint** | Un item est prêt s'il peut être fini dans un Sprint (p. 10-11). Rien de plus. | `user-stories` (INVEST, readiness) — à présenter comme un ajout du kit. |
| **Critères d'acceptation** | Rien. | `outside-in-tdd` pour le test d'acceptation ; `user-stories` pour les scénarios de la story. |
| **Pratiques d'ingénierie** | Rien. Scrum entoure les pratiques existantes ou les rend inutiles (p. 3). | `tdd-by-example`, `outside-in-tdd`, `refactoring`, `clean-code`, `clean-architecture`, `resilience`. |
| **Découverte produit** | Rien. Le guide ne dit pas quoi construire ni comment choisir un problème. | `framing-outcomes`, `mapping-opportunities`, et les digests `docs/agent-kit/continuous-discovery/` et `docs/agent-kit/jtbd/`. |
| **Mesure de la valeur** | Le mot *value* n'est pas défini ; le PO est redevable de la maximiser (p. 5-6). | `framing-outcomes` pour formuler un résultat mesurable. Ne pas inventer un score « Scrum ». |
| **Mise à l'échelle** | Une seule phrase : une équipe trop grande devrait se réorganiser en plusieurs équipes cohésives partageant le même Product Goal, backlog et PO (p. 5). Aucun framework. | Aucun skill : le kit ne couvre ni SAFe, ni LeSS, ni Nexus. |
| **Gestion des parties prenantes** | La collaboration est nommée (p. 5, 9), jamais outillée. | `conducting-weekly-customer-interviews` pour le contact client ; sinon, hors kit. |
| **Résolution de conflit** | « Trying to convince the Product Owner » (p. 6). Rien d'autre. | Hors kit. Ne pas inventer une procédure. |
| **Contrats, budgets, RH, cycle de vie produit** | Rien. | Hors kit : ce sont des décisions d'organisation, pas des règles Scrum. |
| **Architecture** | Rien. | `architecture-practice`, `clean-architecture`. |
| **Comportement sous panne** | Rien. | `resilience`. |

**Règle de lecture** : chaque fois qu'une question sort de ce tableau, l'agent doit dire « le guide ne le dit pas » avant de proposer une pratique. Une pratique peut être bonne ; elle n'est pas Scrum.

## 3. Place dans le kit

| La question posée | Autorité |
|---|---|
| À qui revient cette décision, et quel artefact ou événement la rend inspectable ? | `scrum` |
| Cette story est-elle prête, et comment la découper ? | `user-stories` |
| Quel résultat produit poursuivre, et comment le mesurer ? | `framing-outcomes` |
| Quel travail le client cherche-t-il à accomplir ? | `defining-core-functional-jobs` puis `mapping-jobs` |
| Comment structurer et prioriser les opportunités ? | `mapping-opportunities`, `prioritizing-opportunities`, `generating-solutions` |
| Comment écrire ce comportement en scénario complet ? | `use-cases` |
| Quel test d'acceptation prouve que c'est fini ? | `outside-in-tdd` |
| Quel test unitaire écrire maintenant ? | `tdd-by-example` |
| Le code est-il lisible et sain ? | `clean-code`, `refactoring` |
| Où tracer une frontière, et dans quel sens vont les dépendances ? | `clean-architecture` |
| Quelles structures d'architecture documenter et évaluer ? | `architecture-practice` |
| Que fait le système quand une dépendance tombe ? | `resilience` |

**Le guide fournit le contenant, pas le contenu.** Il dit qui décide, quand on inspecte et ce qui rend un travail visible. Il ne dit ni quel travail faire (découverte), ni comment l'écrire (story, cas d'usage), ni comment le prouver (test), ni comment le structurer (architecture).

## 4. Ce que l'agent doit refuser

| Demande | Réponse |
|---|---|
| « Donne-moi la recette Scrum complète, étape par étape. » | Refuser : le guide est volontairement incomplet et laisse les tactiques au contexte (p. 1, 3). |
| « On applique les événements mais pas les redevabilités. » | Refuser : le cadre est immuable ; une partie ne fait pas Scrum (p. 13). |
| « Cite un résumé du guide plutôt que le guide. » | Refuser : le guide est court, gratuit et paginé ; un résumé ne permet pas de vérifier une règle (p. 1-13). |
| « Utilise SAFe / LeSS et appelle ça Scrum. » | Refuser : le guide ne décrit aucun framework de mise à l'échelle ; il dit seulement de réorganiser en équipes partageant objectif, backlog et PO (p. 5). |
| « Ajoute une règle qui n'est pas dans le guide, mais qui marche. » | La présenter comme une pratique, jamais comme une règle Scrum (p. 1, 13). |
| « Le Daily est un rapport de statut. » | Refuser : 15 minutes pour les Developers, structure choisie par eux, plan pour le jour suivant (p. 9). |
| « La Review est une porte de release. » | Refuser : la Review n'est pas une porte ; un Increment peut être livré avant la fin du Sprint (p. 12). |
| « Le DoD, c'est quand le code est écrit. » | Refuser : le DoD est une description formelle de l'état de l'Increment conforme aux mesures de qualité (p. 12). |

## 5. Comment citer ce guide

- **Édition** : novembre 2020, 13 pages imprimées. Le texte emploie *accountabilities* (p. 5), *Developers* (p. 5) et *Product Goal* (p. 11). Citer une autre édition avec ces pages serait invérifiable : le digest ne le fait pas.
- **Pagination** : page imprimée = page PDF − 1. Une citation `p. 5` renvoie à la page imprimée 5, PDF 6.
- **Licence** : CC BY-SA 4.0 (mention en p. 1 et 13). Le kit n'en reproduit pas le texte intégral ; il en cite des phrases courtes, attribuées et paginées.
- **Autorité** : le guide est la définition du cadre. Un article, un blog ou un framework commercial ne le complète pas ; il propose une pratique, ce qui n'est pas la même chose (p. 1, 13).

## 6. Trous nommés

Les questions suivantes restent ouvertes après lecture du guide. Elles ne sont pas des oublis du digest : le texte ne les traite pas.

| Question | État |
|---|---|
| Comment estimer un item ? | Non traité. Cohn (ch. 8) couvre l'estimation des stories ; ce n'est pas une règle Scrum. |
| Combien de temps doit durer chaque événement pour un Sprint de deux semaines ? | Non traité : le guide dit seulement « usually shorter » (p. 9, 10). |
| Qui anime le Daily, le Planning, la Review ? | Non traité. Le SM s'assure que les événements ont lieu et sont productifs (p. 6), sans rôle d'animation défini. |
| Que faire d'un item qui ne respecte pas le DoD ? | Traité : il retourne au Product Backlog (p. 12). |
| Peut-on changer le DoD en cours de Sprint ? | Non traité explicitement. Le guide exige que les Developers s'y conforment (p. 12) ; l'abaisser pour passer contredit la transparence (p. 3-4). C'est une interprétation, pas une citation. |
| Comment mettre à l'échelle au-delà d'une équipe ? | Une phrase (p. 5), aucun framework. |
| Comment mesurer la valeur d'un Increment ? | Non traité : *value* n'est pas défini. |
| Peut-on avoir plusieurs Product Owners sur un produit ? | Non traité. Le guide dit « one Product Owner » par équipe (p. 5) et « one person, not a committee » (p. 6). Le cas de plusieurs équipes partageant un produit est traité par le partage du **même** PO (p. 5). |

Un trou nommé vaut mieux qu'une règle inventée : c'est la même discipline que le reste du kit.
