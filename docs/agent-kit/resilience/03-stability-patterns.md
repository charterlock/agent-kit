# Les huit patterns de stabilité

Ce fichier couvre le chapitre 5 (p. 110-144). Chaque pattern répond à un ou plusieurs antipatterns du chapitre 4.

> Don't make the mistake of assuming that a system that includes more of these patterns is superior to one with less of them. (p. 110)

## 5.1 `Use Timeouts`

> The timeout is a simple mechanism allowing you to stop waiting for an answer once you think it will not come. (p. 111)

« Hope is not a design method » (p. 111). Les réseaux sont faillibles, et une bibliothèque cliente qui cache la socket cache aussi le moyen de poser un timeout (p. 111).

### Où en poser

- tout appel sortant : HTTP, base, file, service (p. 111) ;
- **tout pool de ressources qui bloque un thread** — sans timeout, le thread peut ne jamais revenir (p. 112) ;
- toute attente concurrente : `wait`, `poll`, `offer`, `tryLock` avec délai (p. 112).

### Réessayer ?

Un réessai **immédiat** retombe presque toujours sur le même problème et allonge l'attente de l'utilisateur (p. 113).

> If you cannot complete an operation because of some timeout, it is better for you to return a result. (p. 113)

Le bon réflexe est de **mettre en file et réessayer plus tard** — le modèle store-and-forward (p. 113). Repère de latence pour un site : moins de 250 ms (p. 113).

## 5.2 `Circuit Breaker`

> When there's a difficulty with Integration Points, stop calling it! (p. 117)

Trois états (p. 115-116) :

| État | Comportement |
|---|---|
| **fermé** | les appels passent ; les échecs sont comptés |
| **ouvert** | les appels échouent immédiatement, sans tentative |
| **semi-ouvert** | un appel d'essai passe ; succès → fermé, échec → ouvert |

Détails qui comptent :

- lever une **exception distincte** quand le circuit est ouvert, pour que l'appelant la traite différemment (p. 116) ;
- suivre séparément les types d'échec — un timeout n'a pas le même seuil qu'un refus de connexion (p. 117) ;
- décider **avec les parties prenantes** de ce qu'on accepte de dégrader : prendre une commande sans vérifier le stock ? sans vérifier la carte ? (p. 117) ;
- exposer l'état, le journaliser, le suivre dans le temps ; la **fréquence des bascules** est un indicateur avancé de problème (p. 117) ;
- prévoir un moyen de forcer l'ouverture ou la réinitialisation pour l'exploitation (p. 117).

## 5.3 `Bulkheads`

> The Bulkheads pattern partitions capacity to preserve partial functionality when bad things happen. (p. 122)

Compartimenter empêche une avarie de couler tout le navire (p. 119).

| Granularité | Exemple |
|---|---|
| fermes de serveurs | serveurs dédiés à l'enregistrement des passagers (p. 119) |
| pools par client | un service partagé partitionné en deux pools (p. 120) |
| CPU | lier un processus à un cœur (p. 122) |
| threads | réserver un pool aux requêtes d'administration (p. 122) |

### Le prix

Partitionner coûte de la capacité : chaque compartiment a besoin de sa réserve, alors qu'un pool unique peut se reposer sur la mutualisation (p. 121). La virtualisation permet de retrouver une partie de cette efficacité en réallouant les machines virtuelles (p. 121).

En architecture de services, un service partagé est un point de défaillance unique pour toute l'entreprise : c'est là que les compartiments comptent le plus (p. 123).

## 5.4 `Steady State`

> For every mechanism that accumulates a resource, some other mechanism must recycle that resource. (p. 124)

Un système doit pouvoir tourner indéfiniment sans intervention (p. 124). Or tout ce qui s'accumule finit par déborder : fichiers de log, lignes en base, entrées de cache (p. 124).

### Les deux accumulations classiques

| Ressource | Symptôme | Traitement |
|---|---|---|
| données | I/O et latence qui montent à charge constante (p. 125) | purge, planifiée dès la première version (p. 125) |
| fichiers de log | système de fichiers plein, erreurs d'écriture en cascade (p. 126-127) | rotation par taille, archivage hors production (p. 127) |

