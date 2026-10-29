# Le problème du mapping objet-relationnel

Ce fichier couvre le chapitre 3 (PDF 47-69). Il ne catalogue pas les patterns structurels — ils sont dans `06-identity-and-links.md`, `07-owned-objects-and-lob.md` et `08-inheritance-mapping.md` — il établit **pourquoi** objet et table ne se ressemblent pas, et ce que cette différence impose à l'architecture.

## 1. Séparer le SQL de la logique (p. 48)

Le choix du pattern d'accès à la base est « far-reaching for your design and thus difficult to refactor » (p. 48). Trois raisons de sortir le SQL du domaine :

- beaucoup de développeurs écrivent du SQL médiocre ou mal à l'aise avec lui (p. 48) ;
- l'embarquer dans le langage applicatif est maladroit (p. 48) ;
- les DBA doivent retrouver le SQL qui touche une table pour l'indexer et le régler (p. 48).

La réponse minimale : **une classe par table**, qui contient tout le SQL de cette table. C'est un `Gateway`.

## 2. Les quatre architectures d'accès (p. 48-50)

| Pattern | Une instance représente | SQL | Logique métier | Isolation du domaine |
|---|---|---|---|---|
| **Table Data Gateway** | la table | toute la table | aucune | le domaine ne voit pas SQL, mais voit la structure tabulaire |
| **Row Data Gateway** | une ligne | la ligne | aucune | le domaine voit des objets-lignes |
| **Active Record** | une ligne | la ligne | oui, dans l'objet | aucune : l'objet connaît la base |
| **Data Mapper** | — | la couche | aucune | complète : ni SQL, ni schéma |

**La progression est une échelle d'indirection.** Fowler ne recommande pas un pattern dans l'absolu : il recommande le degré d'indirection qui correspond au style de domaine.

- **Table Module** → `Table Data Gateway` (p. 49) : les deux travaillent sur un `Record Set`.
- **Domain Model simple** → `Active Record` (p. 49) : un objet par table, la classe sait se charger et se sauver.
- **Domain Model riche** → `Data Mapper` (p. 50) : le domaine et le schéma varient indépendamment.

**L'avertissement** : « I don't recommend using a Gateway as the primary persistence mechanism for a Domain Model » (p. 50). Un gateway avec un domaine riche laisse le domaine couplé au schéma et ajoute une transformation dans les objets. C'est de l'indirection qui ne résout pas le problème qu'elle prétend résoudre.

## 3. Le problème comportemental (p. 53-54)

Le mapping structurel — quelle colonne va dans quel champ — est la partie visible. La partie difficile est **comportementale** : comment les objets se chargent, se suivent et s'écrivent.

Trois questions, trois mécanismes :

| Question | Mécanisme | Ce qu'il résout |
|---|---|---|
| Quels objets ai-je modifiés, et dans quel ordre les écrire ? | **Unit of Work** | suivre les changements, ordonner les écritures, commit ensemble |
| Deux lectures de la même ligne doivent-elles rendre le même objet ? | **Identity Map** | une seule instance par enregistrement, cohérence des modifications |
| Faut-il tout charger avec l'objet ? | **Lazy Load** | ne charger que ce qui est utilisé, au prix d'appels supplémentaires |

Fowler qualifie `Unit of Work` d'« essential » pour résoudre à la fois le suivi des changements et la cohérence (p. 53). Ces trois mécanismes sont détaillés dans `04-unit-of-work-identity-map-lazy-load.md`.

## 4. Lire des données (p. 55)

- Les **finders** enveloppent un `select` derrière une méthode : `find(id)`, `findForCustomer(customer)`.
- Attention : **une requête travaille sur l'état de la base, pas sur l'état des objets en mémoire** (p. 55). Un objet ajouté à une collection en mémoire n'apparaîtra pas dans un `find` ultérieur. Fowler conseille de faire les requêtes **au début**.
- Ne jamais faire de requêtes répétées sur la même table pour charger plusieurs lignes : charger par lot (p. 55).
- Les finders sur des classes ligne-par-ligne ne doivent pas être statiques si on veut pouvoir substituer la source (test) — sinon, séparer les finders (p. 55).

## 5. Le mapping structurel, en carte (p. 57-62)

Deux problèmes de représentation :

