# Contrat des findings de revue — schéma JSON v1

Le rapport du `code-reviewer` reste lisible par un humain. Quand il doit être exploité par le runner — notamment pour qu'un nœud `foreach` corrige les findings un par un par `tdd-microcycle@1` — il porte en plus un **bloc `findings`** structuré.

Le contrat est stable et versionné : `schema_version: 1`. Le format Markdown seul ne change pas ; le bloc est ajouté en fin de rapport.

## Forme du bloc

Un rapport structuré contient **exactement un** bloc de code clôturé, balisé `findings`, placé **à la fin du rapport**. Le contenu du bloc est un objet JSON unique, sans commentaire ni texte hors JSON.

````text
```findings
{
  "schema_version": 1,
  "artifact": "diff:src/review.py",
  "grid": "clean-code",
  "findings": []
}
```
````

Le bloc est obligatoire pour l'agent `code-reviewer` en fin de rapport ; côté runner, son absence est tolérée comme rapport non structuré, alors qu'un bloc présent et invalide est une erreur explicite. Trois états sont distingués par le runner :

| État du rapport | Effet |
|---|---|
| **Bloc absent** | Findings **non structurés** : le rapport Markdown reste une revue lisible, mais aucun finding n'est indexé ni itéré par `foreach`. |
| **Bloc présent et invalide** | **Erreur explicite** : JSON illisible, schéma non conforme, doublon d'`id`, valeur hors enum, `line` invalide, etc. Le runner nomme le rapport, l'essai et la raison ; il n'ignore pas le bloc et ne le tronque pas en silence. |
| **Bloc présent et valide** | Le runner range les findings dans `evidence/<revue>.<essai>.findings.json`. |

`<revue>` est le nom du nœud de revue dans le graphe, `<essai>` le numéro d'essai du runner. Le fichier contient l'objet validé, conservé comme preuve.

## Objet racine

| Champ | Type | Obligatoire | Contrainte |
|---|---|---|---|
| `schema_version` | entier | oui | vaut exactement `1` |
| `artifact` | chaîne | oui | ce qui a été relu : diff, fichiers ou dépôt (non vide) |
| `grid` | chaîne | oui | slug de la grille utilisée (`clean-code`, `refactoring`, …) |
| `findings` | tableau | oui | liste d'objets finding, éventuellement vide |

## Objets finding

Champs **obligatoires** :

| Champ | Type | Contrainte |
|---|---|---|
| `id` | chaîne | non vide et **unique** dans le tableau `findings` |
| `severity` | chaîne | `blocking`, `major`, `minor` ou `nit` |
| `kind` | chaîne | `behavior`, `structure` ou `nit` |
| `title` | chaîne | titre court et non vide |
| `file` | chaîne | chemin du fichier concerné, non vide |
| `line` | entier ou `null` | entier `>= 1`, ou `null` pour un finding au niveau du fichier |
| `symptom` | chaîne | ce qu'on observe concrètement |
| `fix` | chaîne | changement minimal proposé |

Champs **optionnels** :

| Champ | Type | Rôle |
|---|---|---|
| `rule` | chaîne | règle ou smell du catalogue choisi, avec son identifiant |
| `impact` | chaîne | conséquence concrète si le finding reste |
| `test` | chaîne | test à écrire, formulé en Given-When-Then (Given contexte, When action, Then résultat observable), qui doit échouer avant le correctif |
| `skill` | chaîne | skill qui possède la décision |

Les valeurs de sévérité et de classe reprennent le vocabulaire du rapport humain : `blocking` = bloquant, `major` = majeur, `minor` = mineur, `nit` = préférence ; `kind` sépare le comportement, la structure et le nit.

## Exemple concret

```findings
{
  "schema_version": 1,
  "artifact": "diff:src/approval.py",
  "grid": "clean-code",
  "findings": [
    {
      "id": "F1",
      "severity": "major",
      "kind": "behavior",
      "title": "Un refus silencieux est traité comme une approbation",
      "file": "src/approval.py",
      "line": 42,
      "symptom": "Une réponse vide ou un timeout retombe sur le chemin d'approbation.",
      "fix": "Rendre le résultat explicite et refuser quand la réponse est absente.",
      "rule": "clean-code — ne pas masquer un cas d'erreur",
      "impact": "Une demande non validée peut être exécutée.",
      "test": "Given une réponse vide, When le service traite la réponse, Then le refus est explicite",
      "skill": "clean-code"
    },
    {
      "id": "F2",
      "severity": "nit",
      "kind": "nit",
      "title": "Nom de variable abrégé",
      "file": "src/approval.py",
      "line": null,
      "symptom": "Le paramètre `resp` ne dit pas ce qu'il contient.",
      "fix": "Le renommer `approval_response`.",
      "skill": "clean-code"
    }
  ]
}
```

## Consommation par `foreach`

Un nœud d'appel `foreach: <revue>` itère sur les findings validés du nœud de revue désigné. Dans son champ `with`, il expose :

- `${finding.<champ>}` pour chaque champ du finding (`id`, `severity`, `kind`, `title`, `file`, `line`, `symptom`, `fix`, et les optionnels `rule`, `impact`, `test`, `skill`) ;
- `${finding.location}`, dérivé de `file` et `line` : `file:line` quand `line` est un entier, `file` seul quand `line` vaut `null`.

Exemple :

```text
node fix
  does: corriger chaque finding par un cycle TDD borné
  uses: tdd-microcycle@1
  foreach: review
  with: scenario=${finding.id}, test-command=`pytest -q`, test-path=tests/, src-path=src/
  out: fix-proof
  max: 3
  max-depth: 2
  pass: review
  fail: suspend:review-stuck
```

`graph_check` refuse un placeholder `${finding.X}` inconnu. Un bloc absent laisse le rapport non structuré : `foreach` n'a alors aucun finding à parcourir. Le bornage (`max`, `max-depth`) et la reprise d'une boucle revue → corrections sont décrits dans [les graphes réutilisables](graphs.md).
