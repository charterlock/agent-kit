---
name: resilience
description: Concevoir et relire le comportement d'un système quand une dépendance tombe — points d'intégration, threads bloqués, cascades, timeouts, circuit breaker, bulkheads, régime permanent, échec rapide, poignée de main, middleware découplant. Use when an external call can hang, when a failure spreads between services, when deciding timeouts and retries, when sizing pools, or when reviewing production readiness. Pour la direction des dépendances, clean-architecture ; pour le câblage entre contextes, ddd-integrating ; pour la qualité du code, clean-code.
---

# Stabilité en production — Michael T. Nygard

Référence complète : `docs/agent-kit/resilience/` (`01-integration-and-cascades.md` pour les modes de défaillance, `03-stability-patterns.md` pour les huit patterns). Les pages citées sont celles de l'édition 2007.

**Périmètre** : ce skill possède **le comportement à l'exécution sous contrainte** — ce qui se passe quand un appel sortant ne répond pas, quand un pool s'épuise, quand la charge déborde. Il ne possède ni la structure du code (`clean-architecture`), ni le contrat entre contextes (`ddd-integrating`), ni le dimensionnement d'une plateforme (hors du kit).

**Postulat de lecture** : « failures are inevitable » (p. 144). La question n'est pas « comment éviter la panne » mais « comment l'empêcher de devenir totale ». Un système qui applique ces patterns tombe partiellement ; un système qui les ignore tombe entièrement, souvent pour une cause mineure.

## 1. Règles dures

1. **Les points d'intégration sont la première cause d'instabilité** (p. 46). Tout appel sortant est un risque, y compris la base.
2. **Une réponse lente est pire qu'une absence de réponse** (p. 50) : elle consomme la capacité de l'appelant.
3. **Tout appel sortant a un timeout**, et tout pool qui bloque un thread en a un aussi (p. 111-112).
4. **Pas de réessai immédiat.** Mettre en file et réessayer plus tard (p. 113).
5. **Un disjoncteur s'ouvre après un seuil d'échecs, essaie à demi-ouvert, se referme au succès** (p. 115-116).
6. **Ce qui s'accumule doit se recycler** : logs, données, caches (p. 124).
7. **Échouer vite plutôt que lentement**, en vérifiant les ressources au début de la transaction (p. 131).
8. **Distinguer échec système et échec applicatif** (p. 132) : sinon une saisie invalide déclenche un disjoncteur.
9. **Un compartiment a un prix** : il faut accepter de la capacité en réserve (p. 121).
10. **La disponibilité ne dépasse jamais celle de ses dépendances** (p. 105). Une promesse qui l'ignore est une inversion de SLA.
11. **Une requête non bornée est un défaut** : zéro, un, ou « beaucoup » (p. 109).
12. **Le nombre de patterns appliqués n'est pas une mesure de qualité** (p. 110). Choisir, pas empiler.

## 2. Arbre de décision

```
Le système appelle-t-il quelque chose qui peut ne pas répondre ?
├─ oui
│   ├─ l'appel peut bloquer un thread ......... Timeout, puis Circuit Breaker
│   ├─ l'appel est indispensable au résultat ... Fail Fast si la ressource manque
│   ├─ l'appel peut être différé ............... file de messages, réessai différé
│   └─ le service appelé peut être saturé ...... Handshaking, ou sonde de santé
├─ plusieurs clients partagent-il une ressource ?
│   └─ oui ................................... Bulkheads (par client, par fonction, par pool)
└─ quelque chose s'accumule-t-il (logs, données, cache) ?
    └─ oui ................................... Steady State : purge, rotation, éviction
```

Quand le système **reçoit** la charge : vérifier d'abord s'il peut la refuser (poignée de main), puis s'il peut la borner (résultats, sessions), puis s'il peut la répartir (compartiments).

## 3. Antipatterns à reconnaître

| Antipattern | Symptôme observable | Page |
|---|---|---|
| `Integration Points` | un appel distant bloque des minutes, ou rend une erreur de protocole | 46-59 |
| `Chain Reactions` | un serveur tombe, les autres tombent plus vite | 61-62 |
| `Cascading Failures` | le pool s'épuise, tous les threads attendent | 66 |
| `Users` | sessions qui s'accumulent, aspirateurs, pics imprévus | 68-80 |
| `Blocked Threads` | processus vivant, aucune transaction traitée | 81-87 |
| `Attacks of Self-Denial` | une promotion, un verrou partagé, un lien profond font tomber le site | 88-90 |
| `Scaling Effects` | ce qui marche en 1:1 casse en production | 91-95 |
| `Unbalanced Capacities` | le front écrase le back à chaque pic | 96-99 |
| `Slow Responses` | la lenteur gagne l'amont, les utilisateurs rechargent | 100-101 |
| `SLA Inversion` | on promet plus que la dépendance ne tient | 102-105 |
| `Unbounded Result Sets` | la requête ramène « beaucoup » et sature la mémoire | 106-109 |

