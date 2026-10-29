# Extensions, échecs et variations

## Pourquoi les extensions portent l'essentiel

> Extension conditions are where the really interesting parts of the requirements and design live. (p. 72)

Le scénario nominal est facile à écrire et souvent évident. Ce qui distingue un bon cas d'usage, c'est la couverture des branches : erreurs, alternatives de succès, timeouts, pannes.

## Deux temps, dans cet ordre

1. **Brainstormer** toutes les possibilités, sans juger.
2. **Rationaliser** : éliminer, fusionner, garder ce que le système doit détecter et traiter (p. 72-73).

L'ordre est impératif : écrire le traitement d'un échec épuise l'énergie nécessaire pour continuer la liste. Le livre a vu des équipes s'arrêter à la troisième branche et rater les suivantes (p. 72).

## Brainstormer les échecs

Le livre donne une liste de sources (p. 72) :

- données ou demandes invalides de l'acteur primaire ;
- échec d'une validation ;
- absence de réponse ou réponse en erreur d'un acteur secondaire ;
- inaction de l'acteur primaire (timeout) ;
- données corrompues découvertes sur disque — **même si cela semble interne** ;
- défaillance de performance critique que le système doit détecter.

Inclure aussi les **chemins de succès alternatifs** : le cas d'usage est une linéarisation d'un comportement maillé, tout autre succès se rattache au scénario nominal (p. 72).

### L'échec interne compte

Le livre raconte l'anecdote d'un système livré sans gestion des données manquantes : un vice-président interroge un grand client, le système répond « No Data Found », réunion de crise. Une seule cellule corrompue. Leçon : « how the system reacts upon detecting bad internal data is really part of the external requirements » (p. 73).

## Rationaliser la liste

| Critère | Décision |
|---|---|
| le système peut-il le détecter ? | sinon, exclure (p. 73) |
| est-ce une simple exécution incorrecte du SuD ? | exclure, sauf si critique (p. 73) |
| l'effet atteint-il le monde extérieur ? | inclure (p. 74) |
| mauvaise conduite d'un acteur externe ? | inclure (p. 74) |
| timeout, abandon, non-réponse ? | inclure (p. 74) |
| faut-il protéger un intérêt de partie prenante ? | inclure (p. 74) |
| le système doit-il tester cet échec ? | sinon, exclure (p. 74) |

En cas de doute, **inclure** : le coût d'une condition en trop est faible, celui d'une extension oubliée est élevé (p. 74).

Résultat attendu : un scénario nominal court, une liste d'extensions longue (p. 74).

## Écrire une condition

Forme : un groupe nominal ou une phrase qui dit **ce qui diffère** du scénario nominal, éventuellement au passé.

```
Invalid PIN:
Network is down:
The customer walked away (timeout):
Cash did not eject properly:
```

### Conventions de numérotation

| Forme | Sens |
|---|---|
| `2a.` | première condition à l'étape 2 |
| `2b.` | seconde condition à la même étape |
| `2-5a.` | condition possible aux étapes 2 à 5 |
| `*a.` | condition possible à tout moment |

Les conditions `*` se listent en premier (p. 74-75). Le deux-points après la condition marque sa fin et rend la lecture beaucoup plus claire (p. 74).

Ne pas se battre sur le choix de l'étape quand l'erreur peut survenir à l'entrée ou à la validation : la mettre à la validation, s'il y en a une (p. 75).

## Réparer ou abandonner

Le fragment d'extension reprend **au moment où la condition est détectée** et suit les mêmes règles d'écriture que le scénario nominal (p. 75).

Trois fins possibles (p. 75) :

1. **l'étape est réparée** : le récit reprend comme si rien ne s'était passé ;
2. **l'étape redémarre** : le problème est levé, on reprend au début de l'étape ;
3. **le cas d'usage échoue** : « the use case ends », « fail! ».

Dans les deux premiers cas, inutile d'écrire où l'on reprend : c'est évident. Dans le troisième, les étapes ont déjà mis les intérêts en sécurité. Écrire « go to step xxx » alourdit le texte et est rarement nécessaire (p. 76).

### Indentation

```
2a. Insufficient funds:
    2a1. System notifies customer, asks for a new amount.
    2a2. Customer enters new amount.
```

### Échec dans l'échec

On continue l'indentation et la numérotation aussi longtemps que c'est lisible, puis on extrait un sous-cas d'usage (p. 76).

Exemple du livre (p. 76) :

```
6a. Clerk decides to exit without completing minimum information:
    6a1. System warns Clerk it cannot finalize the form…
        6a1a. Clerk chooses to continue entering loss or to save as "intermediate".
        6a1b. Clerk insists on exiting…: System discards saves and exits.
```

**Limites pratiques** : environ **3 pages** de texte et **4 niveaux d'indentation**. Au-delà, extraire (p. 77). Créer un cas d'usage a un coût réel : en-tête, étiquette, suivi, maintenance (p. 77).

## Remontée des échecs

Un échec de bas niveau remonte en échec de haut niveau. L'appelant ne veut pas savoir *pourquoi* le sous-but a échoué, seulement **qu'il a échoué** (p. 77).

L'image du livre : le « pantalon rayé ». La ceinture est le but ; chaque jambe est l'ensemble des scénarios de succès ou d'échec ; chaque rayure est un scénario. Un sous-cas d'usage est un petit pantalon : l'appelant ne regarde que la sortie, jambe gauche (succès) ou droite (échec) (p. 78).

C'est ce mécanisme qui évite l'explosion combinatoire des scénarios (p. 77).

## Variations technologiques ou différées

Section distincte, rarement utilisée : marquer une différence de **moyen**, pas de comportement — « ce que nous faisons est fondamentalement identique, la façon de le faire diffère » (p. 79).

Exemples : payer par chèque, virement ou avoir ; identifier le client par carte, empreinte ou scan oculaire (p. 79).

Le marqueur se pose sur l'étape concernée, sans polluer le scénario nominal :

```
1. Customer identifies self, bank and account #.

Technology variations
1a. Customer identification is done with one of
    - bank card and PIN
    - eye scan
    - fingerprint
```

Attention : si l'on y met des conditions et des actions, la section est mal employée (p. 79).

## Cas d'usage d'extension

Variante exceptionnelle : sortir toute une branche dans son propre cas d'usage, avec sa condition de déclenchement dans le champ *Trigger*, sans que le cas de base le nomme (p. 80-81).

Le livre en a vu **trois usages justifiés en six ans** (p. 81). Le cas typique : des services asynchrones nombreux qui ne perturbent pas le flux principal — le correcteur orthographique d'un traitement de texte, par exemple, pour que l'équipe A n'ait pas à modifier « Write text » à chaque nouveau service (p. 81-82).

Coût : le cas de base ignore qui l'étend ; sans outil, on ne peut pas le savoir (p. 81).

**Recommandation** : liaison normale par nom de but dans l'étape. Les cas d'usage d'extension restent l'exception (p. 81).

## Le piège des `if`

Le livre est catégorique : ne pas écrire de `if` dans les scénarios (p. 69). Un seul passerait ; dès le deuxième, le lecteur perd le fil, et il y en a toujours un troisième, puis un `if` dans le `if`. Tous ceux qui ont essayé sont revenus aux extensions (p. 69).

Contre-exemple du livre : un cas d'usage « Perform clean spark plugs service » avec 17 étapes et des `if` imbriqués — illisible, et à réécrire (p. 69).