La purge est un travail ingrat : contraintes d'intégrité, collections trouées, applications qui supposent des données continues. C'est précisément pour cela qu'elle est repoussée — et qu'elle finit par exploser (p. 125).

## 5.5 `Fail Fast`

> If the system can determine in advance that it will fail at an operation, it's always better to fail fast. (p. 131)

Échouer vite libère l'appelant, qui peut aller faire autre chose (p. 131).

### Comment

- vérifier la disponibilité des ressources **au début** de la transaction : connexions, état des disjoncteurs, transaction (p. 131) ;
- valider les paramètres avant de réserver quoi que ce soit (p. 133) ;
- préallouer ce qui peut manquer plus tard (p. 132).

L'exemple du livre : un moteur de rendu qui produisait une image noire quand une police manquait, envoyée à l'impression. Après correction, il vérifie tout à l'arrivée du travail et rejette la commande avant de consumer du calcul (p. 131-132).

### Distinguer les échecs

Un échec **système** (ressource indisponible) ne se signale pas comme un échec **applicatif** (paramètre invalide). Sinon, un utilisateur qui saisit trois fois une mauvaise donnée peut déclencher un disjoncteur en amont (p. 132).

## 5.6 `Handshaking`

> Handshaking between client and server permits demand throttling to serviceable levels. (p. 135)

Le serveur doit pouvoir **refuser du travail** au lieu de subir toute la demande (p. 134).

- HTTP se prête mal à la poignée de main ; le code 503 est la seule approximation (p. 134) ;
- solution courante : une **sonde de santé** que le client interroge, au prix d'un appel supplémentaire (p. 134-135) ;
- avec un répartiteur de charge, un serveur saturé peut se retirer du pool en répondant en erreur (p. 135).

La poignée de main est surtout utile quand des **capacités déséquilibrées** produisent des réponses lentes (p. 135). Quand le service ne sait pas la faire, le disjoncteur est le pis-aller (p. 135).

## 5.7 `Test Harness`

Un banc d'essai remplace le système distant, **côté pair**, pour provoquer les pannes que l'environnement d'intégration ne sait pas produire (p. 136-137).

> A good test harness should be devious. It should be as nasty and vicious as real-world systems will be. (p. 137)

Pannes à simuler (p. 137) : connexion refusée, file d'attente qui expire, SYN/ACK sans données, RESET, fenêtre pleine jamais vidée, connexion ouverte sans octet, paquets perdus, accusés jamais reçus, en-têtes sans corps, un octet toutes les trente secondes, HTML au lieu de XML, mégaoctets au lieu de kilooctets, authentification refusée.

### Pourquoi pas un mock ?

Un mock ne produit que ce que son interface autorise. Le banc d'essai tourne comme un **vrai pair**, avec un vrai réseau, et peut donc produire les violations de protocole que le mock ne peut pas exprimer (p. 138).

## 5.8 `Decoupling Middleware`

Un appel synchrone force l'appelant à attendre : « Tightly coupled middleware amplifies shocks to the system » (p. 141). Le middleware à messages découple dans l'espace **et** dans le temps, et ne peut donc pas produire de défaillance en cascade (p. 142).

| Modèle | Couplage | Coût |
|---|---|---|
| appel de méthode, RPC, HTTP | même temps, même endroit | simplicité logique ; amplifie les pannes (p. 141-142) |
| file de messages, publish/subscribe | temps et espace découplés | concevoir les réponses tardives, les files d'échec, les rappels (p. 142) |

Le prix est double : les produits coûtent cher, et changer de modèle de middleware impose de repenser toute la conception (p. 143). C'est une décision d'architecture, souvent prise au niveau de l'entreprise avant même le projet — « decide at the last responsible moment », mais elle est presque irréversible (p. 143).

## Le résumé du livre

> Failures are inevitable. Our systems, and those we depend on, will fail in ways large and small. Stability antipatterns amplify transient events. (p. 144)

Un système qui applique ces patterns ne passe pas mieux ses tests fonctionnels : il tombe moins, et surtout il tombe **partiellement** au lieu de totalement.
