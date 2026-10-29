# Points d'intégration et défaillances en cascade

Ce fichier couvre les antipatterns 4.1 à 4.4 (p. 44-80) : `Integration Points`, `Chain Reactions`, `Cascading Failures`, `Users`.

## 4.1 `Integration Points`

> Integration points are the number-one killer of systems. (p. 46)

Chaque flux entrant ou sortant est un risque : socket, processus, tube, appel distant, **et même un appel à la base**. Tout peut se bloquer (p. 46).

### Deux vitesses de panne

| Panne | Effet |
|---|---|
| **rapide** — connexion refusée | exception en quelques millisecondes ; le code la gère souvent |
| **lente** — ACK perdu, file d'attente saturée | le thread reste bloqué **des minutes**, voire indéfiniment (p. 49-50) |

« A slow response is a lot worse than no response » (p. 50) : un thread bloqué ne traite plus rien, et si tous les threads bloquent, le serveur est down pour l'usage.

### Le piège de l'abstraction

Une « connexion » est une abstraction : seuls des paquets circulent. Quand la panne ne respecte pas le protocole, le diagnostic doit redescendre d'un niveau — capture de paquets, traces, file d'attente d'écoute (p. 48-51).

### Le cas du pare-feu

Les pare-feu suppriment les connexions inactives ; TCP, lui, ne prévient pas les extrémités. Résultat : un pool de connexions garde des sockets mortes et bloque au premier usage après une période d'inactivité (p. 53-58).

### Ce qu'il faut retenir

- tout point d'intégration finira par échouer, d'une manière ou d'une autre (p. 59) ;
- les échecs arrivent souvent comme une violation de protocole, une lenteur ou un blocage, pas comme une erreur propre (p. 59) ;
- le diagnostic exige parfois de casser l'abstraction (p. 59).

## 4.2 `Chain Reactions`

Une réaction en chaîne naît quand la mort d'un serveur reporte sa charge sur les autres, qui deviennent plus susceptibles de tomber à leur tour (p. 61-62).

La cause la plus fréquente : **une fuite de mémoire**. Le serveur qui fuit ralentit, tombe, et accélère la fuite des survivants (p. 62).

Le remède est structurel : ne pas laisser un nœud absorber la charge d'un autre sans limite, et surveiller les fuites.

## 4.3 `Cascading Failures`

> A cascading failure occurs when cracks jump from one system or layer to another, usually because of insufficiently paranoid integration points. (p. 66)

Deux mécanismes :

- **le pool de ressources épuisé** : les appels sortants ne reviennent pas, les threads qui tiennent les connexions bloquent, tous les autres attendent une connexion (p. 66) ;
- **l'appelant trop agressif** : il réessaie sur une erreur qu'il croit transitoire et martèle un système déjà en difficulté, jusqu'à consommer tout son CPU en appels et en logs (p. 67).

Défenses : `Timeouts` et `Circuit Breaker` (p. 67). Un pool de ressources sain **limite toujours le temps d'attente** d'un thread (p. 66).

## 4.4 `Users`

Les utilisateurs ne sont pas un risque direct ; ils sont le facteur qui déclenche les fissures ailleurs (p. 68).

### Trois pressions

| Pression | Effet |
|---|---|
| **trafic** | chaque utilisateur consomme de la mémoire, notamment par sa session (p. 68-69) |
| **utilisateurs coûteux** | un parcours d'achat touche plusieurs points d'intégration ; plus de conversion = plus de charge en aval (p. 71-72) |
| **utilisateurs indésirables** | proxys mal configurés, aspirateurs de sites, attaques par déni de service (p. 72-75) |

### Sessions

Une session survit à la dernière requête pendant tout le délai d'expiration. Tout objet qu'on y met occupe de la mémoire qui pourrait servir à un autre (p. 69).

Le livre recommande de **garder le moins possible en session** : pas de résultats de recherche paginés, par exemple. Et si un objet coûteux doit y rester, l'envelopper dans une référence faible (*soft reference*) que le ramasse-miettes peut libérer sous pression (p. 70-71).

### Attaques par auto-déni

Une requête profonde répétée **sans cookie de session** crée une session à chaque appel. Quelques centaines de milliers de requêtes suffisent à saturer la mémoire, puis les verrous de base (p. 73-74).

### Utilisateurs coûteux : quoi faire

Il n'existe pas de défense simple, et il ne faut pas les écarter : ce sont souvent ceux qui paient. La réponse est de **tester agressivement** : doubler ou tripler la proportion des transactions les plus coûteuses dans les tests de charge (p. 72).

### Ce qu'il faut retenir

- minimiser la mémoire de session (p. 79) ;
- les utilisateurs font des choses imprévisibles : la variété des tests compte plus que leur scénario nominal (p. 80).
