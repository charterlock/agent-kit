---
description: Transforme une feature, une description ou un fichier de spécification en backlog candidat — capacités, epic-placeholders et US détaillées pour le prochain cycle seulement, dans docs/us/. Ne code rien, ne décide rien.
---

Feature ou spec : $ARGUMENTS

Si l'entrée ci-dessus est vide, demande la feature visée **et l'horizon** — quelle part entre dans le prochain cycle — puis arrête-toi. Sans horizon, tu ne sais pas quoi découper, et tu découperas tout.

Charge `user-stories` avant d'écrire, et `story-slicing` pour la découpe. Tu produis un **backlog candidat**, pas un engagement : chaque ligne reste à valider par le PO.

## Étapes

1. **Lire l'entrée.** Un chemin → lire le fichier en entier. Une description → la prendre telle quelle, sans la compléter par déduction. Ce qui n'est pas écrit devient une question, jamais une règle.
2. **Extraire les capacités.** Une capacité est un but qu'un rôle atteint, observable de l'extérieur. Ne sont pas des capacités : les exigences techniques (performance, sécurité, format), les décisions d'interface, les règles sans acteur. Les lister dans « Hors backlog ». Chaque capacité reçoit un identifiant stable `C1`, `C2`… : il ne se renumérote jamais.
3. **Juger la taille, sans découper.** Une capacité qui tient en 3 à 8 scénarios concrets est une story — seuil du kit, pas de Cohn. Au-delà, c'est un epic : un placeholder, pas une story mal formée (Cohn p. 23-24). Ne jamais estimer en jours ni en points — la taille est relative à l'équipe (p. 23). Une capacité peut aussi rester un epic pour une autre raison, même dans le prochain cycle : ses règles ne sont pas données. La taille n'est pas le seul motif de ne pas découper — découper sans les règles produit des tranches inventées.
4. **Placer chaque capacité sur un horizon** : `prochain cycle` ou `plus tard`. Si l'horizon n'a pas été donné, tout est `plus tard` et tu n'écris aucune US.
5. **N'écrire un fichier que pour les stories du prochain cycle.** Un epic n'a pas de fichier : une ligne d'index et une phrase de but suffisent. Ne pas écraser un fichier existant : le signaler.
6. **Découper seulement ce qui entre dans le prochain cycle** et dépasse 8 scénarios : par opération ou par frontière de données (Cohn p. 25). Jamais par couche. Un epic hors du prochain cycle ne se découpe pas (Patton p. 240), il attend.
7. **Écrire `docs/us/00-index.md`** : un tableau ID / capacité / niveau / horizon / étape / verdict (colonne `Étape` : voir ci-dessous), la section « Hors backlog », les questions transverses, et le bloc `## Exécution` (voir ci-dessous). Si l'index existe déjà (créé par `/setup`), conserve son bloc `## Exécution` tel quel et écris le reste autour. Chaque story a son fichier `docs/us/NN-<slug>.md`, NN sur deux chiffres, slug en minuscules sans accents.
8. **Rendre le rapport.**

## Gabarit d'une US

```text
# US-NN — <titre court>

En tant que <rôle>, je veux <capacité>, afin de <bénéfice>.

**Cap** : C<n> — <libellé de la capacité>
**Impact** : I<n> — <impact soutenu, ou `non tracé` si la US ne vient pas d'une carte>
**Source** : <feature, fichier de spec, section>
**Validé par** : <à écrire par le PO : son nom et la date, AAAA-MM-JJ>

## Scénarios

### S1 — <titre>
Étant donné <contexte concret>
Quand <action>
Alors <résultat observable>

## Hypothèses
H1 — ...

## Questions ouvertes
Q1 — ...

## Hors périmètre
- ...

## Readiness
| Critère | Oui / Non |
|---|---|
| Rôle, capacité et bénéfice en une phrase | |
| Fermée : un but atteint, pas une activité | |
| Testable : l'observation qui prouve la fin est nommée | |
| Petite : traverse le flux en quelques jours | |
| Cas d'erreur et limites écrits | |
| Hors périmètre écrit | |
| Le PO a validé dans ce fichier | |

**Verdict** : `PAS PRÊTE` tant que la dernière ligne n'est pas `Oui`.
```

## Colonne `Étape` de l'index

`Étape` nomme **la prochaine commande du flux** pour cette US. Vocabulaire fermé : `/refine-us`, `tdd-pair`, `/verify-us`, `/sync-docs`, `livrée`, et `—` pour un epic ou une capacité `plus tard`. Tu écris `/refine-us` pour chaque US écrite ; tu ne l'avances jamais, et tu conserves la valeur d'une ligne déjà présente.

C'est une **vue** : le `Verdict` et la section `## Implémentation` du fichier de la US font foi. Si l'index et le fichier divergent, le fichier gagne et l'écart se signale. Chaque commande suivante dit, dans sa « Prochaine étape », quelle valeur écrire ; c'est le PO ou le dev qui la change.

## Bloc d'exécution de l'index