1. **Les liens** : un objet stocke une référence ; une table stocke une clé. On garde l'identité relationnelle dans l'objet (`Identity Field`) et on traduit entre références et clés.
2. **Les collections** : un objet peut avoir une collection dans un champ ; la normalisation impose des liens mono-valués. D'où l'inversion : la ligne enfant porte la clé étrangère, pas le parent (p. 57).

| Situation | Pattern | Remarque |
|---|---|---|
| Référence simple | `Foreign Key Mapping` | cas de base |
| Collection | `Foreign Key Mapping` + requête, ou `Lazy Load` | détecter ajouts et retraits est la partie coûteuse (p. 58) |
| Objet possédé, non partagé | `Dependent Mapping` | simplifie le mapping d'une collection (p. 58) |
| Plusieurs-à-plusieurs | `Association Table Mapping` | table d'association dédiée (p. 59) |
| Structure isolée, jamais requêtée par ses parties | `Serialized LOB` | attention : la base devient un système de fichiers transactionnel (p. 60) |

**Ordre des collections** : ne pas compter sur l'ordre d'une collection persistée. Un ensemble non ordonné, ou un tri explicite à la lecture, est plus sûr (p. 59).

### Héritage : trois options, aucun gagnant (p. 60-62)

| Option | Forme | Coût |
|---|---|---|
| **Single Table Inheritance** | une table pour toute la hiérarchie | colonnes inutilisées, table large ; simple et résilient aux refactorings |
| **Concrete Table Inheritance** | une table par classe concrète | pas de jointure, mais toute modification de la superclasse se répercute partout |
| **Class Table Inheritance** | une table par classe | relation la plus simple, mais jointures multiples au chargement |

Fowler mélange les patterns dans une même hiérarchie quand c'est utile, et rappelle que le choix se discute avec les DBA (p. 62). Le détail de ces patterns est dans `08-inheritance-mapping.md`.

## 6. Construire le mapping (p. 63-65)

Trois situations, trois stratégies :

| Situation | Stratégie |
|---|---|
| Le schéma est à vous, domaine simple | concevoir les tables classiquement, `Row` ou `Table Data Gateway` |
| Le schéma est à vous, domaine riche | construire le modèle **sans regarder la base**, puis le mapper (`Data Mapper`) |
| Schéma existant, non modifiable | partir du schéma, accepter l'indirection |
| Schéma existant, négociable | traiter la base comme un détail à faire évoluer avec le modèle |

**Le piège** : « Spending six months building a database-free Domain Model and then deciding to persist it differently » (p. 63). Le conseil du modèle d'abord ne vaut que dans des cycles courts et itératifs.

**Métadonnées** (p. 65) : quand le mapping est répétitif, le code l'est aussi — et le code répétitif est un symptôme de design. `Metadata Mapping` permet de générer ou d'interpréter le mapping à partir d'une description. C'est la raison pour laquelle les outils O/R commerciaux fonctionnent ainsi. Le chapitre 13 est hors tranche ; le principe — **ne pas écrire à la main ce qui est régulier** — reste.

## 7. Connexions et transactions (p. 66-67)

- Une connexion coûte cher : **pool** plutôt que créer/fermer.
- Une connexion est liée à une transaction : l'ouvrir au début, la fermer au commit ou au rollback.
- **Un Unit of Work est le lieu naturel pour gérer ensemble la transaction et la connexion** (p. 67).
- Ne pas compter sur le ramasse-miettes pour fermer les connexions (p. 67).

## 8. Points de vigilance (p. 68)

- `select *` casse si les colonnes sont réordonnées et que le code lit par position. Lire par **nom de colonne** ; si on lit par position, garder l'accès très près de la requête.
- Pour chaque structure de mapping, avoir des **tests CRUD simples** : ils détectent la dérive entre le SQL et le code.
- Le SQL statique est plus facile à préparer et à régler que le SQL construit dynamiquement.

## 9. Ce que ce fichier ne donne pas

- **Pas de catalogue structurel ici.** Les patterns de mapping (Identity Field, Foreign Key Mapping, Inheritance Mappers…) sont nommés pour situer le problème ; leur détail est dans `06-identity-and-links.md`, `07-owned-objects-and-lob.md` et `08-inheritance-mapping.md`.
- **Pas de Repository.** La couche d'accès n'est pas le pattern Repository ; celui-ci appartient à `ddd-tactical`.
- **Pas de choix d'outil.** « For most cases I recommend buying a database-mapping layer rather than building one yourself » (p. 174) : le fichier dit ce que la couche doit faire, pas quelle bibliothèque l'implémente.
