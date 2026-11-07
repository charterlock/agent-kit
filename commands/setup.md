---
description: Prépare un projet à tdd-pair — détecte la commande de test, le dossier des tests et les couches, écrit le bloc ## Exécution de docs/us/00-index.md et une déclaration de frontières candidate. Détecte, n'invente rien, ne lance rien.
---

Périmètre : $ARGUMENTS

Le périmètre est la racine du code à préparer (le dépôt, ou un paquet d'un monorepo). S'il est vide, prends la racine du projet ; si elle contient plusieurs suites de tests sans lien évident, pose **une** question pour choisir le paquet, puis arrête-toi.

Tu fais une seule chose : que `tdd-pair`, `design-gate` et `/verify-us` trouvent ce qu'ils cherchent, au lieu de le demander au premier pas. Tu **détectes**, tu ne **choisis** pas : ni framework, ni outil de frontière, ni couche. Tu ne lances ni les tests ni le système, et tu n'installes rien.

Charge `clean-architecture` seulement pour la déclaration de frontières. Les gabarits viennent de `docs/agent-kit/scenarios-executables.md` (§3, bloc `## Exécution`) et de `docs/agent-kit/boundaries.md` (§2, déclaration) : tu les remplis, tu n'y ajoutes aucune règle.

## Étapes

1. **Lire l'existant.** `docs/us/00-index.md` et `docs/architecture/boundaries.md`, s'ils existent. Un champ déjà rempli ne se réécrit jamais ; un fichier existant ne s'écrase jamais : tu ne complètes que les champs vides ou en placeholder, et tu le dis.
2. **Détecter la convention d'exécution.** Manifestes et configuration du projet (`package.json`, `pyproject.toml`, `pytest.ini`, `tox.ini`, `Makefile`, `go.mod`, `pom.xml`, `build.gradle`, `Cargo.toml`, `composer.json`, `*.csproj`…) : commande de test, dossier des tests, présence d'un runner de features (`behave`, `cucumber`, `pytest-bdd`, `SpecFlow`). Chaque valeur trouvée porte sa source `fichier:ligne`. Rien de trouvé : `à fournir`.
3. **Détecter les candidats de frontière.** Dossiers de code dont le nom évoque une couche (`domain`, `application`, `ports`, `adapters`, `infrastructure`…), outil de frontière déjà configuré (`.importlinter`, `.dependency-cruiser.js`, `deptrac.yaml`, `.go-arch-lint.yml`, règles ArchUnit, NetArchTest), dossier de tests du cœur distinct des autres. Un nom de dossier est une **hypothèse**, pas une preuve de couche.
4. **Poser les questions bloquantes en un seul appel** à l'outil `question`, seulement pour ce qui manque et empêche d'écrire : la suite à retenir s'il y en a plusieurs, la commande de test si aucune n'a été trouvée. Jamais une question dont la réponse est dans un fichier.
5. **Écrire** les deux fichiers (gabarits ci-dessous), sous les règles de l'étape 1.
6. **Rendre le rapport.**

## Gabarit — bloc d'exécution

Dans `docs/us/00-index.md`. Si l'index n'existe pas, crée-le avec un titre `# Index des US`, une ligne disant que `/backlog` ajoutera le tableau des US autour de ce bloc, puis le bloc. Si l'index existe sans le bloc, ajoute-le à la fin.

```text
## Exécution

| Champ | Valeur |
|---|---|
| Commande de test | `<commande>` ou `à fournir` |
| Dossier des tests | `<chemin>` ou `à fournir` |
| Liaison par défaut | `test-nommé` |
| Dossier des features | `<chemin>` (seulement si un runner de features est déjà configuré) |
| Runner des features | `<commande>` (idem) |
| Filtre par scénario | `<gabarit>` si le runner est identifié et que son filtre figure dans `scenarios-executables.md`, sinon `à fournir` |
```

`test-nommé` est la liaison par défaut du kit ; `gherkin` n'est écrit que si un runner de features est déjà configuré, avec la source citée.

**Les cellules ne contiennent que la valeur nue** (la commande ou le chemin, rien d'autre) : `/verify-us` les lit telles quelles. Les sources vont dans une liste `**Sources** :` placée sous le tableau, une ligne par champ : `- Commande de test : pyproject.toml:6`.

## Gabarit — déclaration de frontières

Dans `docs/architecture/boundaries.md`. **Ne l'écris que si au moins une couche candidate ou un outil de frontière a été détecté.** Sinon, ne crée aucun fichier : un squelette vide donne l'illusion d'une déclaration.

```text
# Frontières — déclaration

**Statut** : candidat — détecté par /setup le <date>, à valider par le dev ou l'architecte.

## Couches

| Couche | Chemins | Possède | Ne peut pas importer |
|---|---|---|---|

## Ports

| Port | Propriétaire | Adaptateurs | Preuve |
|---|---|---|---|

## Commandes

| Champ | Valeur |
|---|---|
| Commande de frontière | `<commande>` ou `à fournir` |
| Commande du cœur | `<commande>` ou `à fournir` |
| Baseline | à capturer par `tdd-pair` (étape 0) |
```

Même règle que pour l'index : les cellules de « Commandes » restent nues, et une liste `**Sources** :` sous les tableaux porte les `fichier:ligne` (couches, ports, commandes). Dans « Possède » et « Preuve », un `fichier:ligne` est admis : ce sont des cellules pour humains.

- **Couches** : une ligne par dossier candidat, ses chemins, ce qu'il semble posséder. « Ne peut pas importer » applique la Dependency Rule de `clean-architecture` à ces seules couches : l'intérieur n'importe pas l'extérieur. Les noms du framework et de l'ORM du projet restent `à fournir` s'ils ne sont pas lisibles dans un manifeste.
- **Ports** : seulement ceux que le code déclare comme interfaces dans une couche interne ; sinon une ligne `aucun port détecté`.
- **Commande de frontière** : celle de l'outil détecté, sinon `à fournir`. Sans commande, la porte `design-gate` rend `NON PROUVÉ`, jamais `CONFORME`.
- **Baseline** : jamais capturée ici. Elle exige de lancer les commandes ; elle appartient à `tdd-pair`, avant le premier rouge.

## Format de réponse

Rends exactement ceci :

### Fichiers

| Fichier | Action | Pourquoi |
|---|---|---|

`Action` vaut `créé`, `complété`, `inchangé` ou `non écrit`.

### Détecté

| Champ | Valeur | Source (fichier:ligne) |
|---|---|---|

### À fournir

Un champ par ligne, avec la raison. `Aucun` si tout est rempli.

### Prochaine étape

- Des champs `à fournir` → le dev les renseigne, puis relancer `/setup`.
- Déclaration de frontières `candidat` → le dev ou l'architecte la relit et tranche les couches avant que `tdd-pair` franchisse une frontière ; en cas de doute sur une couche, `domain-modeler`.
- Aucune couche ni outil détecté → rien n'est écrit ; si la structure du code est en question, `/survey`.
- Projet prêt → `/backlog <feature>`, `/refine-us <US>` si la US existe, ou `tdd-pair` pour un bug (parcours 4).

Termine par les compteurs : champs détectés, champs à fournir, fichiers écrits.

## Règles

- **Détecter, ne pas choisir.** Jamais un framework, un outil de frontière ou une couche qui n'est pas lisible dans le projet.
- **Une source par valeur.** Une valeur sans `fichier:ligne` s'écrit `à fournir`. La source se cite dans la liste `**Sources** :` et dans le rapport, jamais dans une cellule lue par une autre commande.
- **Ne rien écraser, ne rien réécrire.** Un champ rempli, même par erreur, reste intact : le signaler dans le rapport.
- **Un nom de dossier n'est pas une couche.** Les couches détectées sont des hypothèses, marquées `candidat` ; leur validation appartient au dev ou à l'architecte, jamais à cette commande.
- **Ne lance ni les tests ni la commande de frontière** et n'installe aucun outil. La baseline n'est pas écrite ici.
- **Ne touche ni aux US, ni au code, ni aux tests.** N'écris que dans `docs/us/00-index.md` et `docs/architecture/boundaries.md`.
- **Relancer ne change rien** si tous les champs sont déjà remplis : le dire (`inchangé`) plutôt que réécrire.
- Une seule question groupée, jamais une par champ.

---

**Provenance** : la commande n'ajoute aucune règle. Le bloc `## Exécution` vient de `docs/agent-kit/scenarios-executables.md` (§3), la déclaration en trois tableaux de `docs/agent-kit/boundaries.md` (§2) ; la Dependency Rule vient de `clean-architecture`. L'existence même de `/setup`, le statut `candidat` et la règle « ne l'écrire que si une couche ou un outil est détecté » sont des **conventions du kit**, sans source livresque.
