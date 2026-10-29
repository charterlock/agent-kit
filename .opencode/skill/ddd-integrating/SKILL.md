---
name: ddd-integrating
description: Intégration entre Bounded Contexts selon Vaughn Vernon — choix du mode d'intégration (REST ou messaging), ANTICORRUPTION LAYER en pratique, Domain Events comme contrat public, processus longs et sagas, CQRS et event sourcing avec leurs conditions d'emploi. Use when wiring two bounded contexts, choosing a transport, designing a long-running process or saga, dealing with at-least-once delivery, or deciding whether CQRS or event sourcing is justified. Pour le choix de la relation entre contextes, ddd-strategic ; pour les règles d'agrégat, ddd-implementing.
---

# DDD intégré — faire parler deux contextes

Référence complète : `agent-kit/docs/iddd/02-architecture.md`, `04-services-events-modules.md`, `07-integration.md`, `09-aggregates-event-sourcing.md`.

**Périmètre** : `ddd-strategic` décide **quels** contextes existent et **quelle relation** les lie (Evans). Ce skill décide **comment** cette relation se câble, et ce que chaque câblage coûte (Vernon). Les règles d'agrégat et de persistance restent dans `ddd-implementing` ; la direction des dépendances entre composants dans `clean-architecture`.

**Constat de départ** : « il y a toujours plusieurs Bounded Contexts dans tout projet d'importance » (p. 449). L'intégration n'est pas une option tardive ; c'est une décision de conception.

## 1. Les quatre interdits d'intégration

1. **Aucun modèle partagé entre contextes.** Un objet du domaine qui traverse une frontière devient un contrat public : il ne peut plus changer librement (p. 452-453).
2. **Aucune transaction distribuée.** Elle ne tient ni en disponibilité ni en performance ; la cohérence entre contextes est éventuelle (p. 451).
3. **Aucune hypothèse de livraison unique.** Le transport peut livrer deux fois, dans le désordre, ou pas du tout (p. 501-502).
4. **Aucune intégration sans traduction explicite.** Ce qui entre est traduit dans le langage du contexte récepteur, jamais adopté tel quel (p. 463-469).

## 2. Arbre de décision — quel mode d'intégration

```
1. Quelle est la relation de context map ? (ddd-strategic)
2. Le fournisseur peut-il être modifié ?
   ├─ non, et sa sémantique est étrangère  → ANTICORRUPTION LAYER obligatoire
   └─ oui, même équipe                     → PUBLISHED LANGUAGE possible
3. Le consommateur a-t-il besoin de réagir, ou seulement de lire ?
   ├─ lire à la demande, données de référence → REST (pull)
   └─ réagir à un fait, flux d'événements     → messaging (push)
4. Le fournisseur peut-il être indisponible ?
   ├─ oui, et le consommateur doit continuer → messaging + store local
   └─ non                                     → REST acceptable
5. L'opération est-elle idempotente ? Si non → la rendre idempotente AVANT de brancher.
```

**Décision par défaut** : REST pour les **lectures** et les ressources stables ; messaging pour les **faits** et les réactions. Le livre ne donne pas de dogme : il donne le prix de chaque voie.

| Critère | REST | Messaging | Page |
|---|---|---|---|
| Autonomie du client | faible : le fournisseur doit être joignable | forte : le message peut attendre | 458, 305 |
| Fraîcheur | immédiate à la lecture | différée, non garantie dans l'ordre | 306 |
| Couplage | contrat d'API, versionné | contrat d'événement, versionné | 452-458 |
| Panne du fournisseur | le client ne peut plus intégrer | le message est conservé puis redélivré | 458-459, 501-502 |
| Effort de mise en œuvre | faible | infrastructure, supervision, déduplication | 469-508 |

## 3. ANTICORRUPTION LAYER — la seule protection réelle

**Règle** : la traduction vit dans une couche dédiée du contexte **client**, jamais dans le domaine.

| Ce que fait l'ACL | Ce qu'elle ne fait pas |
|---|---|
| traduire le modèle du fournisseur vers le langage local | exposer les types du fournisseur au domaine |
| absorber les changements de contrat | décider des règles métier |
| isoler les protocoles (REST, messaging) | servir de repository |

