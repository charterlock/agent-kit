---
name: scrum
description: Décider à qui revient une décision Scrum et par quel artefact ou événement elle devient inspectable — redevabilités Developers/Product Owner/Scrum Master, Sprint, cinq événements, Product Backlog/Product Goal, Sprint Backlog/Sprint Goal, Increment/Definition of Done. Use when a team asks who owns a decision, whether an event or artifact is mandatory, whether a partial adoption still counts as Scrum, or when a ritual is corrupted into a status meeting or a release gate. Pour découper une story, story-slicing ; pour le test d'acceptation, outside-in-tdd ; pour le résultat produit, framing-outcomes.
---

# Scrum — Schwaber & Sutherland (Guide 2020)

Référence complète : `docs/agent-kit/scrum/` (`01-theory-values-team.md` pour les redevabilités, `02-events.md` pour les événements, `03-artifacts.md` pour les artefacts, `04-limits-and-placement.md` pour les limites).

**Périmètre** : ce skill possède **l'attribution des décisions dans le cadre Scrum** — qui est redevable, dans quel artefact, au cours de quel événement, et ce qui rend la décision inspectable. Il ne possède ni la découpe d'une story (`user-stories`), ni le test d'acceptation (`outside-in-tdd`), ni le résultat produit (`framing-outcomes`), ni l'architecture (`architecture-practice`).

**Postulat de lecture** : Scrum est un **contenant**, pas une méthode de gestion de projet. Le guide définit ce qui est obligatoire et laisse les tactiques au contexte (p. 1, 3). Il est **immuable** : en appliquer une partie donne autre chose que Scrum (p. 13). Ce skill sert à trancher une redevabilité et à refuser une corruption — pas à inventer la procédure qui manque.

## 1. Répartition — qui juge quoi

| La question posée | Skill |
|---|---|
| À qui revient cette décision, et quel artefact la rend inspectable ? | ce skill |
| Cette story est-elle prête, et comment la découper ? | `user-stories` |
| Ce travail est trop gros — où et comment le couper ? | `story-slicing` |
| Quel résultat produit poursuivre, et comment le mesurer ? | `framing-outcomes` |
| Quel travail le client cherche-t-il à accomplir ? | `defining-core-functional-jobs` puis `mapping-jobs` |
| Comment écrire ce comportement en scénario complet ? | `use-cases` |
| Quel test d'acceptation prouve que c'est fini ? | `outside-in-tdd` |
| Quel test unitaire écrire maintenant ? | `tdd-by-example` |
| Quelles structures d'architecture documenter ? | `architecture-practice` |
| Que fait le système quand une dépendance tombe ? | `resilience` |

## 2. Les règles dures

1. **Trois redevabilités, une seule équipe.** Un Scrum Master, un Product Owner, des Developers ; pas de sous-équipes ni de hiérarchies (p. 5).
2. **Le PO est une personne, pas un comité.** Il est redevable de maximiser la valeur et de gérer le Product Backlog ; il peut déléguer le travail, jamais la redevabilité (p. 5-6).
3. **Le SM ne décide ni de l'ordre du backlog, ni des tâches.** Il est redevable de l'établissement de Scrum et de l'efficacité de l'équipe ; il sert l'équipe, le PO et l'organisation (p. 6-7).
4. **Les Developers décident du comment.** Ils sélectionnent les items avec le PO, planifient le travail et le décomposent ; personne d'autre ne leur dit comment transformer les items en Increments (p. 8-9).
5. **L'équipe est self-managing.** Elle décide en interne qui fait quoi, quand et comment (p. 5).
6. **Le Sprint dure un mois ou moins.** Un nouveau Sprint commence immédiatement après le précédent (p. 7).
7. **Pendant le Sprint, aucun changement ne met le Sprint Goal en danger ; la qualité ne baisse pas.** Le périmètre peut être clarifié et renégocié avec le PO (p. 7-8).
8. **Seul le PO peut annuler un Sprint** dont le Sprint Goal est obsolète (p. 8).
9. **Le Sprint Goal est finalisé avant la fin du Planning** (p. 8).
10. **Chaque artefact porte son engagement** : Product Goal pour le Product Backlog, Sprint Goal pour le Sprint Backlog, Definition of Done pour l'Increment (p. 10).
11. **Un item qui ne respecte pas le DoD ne peut être ni livré ni présenté** à la Sprint Review ; il retourne au Product Backlog (p. 12).
12. **La Sprint Review n'est pas une porte de release.** Un Increment peut être livré avant la fin du Sprint (p. 12).
13. **Le cadre est immuable.** Retirer un événement, une redevabilité ou un artefact, c'est ne plus faire du Scrum (p. 13).