`docs/us/00-index.md` porte aussi la convention qui relie chaque scénario à son test. Ce
bloc est un emplacement : le dev le remplit, `/verify-us` le lit. Ne choisis aucun
framework à la place du projet.

```text
## Exécution

| Champ | Valeur |
|---|---|
| Commande de test | `<commande>` |
| Dossier des tests | `<chemin>` |
| Liaison par défaut | `test-nommé` ou `gherkin` |
| Dossier des features | `<chemin>` (si Gherkin) |
| Runner des features | `<commande>` (si Gherkin) |
| Filtre par scénario | `<gabarit>` |
```

Le contrat des deux liaisons est dans `docs/agent-kit/scenarios-executables.md`. Une US
peut surcharger la convention avec une ligne `**Test** : <commande>` si son scénario
demande un runner différent.

## Format de réponse

Rends exactement ceci :

### Capacités

| ID | Capacité | Rôle | Niveau (story / epic) | Horizon | Pourquoi ce niveau |
|---|---|---|---|---|---|

### Découpes proposées

Seulement pour les capacités du prochain cycle qui dépassent 8 scénarios. Pour chacune : les tranches, leur test d'acceptation en langage métier, et ce qu'elles laissent dehors.

### US écrites

| Fichier | Capacité | Scénarios | Verdict |
|---|---|---|---|

### Epic-placeholders

| Capacité | Phrase de but | Pourquoi pas maintenant |
|---|---|---|

### Hors backlog

Les exigences techniques, décisions d'interface et règles sans acteur, avec leur source.

### Questions ouvertes

Une question par ligne, préfixée `Q1`, `Q2`… Sans réponse inventée.

### Prochaine étape

Une ligne par cas rencontré, jamais plus de quatre :

- Questions ouvertes → le PO répond d'abord ; aucune US n'avance avec une règle inventée.
- Aucun horizon donné (tout est `plus tard`) → le PO nomme ce qui entre dans le prochain cycle, puis relancer `/backlog`.
- Backlog relu par le PO → `/refine-us docs/us/NN-<slug>.md`, sur **une** US du prochain cycle.
- Bloc `## Exécution` encore en placeholders → `/setup` le détecte, ou le dev le remplit, avant `tdd-pair` ; `/verify-us` le lit.

Termine par les compteurs : nombre de capacités, d'epics, d'US écrites, de questions.

## Règles

- Ne jamais présenter une hypothèse comme un critère validé.
- Ne jamais inventer un montant, un délai, un rôle ou une règle de gestion : c'est une question ouverte.
- Ne pas estimer : ni points, ni jours, ni « taille relative ». Le kit n'a pas de skill d'estimation.
- Ne pas découper un epic qui n'est pas dans le prochain cycle : un placeholder qui se découpe devient un plan de construction.
- Une capacité bloquée par une règle inconnue reste un epic-placeholder, même dans le prochain cycle : nommer la question, pas la tranche.
- Ne pas traiter « c'est un epic » comme un reproche : c'est une information d'horizon (`story-slicing`).
- Ne pas nommer une technique de découpe (SPIDR…) comme si elle venait du kit : le principe est sourcé (Cohn p. 75-76), le catalogue de patterns ne l'est pas.
- Une US écrite reste `PAS PRÊTE` tant que la ligne « Le PO a validé dans ce fichier » n'est pas à `Oui` **et** que la ligne `**Validé par**` ne porte pas un nom et une date. Ces deux écritures sont le geste de validation : elles appartiennent au PO, tu ne les remplis jamais, même si on te dit « c'est validé ».
- **Les identifiants sont stables** : une capacité `C1` et un scénario `S1` ne se renumérotent jamais, même après une découpe. Un nouvel élément prend le prochain numéro.
- **Un identifiant de scénario est une poignée exécutable** : `S1` est ce que le test portera (`test_s1_…` ou `@S1`). Le changer casse la liaison.
- **Ne pas inventer un impact** : si la US ne vient pas d'une carte d'impact, écrire `**Impact** : non tracé` — c'est une information, pas un défaut.
- **Le bloc `## Exécution` ne choisit aucun framework** : il nomme la commande et le dossier que le projet utilise déjà, ou laisse le placeholder. Le dev le remplit.
- N'écrire que dans `docs/us/`. Ne rien coder, ne rien tester.

---

**Provenance** : l'epic comme story trop grande et comme placeholder, et ses deux formes COMPOUND / COMPLEX, viennent de Cohn (p. 6, 14, 23-25) ; la découpe par opération ou par frontière de données aussi (p. 25) ; le principe `slice the cake` également (p. 75-76). Le juste-à-temps et la verticalité d'une tranche viennent de Patton, `docs/agent-kit/user-story-mapping/` (p. 240, 134-136). L'extraction des capacités elle-même n'a pas de source dans le kit. Les identifiants `C1`, `I1`, `US-NN` et `S1…Sn`, et la règle de stabilité, sont des **conventions du kit** : elles rendent la chaîne US → scénario → liaison → test vérifiable par `/verify-us`.
