# Les trois artefacts et leurs engagements

> « Scrum's artifacts represent work or value. They are designed to maximize transparency of key information. Thus, everyone inspecting them has the same basis for adaptation. » (p. 10)

Chaque artefact porte un **engagement** qui le rend inspectable :

| Artefact | Ce qu'il représente | Engagement | Question à laquelle il répond | Redevable | Page |
|---|---|---|---|---|---|
| **Product Backlog** | Une liste émergente et ordonnée de ce qu'il faut pour améliorer le produit. | **Product Goal** | Vers quel état futur du produit allons-nous ? | Product Owner | 10-11 |
| **Sprint Backlog** | Le plan du Sprint : pourquoi, quoi, comment. | **Sprint Goal** | Pourquoi ce Sprint est-il utile ? | Developers | 11 |
| **Increment** | Un pas concret et utilisable vers le Product Goal. | **Definition of Done** | Cet item est-il vraiment fini ? | Developers | 11-12 |

> « These commitments exist to reinforce empiricism and the Scrum values for the Scrum Team and their stakeholders. » (p. 10)

Un artefact sans son engagement n'est plus un artefact Scrum : il reste une liste, un plan ou du code, mais il ne donne plus la base commune d'inspection et d'adaptation.

## 1. Product Backlog

> « The Product Backlog is an emergent, ordered list of what is needed to improve the product. It is the single source of work undertaken by the Scrum Team. » (p. 10)

| Propriété | Ce que le guide dit | Page |
|---|---|---|
| **Émergent** | La liste évolue ; elle n'est pas figée à l'avance. | 10 |
| **Ordonné** | L'ordre est une décision, pas un tri alphabétique ou par date. | 10 |
| **Source unique** | C'est la seule source de travail de l'équipe Scrum. | 10 |
| **Prêt** | Un item est prêt pour la sélection au Planning quand l'équipe peut le finir dans **un Sprint**. | 10-11 |
| **Affinage** | Activité continue : découper et préciser les items, ajouter description, ordre et taille. | 11 |
| **Taille** | Les Developers qui feront le travail sont responsables de l'estimation ; le PO peut les influencer en aidant à comprendre et choisir les compromis. | 10-11 |

> « Product Backlog items that can be Done by the Scrum Team within one Sprint are deemed ready for selection in a Sprint Planning event. They usually acquire this degree of transparency after refining activities. » (p. 10-11)

**Ce que « prêt » veut dire ici — et seulement ici** : l'item tient dans un Sprint. Le guide ne parle ni d'INVEST, ni de critères d'acceptation, ni de valeur utilisateur. Ces critères viennent de `user-stories` (Cohn, ch. 2 et 7) et ne doivent pas être présentés comme des règles Scrum.

**Ce que le guide ne dit pas** : qui écrit les items, à quel niveau de détail, ni sous quelle forme. Il dit que le PO est redevable de leur création et de leur clarté (p. 6), et que les Developers les estiment (p. 10-11).

## 2. Product Goal

> « The Product Goal describes a future state of the product which can serve as a target for the Scrum Team to plan against. The Product Goal is in the Product Backlog. The rest of the Product Backlog emerges to define "what" will fulfill the Product Goal. » (p. 11)

| Règle | Ce que le guide dit | Page |
|---|---|---|
| **Nature** | Un état futur du produit, une cible pour planifier. | 11 |
| **Emplacement** | Dans le Product Backlog. | 11 |
| **Rôle** | Le reste du backlog émerge pour définir **quoi** réalisera cet objectif. | 11 |
| **Horizon** | Objectif de long terme de l'équipe. | 11 |
| **Un seul à la fois** | L'équipe doit réaliser **ou abandonner** un objectif avant d'en prendre un autre. | 11 |
| **Produit** | Un véhicule pour délivrer de la valeur, avec une frontière claire, des parties prenantes connues, des utilisateurs ou clients bien définis ; peut être un service, un produit physique ou quelque chose de plus abstrait. | 11 |