## 3. Arbre de décision — à qui revient cette décision ?

```
Quelle décision est en jeu ?
├─ Valeur du produit, ordre du backlog, clarté des items
│  └─ PRODUCT OWNER (p. 5-6)
│     ├─ un comité veut décider ...................... refuser : une personne, pas un comité (p. 6)
│     └─ le PO a délégué la rédaction ............... il reste redevable (p. 6)
├─ Contenu du Sprint, plan de réalisation, estimation
│  └─ DEVELOPERS (p. 8-11)
│     ├─ le PO impose la sélection ................... négocier, pas imposer (p. 8)
│     └─ le SM décompose les tâches .................. refuser : seuls les Developers décident du comment (p. 9)
├─ Adoption de Scrum, obstacles, tenue des événements
│  └─ SCRUM MASTER (p. 6-7)
│     ├─ le SM assigne les tâches ..................... refuser : l'équipe est self-managing (p. 5)
│     └─ le SM arbitre les priorités .................. refuser : c'est le PO (p. 5-6)
├─ Annulation du Sprint
│  └─ PRODUCT OWNER, seul (p. 8)
├─ Qualité : cet item est-il fini ?
│  └─ DEFINITION OF DONE (p. 12)
│     ├─ le DoD n'existe pas .......................... l'équipe en crée un (p. 12)
│     ├─ le DoD d'organisation existe ................ c'est un minimum (p. 12)
│     └─ plusieurs équipes sur un produit ............. même DoD pour toutes (p. 12)
└─ Question hors cadre (estimation, découpe, discovery, architecture)
   └─ dire « le guide ne le dit pas » et renvoyer au skill compétent (§ 1)
```

## 4. Les trois redevabilités

| Redevabilité | Elle possède | Elle ne possède pas | Page |
|---|---|---|---|
| **Developers** | Le plan du Sprint (Sprint Backlog), la qualité par le DoD, l'adaptation quotidienne vers le Sprint Goal, la responsabilité mutuelle professionnelle. | L'ordre du backlog, la définition de la valeur, l'annulation du Sprint. | 5 |
| **Product Owner** | La maximisation de la valeur, le Product Goal, la création et la clarté des items, leur ordre, la transparence du backlog. | Le comment du travail, l'estimation, le DoD, l'animation des événements. | 5-6 |
| **Scrum Master** | L'établissement de Scrum, l'efficacité de l'équipe, la levée des obstacles, la tenue des événements dans leur timebox, le coaching du PO et de l'organisation. | L'ordre du backlog, l'assignation des tâches, la décision de valeur. | 6-7 |

**La règle de délégation** : le PO peut déléguer le travail, pas la redevabilité (p. 6). Un agent qui reçoit une délégation doit donc rendre la décision au PO, pas se déclarer propriétaire.

## 5. Les cinq événements