**Test de fuite** : si un type, un nom de champ ou une exception du fournisseur apparaît dans un agrégat ou un service de domaine, l'ACL est contournée (p. 463-469).

**Pour REST** : le client du contexte consommateur appelle la ressource, l'ACL convertit la représentation en objets locaux, puis le service applicatif exécute la commande (p. 459-469).

**Pour messaging** : le listener du contexte consommateur traduit l'événement reçu, puis délègue à un service applicatif idempotent (p. 469-476).

## 4. DOMAIN EVENTS comme contrat public

Un événement publié hors du contexte n'est plus un détail d'implémentation : c'est une API.

| Règle | Conséquence | Page |
|---|---|---|
| Nom au passé, à l'indicatif | `BacklogItemCommitted`, jamais `CommitBacklogItem` | 288-294 |
| Contenu minimal | identités, pas d'objets entiers : « bien conçus, les Events ne transportent presque jamais des objets entiers » | 305 |
| Immuable | un événement est un fait, on ne le corrige pas | 294 |
| Horodaté et identifié | permet la déduplication et le rejeu | 295 |
| Versionné | un contrat publié ne se casse pas silencieusement | 452-458 |

**Deux voies de diffusion distante** (p. 307-331) :

| Voie | Mécanisme | Garantie | Coût |
|---|---|---|---|
| Ressources REST de notification | le consommateur interroge un flux (`NotificationLog`) | ordre respecté, rejeu possible | polling, latence, ne se comporte pas comme une file (p. 312-313) |
| Messaging middleware | publication sur un bus | livraison rapide, push | au moins une fois, désordre possible, infrastructure à superviser (p. 317-331) |

**Ne pas confondre** : un flux REST de notifications n'est pas une `Queue`. Il ne tient pas l'ordre d'une file et n'offre pas d'acquittement (p. 312-313).

## 5. Processus longs — qui porte l'état ?

Un processus long (saga) est un objet du domaine qui **coordonne** des agrégats, sans jamais les modifier directement.

| Question | Réponse | Page |
|---|---|---|
| Où vit l'état du processus ? | dans un agrégat dédié au processus, pas dans les agrégats participants | 481-493 |
| Qui décide de la suite ? | le processus, à partir des événements reçus | 493-503 |
| Que faire d'une réponse qui n'arrive jamais ? | tracker de time-out, avec relance ou compensation | 493-503 |
| Qui compense un échec partiel ? | le processus, par une commande explicite | 503-507 |
| Peut-on éviter d'assumer la responsabilité ? | oui, en déléguant à un service tiers — mais on perd la trace | 481-493 |

**Règle dure** : un processus long ne détient pas de pointeur vers les agrégats qu'il coordonne ; il détient leurs identités et agit par commandes (p. 481-493).

## 6. Défaillances — les trois cas que le livre traite

| Défaillance | Conséquence | Parade nommée | Page |
|---|---|---|---|
| Livraison en double (at-least-once) | la même commande rejouée crée deux fois | **idempotence** côté récepteur, pas déduplication côté transport | 501-502 |
| Message jamais livré | l'action n'est jamais demandée | NAK, redélivrance, puis back-off exponentiel plafonné | 502 |
| Ordre non garanti | un événement arrive avant celui qui le précède | état du processus tolérant au désordre, ou clé de séquence | 477-479 |

**Règle** : l'idempotence se conçoit dans le **service applicatif** (clé d'opération, état déjà atteint), jamais en supposant que le bus livre une seule fois (p. 501-502).

## 7. CQRS — un remède, pas un style

« CQRS is the right choice when it removes a risk that has a high probability of causing failure if ignored » (p. 147).

| Condition | Sans CQRS | Avec CQRS |
|---|---|---|
| Les vues traversent plusieurs agrégats | requêtes lentes, chargement d'agrégats entiers | modèle de lecture dédié | 
| Le modèle d'écriture est contraint par l'affichage | agrégats gonflés pour servir l'UI | séparation des deux modèles |
| La cohérence éventuelle de la vue est acceptable | — | acceptable seulement si l'UI est conçue pour le pire cas |

**Prix** : deux modèles, deux stockages, une synchronisation, une UI qui doit gérer un état périmé (p. 138-147). Si le besoin tient dans une seule vue simple, CQRS introduit de la « complexité accidentelle » (p. 147).

