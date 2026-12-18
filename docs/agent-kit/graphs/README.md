# Registre des sous-graphes

Un sous-graphe réutilisable est un **contrat versionné**, pas un exemple à recopier. Le registre vit ici : un fichier `.graph` par sous-graphe, résolu par `uses: nom@version`. La note de design — état de l'art, options écartées, limites — est dans [`design.md`](design.md).

## Pourquoi un registre

Un graphe plat oblige à recopier une méthode dans chaque parcours. La copie dérive : une porte corrigée dans un endroit reste fausse dans l'autre. Le registre donne une seule définition, une version, et un contrat d'entrée/sortie.

La distinction est celle de BPMN :

- **embedded subprocess** : même identité, même portée, pas de résultat propre. Utile pour grouper.
- **call activity** : instance séparée, état propre, version, portes propres. Utile pour réutiliser.

Un sous-graphe qui a son propre cycle de vie, sa propre suspension et ses propres portes est un **call**.

## Le contrat

```text
node s3
  does: faire exécuter S3 par tdd-worker
  uses: tdd-microcycle@1
  with: scenario=S3, test-command=`pytest -q -k S3`, test-path=tests/, src-path=src/
  out: s3-proof
  max: 2
  max-depth: 2
  pass: s4
  fail: suspend:dev-stuck
```

| Champ | Rôle | Refusé si |
|---|---|---|
| `uses` | `nom@version` du sous-graphe | version absente, sous-graphe introuvable |
| `with` | les entrées déclarées par le sous-graphe | entrée manquante ou inconnue |
| `out` | lie les sorties du sous-graphe | sortie non liée |
| `max` | borne les réessais de l'appel | boucle sans borne |
| `max-depth` | borne la profondeur d'appel | hors 1..8, ou plus petit que la profondeur réelle |
| `pass` / `fail` | les arêtes après succès ou échec | cible inexistante |

Un nœud d'appel **ne porte ni `check`, ni `gate`, ni `sees`** : la porte est celle du sous-graphe. Une seconde porte sur le nœud d'appel peut contredire la première.

Un sous-graphe appelé :

- déclare une `version` entière ;
- déclare ses `inputs` et `outputs` ;
- a **exactement un `stop`** ;
- a **au moins une porte exécutable** ;
- ne se rappelle pas lui-même : les cycles d'appels sont refusés.

L'hôte qui exécute le call préfixe les suspensions de l'enfant (`s3.test-design`), mappe son échec sur l'arête `fail` du parent, et conserve son histoire comme preuve. Le kit livre le contrat ; il ne livre pas l'exécuteur.

Pour une implémentation en TDD, un appel = un scénario ou finding ; pas de nœud `red` fourre-tout qui écrit tous les tests avant un `implement` global (test-first par lot).

## Le sous-graphe livré

[`tdd-microcycle.graph`](tdd-microcycle.graph) — `tdd-microcycle@1` : trois phases (`red`, `green`, `refactor`), une porte et une frontière d'écriture par phase, une seule sortie, une suspension `test-design`. Les trois phases sont exécutées par un agent (`agent: true`) ; `red` écrit l'empreinte des fichiers de `${test-path}` dans `.agentkit/tdd/${scenario}.sha256`, et `green` comme `refactor` vérifient que cette empreinte est inchangée en plus de leur frontière d'écriture (`git status --porcelain`) ; `red` vérifie aussi que `${src-path}` n'a pas bougé depuis le dernier `green`/`refactor` (`.agentkit/tdd/src.sha256`), que `green` et `refactor` réécrivent après leur porte. Le test rouge ne peut donc être ni réécrit ni affaibli, et les cycles suivants peuvent repartir d'un `${src-path}` déjà modifié. Le nœud d'appel du graphe `feature-to-docs` l'utilise ; un graphe de correction de revue l'appelle une fois par finding.

## Ce que le contrat ne prouve pas

Le call ne rend pas le sous-graphe plus honnête. Si la porte `red` est faible, l'appel hérite de la faiblesse. La preuve externe reste le rejeu du test sur le code d'avant le correctif — une commande de CI, pas une propriété du format.
