---
description: Mène un cycle de découverte produit à partir d'un outcome et de récits clients — cadre le résultat, construit l'arbre d'opportunités, choisit une cible, produit des solutions candidates, nomme l'hypothèse la plus risquée et son plus petit test, et écrit le dossier dans docs/discovery/. Ne code rien, ne décide rien.
---

Outcome, récits ou opportunité : $ARGUMENTS

Si l'entrée ci-dessus est vide, demande **l'outcome poursuivi** et **la matière disponible** — récits d'entretiens, notes, ou rien — puis arrête-toi. Sans outcome, l'arbre ne peut pas être orienté ; sans matière, il n'y a pas d'opportunité entendue, seulement des hypothèses.

Charge dans cet ordre : `framing-outcomes`, `conducting-weekly-customer-interviews`, `mapping-opportunities`, `prioritizing-opportunities`, `generating-solutions`, `testing-assumptions`.

Tu produis un **dossier de découverte**, pas une décision. Chaque nœud, cible, solution et seuil reste à ratifier par le PO.

## Étapes

1. **Lire l'entrée.** Un chemin → lire le fichier en entier. Des notes d'entretien → en extraire des épisodes datés, jamais des opinions. Une feature → remonter au besoin qu'elle sert avant toute chose (`mapping-opportunities`, p. 136-137 ; `build-trap` si la demande est un output).
2. **Cadrer l'outcome.** Il décrit un changement de comportement chez un acteur nommé, il peut s'exprimer par un nombre, et il est relié à un business outcome. Un objectif-solution, un output ou une envie sans mesure ne sont pas des outcomes : les reformuler, ou écrire `à fournir` (p. 54-71).
3. **Extraire les récits.** Un snapshot par entretien : épisode vécu, contournement observé, opportunité notée en besoin, citation exacte. Aucune citation inventée : sans matière, écrire `à recueillir` (p. 83-109).
4. **Construire l'arbre.** Une opportunité est un besoin, pas une solution ; elle est formulée dans les mots du client ; elle appartient à une seule branche ; ses frères sont indépendants ; un enfant est un sous-ensemble de son parent. Trois « oui » pour entrer : c'est un besoin, il est vu chez plus d'un client, le résoudre peut déplacer l'outcome (p. 110-137).
5. **Choisir une cible.** Une seule opportunité à la fois, un nœud feuille, comparé à ses sœurs avec les quatre facteurs — taille, marché, entreprise, client. Aucun score, aucune formule. Décision réversible et timeboxée (p. 138-151).
6. **Produire des solutions candidates.** Lister 15 à 20 idées avant d'évaluer, dont des catégories différentes et des analogies hors secteur ; filtrer celles qui ne résolvent pas la cible ; proposer **trois finalistes**, pas un, chacun avec un champion `à désigner`. Le vote par points et les champions appartiennent à l'équipe ; le passage de trois à un se fait par prototypes et tests, pas ici (p. 152-163).
7. **Nommer les hypothèses.** Cinq catégories : désirabilité, viabilité business, faisabilité, utilisabilité, éthique. Carte des hypothèses sur deux axes — preuve existante et importance. Ne garder que deux ou trois « leap of faith » (p. 164-191).
8. **Concevoir le plus petit test.** Une hypothèse à la fois, un comportement simulé, un seuil **en nombre de personnes fixé avant**, une durée d'un à deux jours (une semaine maximum), et ce que le résultat ne prouvera pas. Le test doit pouvoir échouer ; sinon le redessiner (p. 192-208).
9. **Écrire le dossier.** Créer `docs/discovery/00-index.md` s'il n'existe pas, puis `docs/discovery/NN-<slug>.md`, NN sur deux chiffres, slug en minuscules sans accents. Ne pas écraser un dossier existant : le signaler et s'arrêter.

## Régime de preuve

Le dossier porte toujours l'un des deux régimes :

| Régime | Sens | Conséquence |
|---|---|---|
| `entretiens fournis` | au moins un récit d'épisode vécu | les opportunités issues des récits peuvent être validées ; les autres restent des hypothèses |
| `aucun entretien fourni` | la matière est une idée, une feature ou une intuition | **arbre candidat** : aucun nœud n'est validé, la cible est provisoire, et la prochaine étape est un entretien |

Ne jamais présenter un arbre candidat comme un espace d'opportunités validé.

## Gabarit du dossier

