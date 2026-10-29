# La concurrence hors ligne

Ce fichier couvre les chapitres 5 et 16 (PDF 78-93 et 399-432). Le sujet : **deux utilisateurs travaillent sur les mêmes données pendant une transaction qui dure plusieurs requêtes**. La base ne peut pas les isoler seule ; il faut décider comment détecter ou empêcher le conflit.

## 1. Pourquoi la transaction système ne suffit pas (p. 78, 86-90)

- Une **transaction système** est courte : elle tient dans une requête.
- Une **transaction métier** peut couvrir plusieurs requêtes : se connecter, consulter, modifier plusieurs écrans, valider. C'est une **session** (p. 80).
- Un système transactionnel n'est pas conçu pour les transactions longues (p. 86) : garder une transaction ouverte pendant vingt minutes limite la concurrence et expose aux blocages.

**L'ordre des remèdes** (p. 90) :

1. faire tenir la transaction métier dans une transaction système — la meilleure option quand c'est possible ;
2. accepter une transaction longue si la concurrence est faible — simple, mais peu scalable ;
3. sinon, gérer la concurrence **hors ligne** : détecter (optimiste) ou prévenir (pessimiste).

Fowler prévient : ces patterns sont « a starting point, not a destination » (p. 90). La concurrence reste un problème de domaine autant que de technique.

## 2. Les deux pannes à connaître (p. 79)

| Panne | Définition | Exemple |
|---|---|---|
| **Lost update** | deux sessions lisent, deux écrivent, la seconde écrase la première | Martin et David modifient le même fichier ; le dernier écrase l'autre |
| **Inconsistent read** | deux lectures correctes prises à des moments différents, incohérentes ensemble | lire un total, puis un sous-total modifié entre-temps |

Ces pannes sont la raison d'être des verrous hors ligne.

## 3. Optimiste ou pessimiste (p. 82)

| | Optimiste | Pessimiste |
|---|---|---|
| Principe | **détecter** le conflit au commit | **empêcher** le conflit en réservant |
| Quand | le conflit est rare | le conflit est fréquent, ou son coût est élevé |
| Coût | travail perdu si conflit | concurrence réduite, gestion de verrous |
| Analogie | gestion de sources | verrou exclusif |

Un verrou optimiste n'est pas un verrou au sens strict : c'est une **validation** au moment du commit. La terminologie est commode et répandue (p. 82).

## 4. Optimistic Offline Lock (PDF 400-408)

« Prevents conflicts between concurrent business transactions by detecting a conflict and rolling back the transaction » (p. 400).

**Mécanisme** : à chaque enregistrement, un **numéro de version**. La session le garde avec l'objet chargé ; au commit, la mise à jour vérifie que la version n'a pas changé. Sinon, rollback et conflit (p. 401).

**Deux usages, pas un** :

- détecter un **lost update** sur les objets modifiés — le cas évident ;
- détecter un **inconsistent read** sur des objets lus mais non modifiés, quand la décision en dépend (p. 402). L'exemple du calcul de taxe est décisif : la session ne modifie pas l'adresse du client, mais le taux dépend de cette adresse. Sans version sur l'adresse, le conflit passe inaperçu.

**La limite** : un verrou optimiste ne dit pas **ce qui est un conflit**. Deux sessions qui ajoutent un élément à une collection ne se contredisent peut-être pas techniquement, mais peuvent violer une règle métier. « Concurrency management is as much a domain issue as it is a technical one » (p. 403).

**Quand** (p. 403) : conflit peu probable. Si les conflits sont fréquents, l'utilisateur découvre l'échec après avoir tout saisi — il finit par ne plus faire confiance au système.

## 5. Pessimistic Offline Lock (PDF 409-418)

« Prevents conflicts between concurrent business transactions by allowing only one business transaction at a time to access data » (p. 409).

**Trois étapes** (p. 410) : choisir le type de verrou, construire un **gestionnaire de verrous**, définir les procédures d'acquisition et de libération.

| Type | Ce qu'il protège | Coût |
|---|---|---|
| **Exclusive write lock** | empêche deux écritures simultanées | suffisant pour la plupart des systèmes |
| **Exclusive read lock** | garantit la fraîcheur dès le chargement | réduit fortement la concurrence |

**Règles de mise en œuvre** :

- un verrou non disponible doit **lever immédiatement**, pas attendre : une transaction métier peut durer vingt minutes (p. 412) ;
- la gestion des verrous est sérialisée : c'est un point de contention, d'où l'intérêt d'un verrou **gros grain** (p. 412) ;
- le verrou pessimiste est souvent un **complément** de l'optimiste, pas un remplacement (p. 412).

**Quand** (p. 412) : conflit fréquent, ou coût du conflit trop élevé quelle que soit sa probabilité. Verrouiller toutes les entités crée une contention considérable : le verrou pessimiste se limite aux données qui le justifient.

## 6. Coarse-Grained Lock (PDF 419-425)

« Locks a set of related objects with a single lock » (p. 419).

- Verrouiller chaque objet d'un groupe oblige à les charger tous et multiplie les entrées de verrou.
- Un **root lock** verrouille la racine d'un agrégat ; par définition, tous les membres sont couverts (p. 421).
- Le pattern rejoint l'AGGREGATE d'Evans : « locking an aggregate yields an alternative » au verrou partagé (p. 420).

**Conséquence** : si le modèle a des agrégats, le verrou hors ligne a une frontière naturelle. Un verrou par entité contredit la frontière d'agrégat — et crée les problèmes que `ddd-implementing` décrit.

**Quand** (p. 421) : exigence métier de verrouiller un ensemble (un client et ses adresses, un bail et ses actifs), ou agrégat à protéger comme un tout.

## 7. Implicit Lock (PDF 429-432)

« Allows framework or layer supertype code to acquire offline locks » (p. 429).

**Le problème** : oublier **une** acquisition de verrou rend le schéma inutile ; et ces erreurs sont difficiles à détecter par les tests (p. 429). La solution : ne pas laisser le développeur responsable des tâches obligatoires — les faire acquérir par le framework, une layer supertype ou la génération de code.

**Quand** : partout où il y a un framework ou une couche commune (p. 430). C'est un pattern d'**application**, pas de conception d'objet : il garantit qu'aucun chemin ne contourne le verrou.

## 8. La table de décision

| Situation | Réponse |
|---|---|
| La transaction métier tient dans une requête | transaction système, rien de plus |
| Concurrence faible, transaction longue acceptable | transaction longue, en assumant la non-scalabilité |
| Conflit rare, transaction multi-requêtes | **Optimistic Offline Lock** (version) |
| Conflit fréquent ou coûteux | **Pessimistic Offline Lock** (verrou immédiat) |
| Plusieurs objets forment un tout | **Coarse-Grained Lock** (racine d'agrégat) |
| Le schéma de verrouillage doit être infaillible | **Implicit Lock** (framework) |

## 9. Ce que ce fichier ne donne pas

- **Pas de gestion de session** : les chapitres 6 et 17 (Client, Server, Database Session State) sont hors tranche.
- **Pas de distribution** : les chapitres 7 et 15 sont hors tranche ; la concurrence distribuée est un autre sujet.
- **Pas de recette de test** : Fowler reconnaît que la concurrence est difficile à tester (p. 78) ; le test de frontière d'agrégat est traité par `ddd-implementing`.
- **Pas de choix de bibliothèque** : le mécanisme est conceptuel ; le gestionnaire de verrous, la version et le framework sont des implémentations.