## 8. Event Sourcing — les conditions explicites

L'annexe A ne vend pas le pattern ; elle pose des conditions (p. 539-558).

| Condition | Si vraie | Si fausse | Page |
|---|---|---|---|
| Domaine complexe, avantage concurrentiel réel | l'effort de définition des événements se justifie | l'historique coûte plus qu'il ne rapporte | 541 |
| Équipe expérimentée, outillage disponible | coûts maîtrisés | risque accru | 541 |
| Historique complet à valeur métier | l'audit est un actif | stocker des faits sans usage | 540 |
| CQRS assumé | projections obligatoires | les flux sont difficilement interrogeables | 541, 570 |
| Event store à consistance forte | append-only valide | le modèle se fragilise | 558 |
| Flux borné ou archivé | performance tenable | snapshots, cache, partitionnement nécessaires | 558-561 |

**Conséquence structurelle** : un agrégat event-sourcé se reconstitue par rejeu ; ses méthodes doivent être rejouables sans effet de bord consommé (p. 555-557).

## 9. Signaux d'alerte

| Signal observé | Ce qui est probablement cassé | Page |
|---|---|---|
| Un DTO du fournisseur apparaît dans un agrégat | ACL contournée | 463-469 |
| Deux contextes partagent une classe de domaine | couplage par le modèle, frontière fictive | 452-453 |
| Un `@Transactional` couvre deux contextes | transaction distribuée déguisée | 451 |
| Le listener suppose une livraison unique | idempotence absente | 501-502 |
| Un processus long détient un pointeur vers un agrégat | couplage d'état, compensation impossible | 481-493 |
| Un événement transporte un objet entier | contrat trop large, couplage | 305 |
| CQRS ajouté « pour la scalabilité » sans mesure | complexité accidentelle | 147 |
| Event sourcing choisi pour l'audit sans équipe outillée | projet à risque | 541 |

## 10. Checklist avant de brancher deux contextes

- [ ] La relation de context map est nommée (partenariat, client/fournisseur, conformiste, ACL, separate ways…) et assumée.
- [ ] L'ACL existe des deux côtés nécessaires : traduction entrante, contrat sortant.
- [ ] Aucun type du fournisseur ne franchit la frontière du domaine.
- [ ] Chaque opération exposée est idempotente, ou son rejeu est sans conséquence.
- [ ] Le consommateur survit à l'indisponibilité du fournisseur (message conservé ou dégradation prévue).
- [ ] Les événements sont nommés au passé, minimaux, versionnés.
- [ ] Un processus long a un état persistant, des time-outs et une compensation.
- [ ] CQRS ou event sourcing, s'ils sont choisis, répondent à une condition nommée — pas à une mode.

## 11. Format de réponse attendu

1. **Relation** — quel type de relation entre les deux contextes, et pourquoi.
2. **Mode** — REST ou messaging, avec la conséquence sur la fraîcheur et la disponibilité.
3. **Traduction** — où vit l'ACL, quels termes sont traduits, quels termes sont refusés.
4. **Contrat** — les événements publiés : nom, contenu, version.
5. **Défaillances** — double livraison, désordre, indisponibilité : la parade retenue pour chacune.
6. **Coût** — infrastructure, supervision, tests d'intégration, exploitation.

## 12. Refus explicites

| Demande | Réponse |
|---|---|
| « Partage la base entre les deux services » | Couplage par les données : les schémas deviennent un contrat non versionné (p. 452-453) |
| « Fais une transaction distribuée sur les deux contextes » | Refuser : cohérence éventuelle + compensation (p. 451) |
| « Mets l'ACL dans le domaine, c'est plus court » | La traduction est une préoccupation d'infrastructure (p. 463-469) |
| « Le bus garantit une seule livraison » | Faux par défaut : concevoir l'idempotence (p. 501-502) |
| « Ajoute CQRS, on en aura besoin » | Seulement si cela supprime un risque à forte probabilité (p. 147) |
| « Passe en event sourcing pour tracer » | Conditions : domaine complexe, équipe outillée, historique à valeur métier (p. 541) |
| « Un saga suffit, pas besoin d'état » | Sans état persistant, ni reprise ni compensation possibles (p. 481-493) |