**Conséquence** : un backlog sans Product Goal est une liste de tâches sans cible. Le guide fait du Product Goal l'engagement du Product Backlog (p. 10-11) ; le retirer, c'est retirer la base de l'inspection.

## 3. Sprint Backlog

> « The Sprint Backlog is composed of the Sprint Goal (why), the set of Product Backlog items selected for the Sprint (what), as well as an actionable plan for delivering the Increment (how). » (p. 11)

> « The Sprint Backlog is a plan by and for the Developers. It is a highly visible, real-time picture of the work that the Developers plan to accomplish during the Sprint in order to achieve the Sprint Goal. » (p. 11)

| Règle | Ce que le guide dit | Page |
|---|---|---|
| **Contenu** | Pourquoi (Sprint Goal), quoi (items sélectionnés), comment (plan actionnable). | 11 |
| **Propriété** | Un plan **par et pour** les Developers. | 11 |
| **Mise à jour** | Mis à jour tout au long du Sprint, à mesure que l'équipe apprend. | 11 |
| **Niveau de détail** | Assez détaillé pour inspecter le progrès au Daily Scrum. | 11 |

**Conséquence** : un Sprint Backlog imposé par le PO ou le SM contredit le texte. Le PO peut négocier le périmètre avec les Developers (p. 8, 11), mais le plan de réalisation appartient aux Developers (p. 9, 11).

## 4. Sprint Goal

> « The Sprint Goal is the single objective for the Sprint. Although the Sprint Goal is a commitment by the Developers, it provides flexibility in terms of the exact work needed to achieve it. The Sprint Goal also creates coherence and focus, encouraging the Scrum Team to work together rather than on separate initiatives. » (p. 11)

| Règle | Ce que le guide dit | Page |
|---|---|---|
| **Création** | Créé pendant le Sprint Planning, puis ajouté au Sprint Backlog. | 11 |
| **Finalisation** | Doit être finalisé avant la fin du Planning. | 8 |
| **Engagement** | Engagement des Developers. | 11 |
| **Flexibilité** | Le travail exact pour l'atteindre peut changer. | 11 |
| **Négociation** | Si le travail diffère de l'attendu, les Developers collaborent avec le PO pour négocier le périmètre **sans affecter le Sprint Goal**. | 11 |
| **Cohérence** | Il encourage l'équipe à travailler ensemble plutôt que sur des initiatives séparées. | 11 |

**Différence avec le Product Goal** : le Product Goal est l'objectif de long terme du produit (p. 11) ; le Sprint Goal est l'objectif unique d'un Sprint (p. 11). Un Sprint Goal qui recopie le Product Goal ne dit rien sur ce Sprint ; un Sprint Goal qui n'y contribue pas est une initiative séparée.

## 5. Increment

> « An Increment is a concrete stepping stone toward the Product Goal. Each Increment is additive to all prior Increments and thoroughly verified, ensuring that all Increments work together. In order to provide value, the Increment must be usable. » (p. 11-12)

| Règle | Ce que le guide dit | Page |
|---|---|---|
| **Additif** | Chaque Increment s'ajoute à tous les précédents et est vérifié pour que l'ensemble fonctionne. | 11-12 |
| **Utilisable** | Pour apporter de la valeur, il doit être utilisable. | 12 |
| **Plusieurs par Sprint** | Plusieurs Increments peuvent être créés dans un Sprint. | 12 |
| **Présentation** | La somme des Increments est présentée à la Sprint Review. | 12 |
| **Livraison anticipée** | Un Increment peut être livré aux parties prenantes avant la fin du Sprint. | 12 |
| **Pas une porte** | « The Sprint Review should never be considered a gate to releasing value. » | 12 |
| **Seuil** | Un travail ne fait partie d'un Increment que s'il respecte la Definition of Done. | 12 |

**Conséquence** : la Review n'est pas un comité de mise en production. Si le DoD est respecté, l'Increment peut être livré avant la Review (p. 12). La Review inspecte le résultat et adapte la suite ; elle ne « valide » pas la livraison.

## 6. Definition of Done

