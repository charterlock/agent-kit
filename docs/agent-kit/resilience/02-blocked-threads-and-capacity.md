# Threads bloqués, capacité et promesses

Ce fichier couvre les antipatterns 4.5 à 4.11 (p. 81-109) : `Blocked Threads`, `Attacks of Self-Denial`, `Scaling Effects`, `Unbalanced Capacities`, `Slow Responses`, `SLA Inversion`, `Unbounded Result Sets`.

## 4.5 `Blocked Threads`

> The majority of system failures I've dealt with do not involve outright crashes. The process runs and runs but does nothing because every thread available for processing transactions is blocked. (p. 81)

Un processus vivant dont tous les threads attendent est, pour l'utilisateur, un système down (p. 82).

Quatre raisons pour lesquelles cela échappe aux tests (p. 81-82) :

1. trop de permutations d'erreurs pour tout tester ;
2. des interactions inattendues cassent du code déjà sûr ;
3. la probabilité augmente avec la concurrence ;
4. les développeurs ne testent jamais à 10 000 requêtes simultanées.

### Où cela bloque

Pools de connexions, caches, registres d'objets, appels externes (p. 81). Le livre cite le cas d'un cache de disponibilité : un seul thread bloqué dans le chargement suffit à bloquer tous les autres appelants (p. 85).

### Règles

- utiliser des primitives éprouvées plutôt que réécrire une file ou un pool (p. 83, 87) ;
- se méfier de `synchronized` sur les objets du domaine : inutile dès qu'il y a plusieurs serveurs, et nuisible à l'échelle (p. 83) ;
- traiter les bibliothèques tierces comme suspectes : elles font souvent leur propre pool sans timeout configurable (p. 86) ;
- toute attente finie : « you cannot prove that your code has no deadlocks, but you can make sure that no deadlock lasts forever » (p. 87).

## 4.6 `Attacks of Self-Denial`

Le système se nuit à lui-même, souvent avec l'aide du marketing (p. 88) : une offre « réservée à 10 000 personnes » finit sur les sites de bons plans, avec un lien profond qui contourne le CDN. Le site tombe en soixante secondes (p. 88).

Autre forme : une **ressource partagée unique** — un gestionnaire de verrous distribué, par exemple. Toutes les instances se sérialisent dessus ; une modification malencontreuse d'un article populaire bloque des milliers de threads (p. 89).

| Défense | Coût |
|---|---|
| architecture « shared-nothing » | le plus robuste, le plus structurant (p. 89) |
| middleware découplant | réduit l'impact de la demande (p. 89) |
| rendre la ressource partagée redondante | synchronisation à concevoir (p. 89) |
| mode de repli (verrou optimiste si le pessimiste tombe) | dégradation assumée (p. 89) |
| réserver une partie de l'infrastructure à la promotion | ne protège que la partie visée (p. 89) |

## 4.7 `Scaling Effects`

Les effets d'échelle apparaissent au passage du petit environnement de recette au production : des schémas qui fonctionnent en 1-pour-1 ralentissent ou cassent à taille réelle (p. 95).

Deux pièges nommés :

- **communication point-à-point** : le nombre de connexions croît comme le carré du nombre de participants ; au-delà de quelques dizaines de serveurs, il faut un mode un-à-plusieurs (p. 95) ;
- **ressources partagées** : elles deviennent goulot, contrainte de capacité, et point de défaillance unique (p. 95).

## 4.8 `Unbalanced Capacities`

Cas d'espèce des effets d'échelle : un côté du système monte en charge beaucoup plus que l'autre (p. 96-99).

L'exemple du livre : 3 000 threads côté site, 450 côté ordonnancement (p. 97). Une promotion sur l'installation gratuite multiplie par dix les appels au back-end, qui ne peut pas être dimensionné pour un pic d'un jour tous les cinq ans (p. 98).

> The front end always has the ability to overwhelm the back end, because their capacities are not balanced. (p. 98)

Réponse : rendre **les deux côtés** résilients — `Circuit Breaker` côté appelant, `Handshaking` côté serveur, `Bulkheads` pour réserver de la capacité aux autres types de transaction (p. 98).

Le piège de recette : en QA, le ratio est souvent 1:1 ; en production, il peut être 10:1 (p. 98).

## 4.9 `Slow Responses`

Une réponse lente est pire qu'une absence de réponse : elle consomme la capacité de l'appelant, qui finit par tomber à son tour (p. 100-101).

Trois conséquences :

- **cascade** : l'amont ralentit et dépasse ses propres timeouts (p. 101) ;
- **trafic supplémentaire** : les utilisateurs cliquent sur « recharger » (p. 101) ;
- **contention** : le manque de connexions de base produit de la lenteur, qui aggrave la contention (p. 101).

Remèdes : mesurer sa propre réactivité et **échouer vite** quand on dépasse le délai promis, au moins celui de l'appelant (p. 101).

## 4.10 `SLA Inversion`

> An SLA inversion means you are operating on wishful thinking: you've committed to a service level that you can achieve only through luck. (p. 105)

Si le système échoue dès qu'une dépendance échoue, sa disponibilité est mathématiquement **inférieure** à celle de la dépendance (p. 105).

Il faut donc examiner **chaque** dépendance : DNS, SMTP, courtier de messages, SAN, réseau. Puis découpler : tenir le service même quand la dépendance tombe (p. 105).

## 4.11 `Unbounded Result Sets`

Une requête sans limite finit par ramener trop de lignes, et la mémoire du processus avec (p. 106-109).

Les seuls nombres sûrs sont **zéro, un, et « beaucoup »** (p. 109). Dès qu'une requête peut ramener plus d'une ligne, elle peut en ramener trop.

Deux erreurs :

- tester avec des jeux de données minuscules : il faut des volumes de production (p. 109) ;
- faire confiance aux producteurs de données : ils finiront par remplir la table (p. 109).

## Ce que ces sept antipatterns ont en commun

1. **Ils ne se voient pas en recette** : ils demandent la concurrence, le volume et les pannes réelles.
2. **Ils s'enchaînent** : un thread bloqué produit une réaction en chaîne, qui produit une cascade, qui produit une inversion de SLA.
3. **Ils se corrigent par des mécanismes bornés** : un timeout, une limite de taille, une capacité réservée — jamais par « plus d'attention ».