| Événement | But | Qui | Timebox (Sprint d'un mois) | Sortie | Page |
|---|---|---|---|---|---|
| **Sprint** | Conteneur ; transformer les idées en valeur. | Toute l'équipe | 1 mois ou moins | Un Increment | 7-8 |
| **Sprint Planning** | Pourquoi, quoi, comment. | Toute l'équipe ; le PO prépare les items importants. | 8 h max | Sprint Backlog | 8-9 |
| **Daily Scrum** | Inspecter le progrès vers le Sprint Goal, adapter le plan. | Developers ; PO et SM comme Developers s'ils travaillent sur des items. | 15 min | Plan actionnable pour le jour suivant | 9 |
| **Sprint Review** | Inspecter le résultat, déterminer les adaptations. | Équipe + parties prenantes clés. | 4 h max | Backlog ajusté, suite comprise | 9 |
| **Sprint Retrospective** | Augmenter la qualité et l'efficacité. | Équipe Scrum. | 3 h max | Changements utiles, éventuellement au prochain Sprint Backlog | 10 |

**Ce que le guide ne donne pas** : aucune formule pour réduire les timeboxes d'un Sprint plus court — seulement « usually shorter » (p. 9, 10). Ne pas inventer de proportion.

## 6. Les trois artefacts et leurs engagements

| Artefact | Engagement | Question | Redevable | Page |
|---|---|---|---|---|
| **Product Backlog** | **Product Goal** | Vers quel état futur du produit ? | Product Owner | 10-11 |
| **Sprint Backlog** | **Sprint Goal** | Pourquoi ce Sprint est-il utile ? | Developers | 11 |
| **Increment** | **Definition of Done** | Cet item est-il vraiment fini ? | Developers | 11-12 |

**Trois distinctions à tenir** :

- **Product Goal** = objectif de long terme du produit (p. 11) ; **Sprint Goal** = objectif unique d'un Sprint (p. 11) ; **DoD** = seuil de qualité d'un Increment (p. 12).
- **Increment ≠ release** : un Increment peut être livré avant la fin du Sprint ; la Review n'est pas une porte de release (p. 12).
- **« Prêt » (backlog) ≠ « prête » (story)** : le guide dit seulement qu'un item est prêt s'il tient dans un Sprint (p. 10-11). INVEST est un ajout de `user-stories`, pas une règle Scrum.

## 7. Signaux d'alerte

| Signal | Ce que le guide oppose | Page |
|---|---|---|
| Un comité valide l'ordre du backlog. | Le PO est une personne, pas un comité. | 6 |
| Le SM assigne les tâches ou arbitre les priorités. | L'équipe est self-managing ; l'ordre appartient au PO. | 5-6 |
| Le Daily est un rapport au manager. | 15 minutes pour les Developers, structure choisie par eux, plan pour le jour suivant. | 9 |
| La Review est une présentation ou une porte de release. | Working session ; la Review n'est pas une porte. | 9, 12 |
| La Retrospective est supprimée ou ne produit aucun changement. | Elle conclut le Sprint ; les améliorations les plus utiles sont traitées dès que possible. | 10 |
| Le DoD est abaissé pour finir le Sprint. | Les Developers doivent se conformer au DoD ; un item non conforme ne peut être présenté. | 12 |
| Le Sprint Goal est absent ou réécrit chaque jour. | Il est finalisé avant la fin du Planning ; le périmètre se négocie sans l'affecter. | 8, 11 |
| Un manager annule le Sprint. | Seul le PO a cette autorité. | 8 |
| Deux équipes d'un même produit ont des DoD différents. | Elles doivent définir et respecter le même DoD. | 12 |
| On saute des événements « pour gagner du temps ». | Chaque événement est une occasion formelle ; les manquer fait perdre inspection et adaptation. | 7 |

## 8. Checklist de revue d'un dispositif Scrum

1. Les trois redevabilités sont-elles attribuées à des **personnes**, pas à des comités ou des groupes ?
2. Le PO est-il **une seule personne**, et ses décisions sont-elles visibles dans l'ordre du backlog ?
3. Les Developers décident-ils réellement du **comment**, de la sélection et de l'estimation ?
4. Le SM est-il au service de l'équipe, du PO et de l'organisation — sans décider à leur place ?
5. Le Sprint dure-t-il **un mois ou moins**, et le Sprint Goal est-il finalisé au Planning ?
6. Les cinq événements ont-ils lieu, avec leurs participants et leurs timeboxes ?
7. Le Daily produit-il un **plan pour le jour suivant**, pas un rapport de statut ?
8. La Review est-elle une **session de travail**, pas une présentation ni une porte de release ?
9. La Retrospective produit-elle des changements **nommés**, pas seulement des constats ?
10. Chaque artefact porte-t-il son engagement : Product Goal, Sprint Goal, DoD ?
11. Le DoD est-il explicite, respecté, et identique pour toutes les équipes d'un même produit ?
12. Une pièce du cadre est-elle retirée ou remplacée ? Si oui, ce n'est pas du Scrum (p. 13).

## 9. Refus explicites

| Demande | Réponse |
|---|---|
| « Le comité de pilotage décide du backlog. » | Refuser : le PO est une personne, pas un comité (p. 6). |
| « Le SM décide qui fait quoi. » | Refuser : l'équipe est self-managing (p. 5) ; les Developers planifient le comment (p. 9). |
| « On garde les événements mais on supprime les redevabilités. » | Refuser : le cadre est immuable ; une partie ne fait pas Scrum (p. 13). |
| « La Review valide la mise en production. » | Refuser : la Review n'est pas une porte ; un Increment peut être livré avant la fin du Sprint (p. 12). |
| « On présentera l'item non fini. » | Refuser : un item non conforme au DoD ne peut être ni livré ni présenté ; il retourne au backlog (p. 12). |
| « Donne-moi un template de backlog, des story points et une vélocité. » | Refuser de l'attribuer au guide : il ne définit ni format, ni estimation, ni vélocité (p. 8, 10-11). |
| « Donne-moi la formule des timeboxes pour un Sprint de deux semaines. » | Refuser : le guide dit seulement « usually shorter » (p. 9, 10). |
| « Comment découper cette story ? » | Renvoyer à `user-stories` (readiness) et `story-slicing` (geste) ; le guide ne traite pas la découpe (p. 10-11). |
| « Comment écrire les critères d'acceptation ? » | Renvoyer à `outside-in-tdd` et `user-stories` ; le guide ne les définit pas. |
| « Comment scaler à huit équipes ? » | Le guide dit seulement de réorganiser en équipes cohésives partageant le même Product Goal, backlog et PO (p. 5) ; il ne fournit aucun framework. |
| « Ajoute une règle qui n'est pas dans le guide mais qui marche. » | La présenter comme une pratique, jamais comme une règle Scrum (p. 1, 13). |

## 10. Format de réponse

Pour toute question de redevabilité ou de conformité Scrum :

1. **La décision en jeu**, reformulée en une phrase.
2. **Le redevable** : Developers, Product Owner ou Scrum Master — avec la citation et la page.
3. **L'artefact et l'événement** qui rendent la décision inspectable, s'il y en a un.
4. **Le verdict de conformité** : `DANS LE CADRE`, `HORS CADRE` ou `LE GUIDE NE LE DIT PAS`.
5. **Ce qui manque ou ce qui est détourné**, nommé sans invention.
6. **Le renvoi** au skill compétent si la question sort du cadre.

Ne jamais présenter une pratique d'équipe comme une règle Scrum, ni un framework commercial comme une prescription du guide.

## 11. Ce que ce skill ne fait pas

- Il ne découpe pas les stories : `story-slicing` (geste) et `user-stories` (readiness).
- Il n'écrit pas de critères d'acceptation : `outside-in-tdd`.
- Il ne choisit pas le résultat produit : `framing-outcomes`.
- Il ne décide pas de l'architecture : `architecture-practice`, `clean-architecture`.
- Il ne fournit ni estimation, ni vélocité, ni plan de release : le guide ne les définit pas (p. 8, 10-11).
- Il ne remplace pas la lecture du guide : il renvoie à ses pages et refuse de combler ses trous.