> « The Definition of Done is a formal description of the state of the Increment when it meets the quality measures required for the product. » (p. 12)

> « The moment a Product Backlog item meets the Definition of Done, an Increment is born. » (p. 12)

| Situation | Ce que le guide exige | Page |
|---|---|---|
| L'item respecte le DoD | Un Increment est né ; il peut être livré et présenté. | 12 |
| L'item ne respecte pas le DoD | Il ne peut être **ni livré ni même présenté** à la Sprint Review ; il retourne au Product Backlog. | 12 |
| Le DoD fait partie des standards de l'organisation | Toutes les équipes Scrum doivent le suivre **au minimum**. | 12 |
| Il n'existe pas de standard d'organisation | L'équipe Scrum doit créer un DoD adapté au produit. | 12 |
| Plusieurs équipes travaillent ensemble sur un produit | Elles doivent définir et respecter **le même** DoD. | 12 |
| Les Developers | Ils sont tenus de se conformer au DoD. | 12 |

Le DoD crée la transparence : il donne à tous une compréhension partagée de ce qui a été accompli dans l'Increment (p. 12). C'est pourquoi un DoD vague (« code écrit », « ça marche chez moi ») ne remplit pas sa fonction : il ne permet pas de distinguer ce qui est fini de ce qui ne l'est pas.

**Ce que le guide ne dit pas** : le contenu du DoD. Il ne liste ni tests, ni revue de code, ni documentation, ni critères de performance. Ces éléments sont à décider par l'équipe (ou par l'organisation, comme minimum), pas à importer d'un modèle.

## 7. Quatre confusions à éviter

1. **Product Goal ≠ Sprint Goal ≠ DoD.** Le premier est un état futur du produit (p. 11) ; le second est l'objectif d'un Sprint (p. 11) ; le troisième est le seuil de qualité d'un Increment (p. 12). Les confondre produit soit un backlog sans cap, soit un Sprint sans objectif, soit un Increment non fini.
2. **Increment ≠ release.** Le guide dit qu'un Increment **peut** être livré avant la fin du Sprint (p. 12) ; il ne définit pas la release, le déploiement ou la mise en production. La Review n'est pas une porte de release (p. 12).
3. **« Done » ≠ « code écrit ».** Un item qui ne respecte pas le DoD ne peut pas être présenté (p. 12). Le code écrit mais non vérifié n'est pas un Increment.
4. **« Prêt » (backlog) ≠ « prête » (story).** Le guide dit qu'un item est prêt quand il tient dans un Sprint (p. 10-11). La readiness de Cohn (INVEST, testabilité, découpe) est un ajout du kit, pas une règle Scrum.

## 8. Refus explicites

| Demande | Réponse |
|---|---|
| « Ajoute une Definition of Ready au guide. » | Refuser de l'attribuer au guide : il ne définit que « finissable dans un Sprint » (p. 10-11). Une Definition of Ready est une pratique d'équipe, à signaler comme telle. |
| « Le PO peut déléguer sa redevabilité au chef de projet. » | Refuser : il peut déléguer le travail, mais reste redevable (p. 6). |
| « On présentera quand même l'item non fini à la Review. » | Refuser : un item qui ne respecte pas le DoD ne peut être ni livré ni présenté ; il retourne au backlog (p. 12). |
| « La Review autorise la mise en production. » | Refuser : la Review n'est pas une porte de release ; un Increment peut être livré avant la fin du Sprint (p. 12). |
| « Baisse le DoD pour finir le Sprint. » | Refuser : les Developers doivent se conformer au DoD (p. 12) ; l'abaisser pour passer est une violation de la transparence (p. 3-4). Le guide ne prévoit pas de « DoD de fin de Sprint ». |
| « Donne-moi le format des items du backlog. » | Le guide ne le fournit pas. Renvoyer à `user-stories` pour la story, à `use-cases` pour le scénario. |
| « Combien d'Increments par Sprint ? » | Le guide dit « plusieurs peuvent être créés » (p. 12) sans fixer de nombre. Ne pas inventer de quota. |
