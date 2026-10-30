# Limites, collisions, et ce que ce livre possède

Ce livre comble un trou nommé deux fois dans `docs/agent-kit/skills-map.md` : « découper une US trop grosse » et « la charnière PM → PO → backlog ». Il ne comble pas les autres, et il recouvre délibérément des objets déjà attribués. Ce fichier fixe la frontière.

## 1. Ce que Patton possède

**Une question** : ce travail est trop gros — où et comment le couper ?

**Quatre gestes**, tous sourcés :

| Geste | Ce qu'il produit | Page |
|---|---|---|
| Couper par résultat | une tranche qui atteint un outcome nommé | p. 27-29 |
| Couper en vertical | un cupcake : un peu de chaque couche, évaluable | p. 134-136 |
| Couper par critère d'acceptation | une story par critère vérifiable | p. 228 |
| Amincir (*thin*) en Good-Better-Best | une version « good enough » livrable | p. 229-232 |

Et **une interdiction** : ne pas découper d'avance tout ce qui n'entre pas dans le cycle (p. 240).

## 2. Ce que Patton ne possède pas

| Question | Propriétaire | Pourquoi pas Patton |
|---|---|---|
| Cette story est-elle prête ? | `user-stories` | INVEST, readiness et les smells de Cohn sont des critères de qualité ; Patton ne les donne pas |
| Faut-il poursuivre cette opportunité ? | `mapping-opportunities` / `prioritizing-opportunities` | Patton dit « go-forward or trash » (p. 144) sans méthode de comparaison |
| Quel résultat mesurer, et comment ? | `framing-outcomes` | Patton dit « use metrics » (p. 154) sans nommer de métrique |
| Quel comportement doit changer chez quel acteur ? | `mapping-desired-behavior-impacts` | Patton affirme que derrière un outcome il y a un comportement (p. 30), sans méthode d'impact mapping |
| Quel scénario complet, avec quelles branches ? | `use-cases` | Patton cite les *three amigos* (p. 159) ; Cockburn possède le scénario et ses extensions |
| Par où entrer dans le code, et quand est-ce fini ? | `outside-in-tdd` | Le *walking skeleton* de Patton (p. 55) est fonctionnel, pas un test d'acceptation |
| Comment écrire le prochain test ? | `tdd-by-example` | Aucun contenu de cycle rouge/vert |
| Comment persister, modéliser, architecturer ? | `ddd-*`, `enterprise-persistence`, `clean-architecture` | Hors sujet |

## 3. Les trois collisions à arbitrer

### Collision A — « découper une story » : Cohn contre Patton

Cohn donne le principe (`slice the cake`, p. 75-76 de Cohn) et quatre gestes : par opération, par frontière de données, investigation puis réalisation, ou pas de découpe (p. 24-27, 76 de Cohn). Patton donne des gestes différents, et surtout un **moment** : la découpe se décide en atelier, avec les builders, sur les critères d'acceptation.

Arbitrage : **`user-stories` juge la readiness** (une story est-elle prête ?) ; **`story-slicing` produit la tranche** (comment la rendre prête). Une story peut être mal découpée et prête ; elle peut être bien découpée et pas prête. Les deux verdicts sont indépendants.

### Collision B — « opportunité » : Torres contre Patton

Patton utilise « opportunity » pour l'idée qui entre dans le cycle (p. 143) ; Torres en fait un nœud d'un arbre de besoins. Ce ne sont pas les mêmes objets : l'opportunité de Patton est un **lot de travail candidat**, celle de Torres un **besoin non résolu**.

Arbitrage : `mapping-opportunities` possède la structure de l'espace des besoins ; `story-slicing` reçoit une opportunité déjà choisie et la découpe. Le skill doit refuser de trancher « quelle opportunité » — c'est `prioritizing-opportunities`.

### Collision C — « walking skeleton » : Patton contre GOOS

Le *functional walking skeleton* de Patton (p. 55) traverse la fonctionnalité de bout en bout pour exposer les risques **techniques**. Le WALKING SKELETON de Freeman & Pryce est un test d'acceptation qui traverse l'architecture pour prouver que la fonctionnalité est branchée.

Arbitrage : même mot, deux preuves. `outside-in-tdd` possède le squelette **testé** ; `story-slicing` possède la tranche **planifiée**. Un walking skeleton de Patton n'est pas un test ; il ne remplace pas le test d'acceptation de GOOS.

## 4. Le trou que Patton ne comble pas

**Aucun catalogue nommé.** Le livre ne numérote pas ses patterns de découpe. Un skill qui écrirait « pattern 4 : split by business rule » inventerait une taxonomie absente du texte. Le skill doit donc présenter les gestes **comme des options à choisir en conversation**, avec leur critère de réussite, et refuser de les présenter comme une liste exhaustive.

**Pas de règle de priorisation entre tranches.** Patton découpe vers un outcome ; si deux outcomes concurrents existent, le livre ne dit pas lequel prendre.

**Pas de méthode de mesure.** « Use metrics » (p. 154) est une injonction, pas une technique.

## 5. Écarts de pagination

Le PDF local est l'édition O'Reilly 2014 (324 pages PDF, 278 pages imprimées). Toutes les citations de ce dossier renvoient à la **page imprimée**, avec `page imprimée = page PDF − 46`. Un lecteur qui ouvre une autre édition trouvera le même texte à quelques pages près, jamais la même pagination : citer sans vérifier le fichier produirait une référence fausse.

## 6. Ce que le dossier ne prétend pas être

Ce dossier est une **tranche** (ch. 2-4, 10-12, 16-17), pas un digest complet. Les chapitres écartés sont nommés dans le `00-index.md` avec leur raison. Une question qui tombe dans un chapitre écarté — par exemple la fabrication du *backbone* (ch. 5) — n'a pas de réponse sourcée ici, et le skill doit le dire plutôt que d'improviser.