## 4. Patterns et prix

| Pattern | Réponse | Prix |
|---|---|---|
| `Timeouts` | cesser d'attendre | erreurs à traiter, réglage par appel (p. 111-114) |
| `Circuit Breaker` | cesser d'appeler | état à exposer, dégradation à décider avec le métier (p. 115-118) |
| `Bulkheads` | compartimenter | capacité en réserve, granularité à choisir (p. 119-123) |
| `Steady State` | recycler | purge à écrire, rotation à configurer (p. 124-130) |
| `Fail Fast` | refuser tôt | vérifications en début de transaction (p. 131-133) |
| `Handshaking` | throttler | protocole ou sonde, appel supplémentaire (p. 134-135) |
| `Test Harness` | provoquer la panne | un faux pair à construire et à maintenir (p. 136-140) |
| `Decoupling Middleware` | découpler dans le temps | décision d'architecture lourde, presque irréversible (p. 141-143) |

## 5. Signaux d'alerte

| Signal observé | Diagnostic | Action |
|---|---|---|
| Un appel HTTP sans timeout explicite | défaut par défaut de la bibliothèque | poser un timeout, sinon changer de client (p. 111) |
| Un pool de connexions sans délai d'attente | thread bloquable indéfiniment | timeout d'emprunt (p. 112) |
| Un `retry` immédiat dans une boucle | amplification de la panne | backoff, file, ou disjoncteur (p. 113) |
| Des sessions qui stockent des résultats | mémoire non bornée | ne garder que l'essentiel (p. 69) |
| Des logs sans rotation | saturation du disque | rotation par taille, archivage (p. 127) |
| Une requête sans `LIMIT` | résultat non borné | borner, ou paginer (p. 109) |
| Un service partagé par tous les clients | point de défaillance unique | compartiments par client (p. 123) |
| Un SLA plus exigeant que celui des dépendances | inversion de SLA | découpler, ou renégocier (p. 105) |
| Une seule instance pour un composant critique | pas de compartiment, pas de réserve | redonder, ou assumer la perte (p. 119) |

## 6. Checklist de revue

- [ ] Chaque appel sortant a un timeout borné, et ce timeout est inférieur à celui de l'appelant.
- [ ] Aucun pool ne bloque un thread sans limite.
- [ ] Les échecs d'un point d'intégration sont isolés : ils ne remontent pas en cascade.
- [ ] Un disjoncteur existe pour les dépendances non critiques, et son état est observable.
- [ ] Les erreurs système et applicatives sont distinguées.
- [ ] Les ressources partagées entre clients sont compartimentées, ou le risque est nommé.
- [ ] Tout ce qui s'accumule a un mécanisme de recyclage (logs, données, cache).
- [ ] Les requêtes et les collections ont une borne.
- [ ] La disponibilité promise est compatible avec celle des dépendances.
- [ ] Un banc d'essai provoque au moins une panne réelle (timeout, refus, réponse partielle).
- [ ] La dégradation acceptée a été décidée avec le métier, pas par défaut technique.

## 7. Refus explicites

| Demande | Réponse |
|---|---|
| « Ajoute un retry, ça va passer » | Refuser le retry immédiat : il amplifie la panne (p. 113). File et réessai différé. |
| « Le timeout par défaut suffit » | Vérifier : beaucoup valent plusieurs minutes, ou l'infini (p. 49, 111). |
| « Mets un disjoncteur partout » | Refuser l'empilement : le nombre de patterns n'est pas une qualité (p. 110). |
| « Le circuit breaker cache l'erreur à l'utilisateur » | Refuser : la dégradation se décide avec les parties prenantes (p. 117). |
| « Un mock suffit pour tester la panne » | Nuancer : un mock ne produit que ce que l'interface autorise ; un banc d'essai produit les violations de protocole (p. 138). |
| « On verra la purge après la mise en production » | Refuser : c'est la dette qui explose en premier (p. 125). |
| « Le site tiendra, on a un SLA du fournisseur » | Vérifier l'inversion de SLA : sa disponibilité est un plafond (p. 105). |
| « Share-nothing, c'est trop cher » | Alors nommer le point de défaillance unique et le mode de repli (p. 89). |

## 8. Format de réponse

1. **Le mode de défaillance** — quel antipattern, avec le symptôme observé et le fichier ou la configuration.
2. **Ce qui se passe aujourd'hui** — l'appel bloquant, le pool, la requête non bornée.
3. **Le mécanisme proposé** — timeout, disjoncteur, compartiment, purge, échec rapide ; un seul à la fois.
4. **Le prix** — capacité en réserve, erreurs à traiter, dégradation à décider, complexité.
5. **La dégradation acceptée** — ce que le système fait quand la dépendance manque, décidé avec le métier.
6. **Le test qui le prouve** — une panne provoquée (timeout, refus, réponse partielle), pas une intention.

Un mécanisme sans test de panne est une intention. Un mécanisme sans dégradation décidée est une panne différée.