```text
# Découverte NN — <titre court>

**Source** : <outcome fourni, fichiers lus, entretiens>
**Régime de preuve** : entretiens fournis | aucun entretien fourni — arbre candidat
**Statut** : hypothèses à ratifier par le PO

## Outcome poursuivi

| Point | Valeur |
|---|---|
| Échelle — ce qu'on mesure | |
| Mètre — comment on le mesure | |
| Référence — la situation aujourd'hui | |
| Contrainte — le minimum acceptable | |
| Cible — la valeur visée | |
| Business outcome relié | |
| Health metrics | |

Une valeur inconnue s'écrit `à fournir`, jamais un chiffre inventé.

## Récits et snapshots

| # | Rôle du client | Épisode daté | Contournement observé | Opportunité en besoin | Citation exacte |
|---|---|---|---|---|---|

Sans entretien : « Aucun récit fourni. Les opportunités ci-dessous sont des hypothèses. »

## Arbre d'opportunités

| Id | Opportunité — mots du client | Parent | Enfants | Vu chez | Pourquoi elle reste |
|---|---|---|---|---|---|

Indenter les enfants sous leur parent. Une opportunité qui sert deux branches est trop large : la découper par moment.

## Cible du cycle

| Point | Valeur |
|---|---|
| Set comparé — les sœurs | |
| Niveau — branche ou sous-branche | |
| Taille — clients et fréquence | |
| Marché — prérequis ou différenciateur | |
| Entreprise — alignement et forces | |
| Client — importance et satisfaction actuelle | |
| Cible proposée | |
| Raison — le facteur décisif | |
| Réversibilité — ce qui ferait changer d'avis | |
| Timebox | |

## Solutions candidates

### Idées — 15 à 20 avant d'évaluer

| # | Idée | Résout la cible ? | Écartée parce que |
|---|---|---|---|

### Trois finalistes

| # | Solution | Ce qu'elle change pour le client | Champion | Risque principal |
|---|---|---|---|---|

Les champions sont `à désigner` : l'agent ne nomme personne à la place de l'équipe.

## Hypothèses

| # | Hypothèse — formulée positivement | Catégorie | Preuve existante | Importance | Leap of faith ? |
|---|---|---|---|---|---|

## Plus petit test

| Point | Valeur |
|---|---|
| Hypothèse testée | |
| Méthode — moment simulé | |
| Participants — rôle et nombre | |
| Seuil de succès — en nombre, fixé avant | |
| Durée | |
| Résultat qui soutient | |
| Résultat qui contredit | |
| Ce que le test ne prouve pas | |

Puis, si un second test est prévu : une ligne par test, sans le détailler d'avance.

## À ratifier par le PO

Une ligne par décision que ce dossier ne prend pas : l'outcome et ses valeurs, la cible du cycle, les trois finalistes et leur champion, le seuil et la durée du test, le budget d'apprentissage.

## Questions ouvertes

Q1 — … Sans réponse inventée.

## Hors périmètre

Les besoins, acteurs ou solutions écartés, avec la raison.

## Prochaine étape

- Aucun entretien → `conducting-weekly-customer-interviews` avant de valider l'arbre.
- Test à lancer → le plus petit test ci-dessus.
- Hypothèse validée → `/impact-map` si la chaîne objectif → acteurs → impacts → livrables manque, puis `/backlog`.
```

## Format de réponse

Écris le dossier, puis rends exactement ceci :

### Fichier écrit

Le chemin, et `nouveau` ou `index mis à jour`.

### Régime de preuve

`entretiens fournis` ou `aucun entretien fourni — arbre candidat`, en une phrase.

### Outcome

Une phrase, avec les valeurs `à fournir` visibles.

### Cible proposée

L'opportunité cible, son parent, et le facteur décisif. Une phrase.

### Trois finalistes

| # | Solution | Champion |
|---|---|---|

### Hypothèse la plus risquée et plus petit test

L'hypothèse, la méthode, le seuil en nombre, la durée. Une ligne par point.

### À ratifier par le PO

Les décisions non prises, une par ligne.

### Questions ouvertes

Une question par ligne, préfixée `Q1`, `Q2`… Sans réponse inventée.

Termine par les compteurs : nombre d'opportunités, de finalistes, d'hypothèses, de questions.

## Règles

- **Un outcome mesurable, sinon `à fournir`.** Ne jamais inventer un chiffre, un seuil, un rôle ou une citation.
- **Une opportunité est un besoin.** Le test : existe-t-il plus d'une façon de la résoudre ? Sinon, c'est une solution déguisée.
- **Un régime de preuve explicite.** Sans entretien, l'arbre est candidat et aucun nœud n'est validé.
- **Une seule cible.** Comparer les sœurs, jamais juger une opportunité dans l'absolu ; aucun score pondéré ; timeboxer la décision.
- **Trois finalistes, pas un.** La quantité précède la qualité ; l'agent propose la liste, mais le vote et les champions appartiennent à l'équipe, et le passage de trois à un aux prototypes et aux tests.
- **Un seuil en nombre de personnes, fixé avant le test.** Jamais un pourcentage, jamais « une partie des utilisateurs ».
- **On teste un ensemble d'hypothèses, pas une idée.** Deux ou trois « leap of faith » suffisent pour un cycle.
- **Un test qui ne peut pas échouer ne teste rien.** Le redessiner ou l'écarter.
- **Ne pas confondre test d'hypothèse et test d'acceptation.** Le premier mesure un comportement humain avant de construire ; le second prouve qu'un code construit fait ce qui a été promis (`outside-in-tdd`). Aucun scénario d'acceptation ici.
- **Ne pas dériver vers la carte d'impact.** Les acteurs, impacts et livrables appartiennent à `/impact-map` ; ce dossier possède le besoin, la solution et le test.
- **Ne rien décider.** Le PO ratifie l'outcome, la cible, les finalistes, le seuil et le budget d'apprentissage.
- **N'écrire que dans `docs/discovery/`.** Ne rien coder, ne rien tester, ne modifier aucun autre fichier.

---

**Provenance** : outcome et négociation (Torres, p. 54-71), entretiens et snapshots (p. 83-109), arbre d'opportunités (p. 110-137), priorisation d'une cible (p. 138-151), génération et réduction des solutions (p. 152-163), hypothèses cachées et plus petit test (p. 164-208) — `docs/agent-kit/continuous-discovery/`. La frontière avec la carte d'impact vient de `impact-mapping` (Adzic, p. 16-29) ; la distinction entre test d'hypothèse et test d'acceptation vient de `testing-assumptions` et `outside-in-tdd`. Le format du dossier et la numérotation sont des conventions du kit, pas du livre.
