---
name: agent-harness
description: Harnais d'agent — graphe d'orchestration, portes exécutables, arrêts observables, boucles bornées. Quand un agent s'arrête de lui-même ou qu'on ne sait pas si une étape a réussi.
---

# Le harnais — un graphe, pas une boucle

Référence complète : `docs/agent-kit/resilience/` (`03-stability-patterns.md` pour les mécanismes de borne), `docs/agent-kit/goos/` (`02-walking-skeleton.md` pour le critère de fin), `docs/agent-kit/specification-by-example/` (`05-refining-automating.md` pour la spec exécutable), `docs/agent-kit/software-testing/` (`01-ripr-model.md` pour la sensibilité d'une porte) et `docs/agent-kit/clean-architecture/` (`06-clean-architecture.md` pour le Humble Object). Les pages citées sont celles des digests du kit.

**Périmètre** : ce skill possède **qui décide du tour suivant, et ce qui prouve qu'un tour est fini**. Il ne possède ni le test lui-même (`outside-in-tdd`, `tdd-by-example`), ni la spec exécutable (`specification-by-example`), ni les mécanismes de défaillance d'un système (`resilience`), ni la frontière entre testable et non-testable (`clean-architecture`).

**Postulat de lecture** : un modèle n'est pas l'oracle de son propre travail. « Things will break » (Release It!, p. 45) : un harnais ne rend pas l'agent déterministe, il rend **la sortie vérifiable**.

## 1. Règles dures

1. **Un modèle n'est pas l'oracle de son propre travail.** Chaque sortie est vérifiée par du code — test, lint, build, schéma — ou par un humain nommé. Jamais par le modèle qui l'a produite.
2. **Tout nœud a une porte.** Un `check` exécutable, ou un champ `sees` qui dit ce que l'humain regarde. Un nœud sans porte est un prompt déguisé.
3. **Tout arrêt est un événement observable.** `pytest` vert, PR fusionnée, fichier écrit, `human:PO` a signé. « Le modèle estime que c'est fini » n'est pas un arrêt.
4. **Une question ouverte suspend, elle ne se tranche pas.** La suspension nomme la question et son décideur. L'agent ne répond pas à sa propre question.
5. **Toute boucle est bornée.** Un `max` déclaré, et une porte qui peut échouer. Sans borne, ce n'est pas une boucle, c'est une fuite.
6. **Deux échecs identiques arrêtent la boucle.** Répéter la même tentative n'apprend rien : suspendre ou sortir. Pas de réessai immédiat (Release It!, p. 113).
7. **Le cap est fourni, pas déduit.** Le *pourquoi* appartient à l'humain ; l'agent déduit le *quoi*. Si le cap manque, suspendre — ne pas l'inventer.
8. **Un nœud fait une chose vérifiable.** Si la porte ne peut pas nommer ce qu'elle vérifie, le nœud est trop gros.
9. **La porte est elle-même éprouvée.** Une porte qui passe toujours ne vérifie rien (Ammann & Offutt, p. 50 : une défaillance doit être atteinte, infectée, propagée et **révélée**).
10. **Le graphe est une proposition, pas une décision.** Il se valide avant d'être déroulé, comme une carte d'impact ou un backlog.
11. **Un nœud de code passe par `tdd-microcycle@1`, un comportement par appel** : `red` (un test rouge pour la bonne raison, prod inchangée), `green` (plus petit code), `refactor` (suite verte, tests inchangés). Un nœud `red` qui écrit tous les tests puis un `implement` est du test-first par lot, pas du TDD : le refuser.
12. **Une porte déjà verte à l'entrée ne peut pas prouver le nœud.** Un correctif de comportement entre par un test rouge sur le code d'avant ; un correctif de structure entre par un refactoring sous filet. Sinon le `check` ne distingue pas « corrigé » de « rien fait ».

## 2. Intention et méta-intention

| | Méta-intention | Intention |
|---|---|---|
| Question | pourquoi, pour qui, à quel prix | quoi faire, dans quel ordre, avec quelle règle |
| Propriétaire | l'humain, seul | déductible par l'agent |
| Forme | cap, contrainte, compromis accepté | nœuds, arêtes, portes, bornes |
| Erreur si l'agent s'en mêle | il invente un but et le poursuit | il oublie un cas et le découvre trop tard |

L'agent ne reçoit pas une liste de tâches : il reçoit un cap et rend un graphe. C'est la différence entre exécuter et orchestrer.

## 3. Boucle ou graphe

| | Prompt | `/loop` | Harnais |
|---|---|---|---|
| qui choisit le tour suivant | l'humain | le modèle | le code |
| qui vérifie | l'humain | le modèle | une porte |
| ce qui arrête | l'humain | le modèle croit avoir fini | un événement |
| ce qui borne | rien | rien | `max` + disjoncteur |
| ce qui survit à la session | rien | l'intention | le graphe |

Un graphe n'est pas une boucle qui tourne : c'est un ensemble de nœuds dont les arêtes dépendent d'un **résultat**. Il peut ne jamais repasser par le même chemin deux fois.

## 4. Le format

Un graphe s'écrit dans un bloc ```` ```graph ````. Le kit le vérifie avec `scripts/graph_check.py`, livré dans le **dépôt du kit** et non dans l'overlay installé : chez l'utilisateur, la checklist de la section 8 s'applique à la main. Le vérificateur n'exécute rien : il refuse une forme incapable de s'arrêter pour une bonne raison.

```graph
graph: fix-billing-bug
cap: corriger un bug de facturation sans casser le reste
start: reproduce

node reproduce
  does: écrire le test qui échoue et reproduit le bug
  check: `pytest tests/billing -k regression`
  gate: auto
  max: 3
  pass: fix
  fail: suspend:no-repro

node fix
  does: écrire le correctif le plus petit qui fait passer le test
  agent: true
  max_cost: 0.50
  max_tokens: 40000
  max_time: 180
  check: `pytest tests/billing`
  gate: auto
  max: 5
  pass: review
  fail: fix

node review
  does: relire le diff et les tests
  review: code
  grid: clean-code
  check: none
  gate: human:dev
  sees: le diff, le test de régression et sa raison
  pass: stop:merged
  fail: fix

stop merged
  event: `pytest tests/billing` passe et human:dev a approuvé

suspend no-repro
  asks: le bug se reproduit-il dans un environnement de test ?
  owner: dev
  resume: reproduce
```

| Champ | Rôle | Refusé si |
|---|---|---|
| `cap` | le pourquoi, porté par l'humain | absent ou vide |
| `node` | une étape qui produit un résultat vérifiable | — |
| `check` | la commande qui prouve le résultat | `gate: auto` sans commande backtickée |
| `sees` | ce que l'humain inspecte | `gate: human:rôle` sans `sees` |
| `gate` | qui décide de continuer : `auto` ou `human:rôle` | valeur inconnue |
| `agent` | `true` : un agent exécute le `does` avant que la porte ne soit évaluée | autre valeur que `true` ; interdit sur un nœud d'appel |
| `review` | revue de code outillée avant la gate : seule valeur MVP `code` (rapport, jamais approbation) | valeur inconnue ; avec `agent: true` ; nœud d'appel |
| `grid` | grille de revue, slug minuscule (`clean-code`…) ; requise avec `review` | absent avec `review` ; sans `review` ; pas un slug minuscule ; nœud d'appel |
| `max_cost` / `max_tokens` / `max_time` | plafonds d'usage d'un agent : coût en USD, tokens (entrée, sortie, raisonnement, cache) et temps en secondes ; déclarables sur un nœud ou dans l'en-tête (budget du run) | valeur non strictement positive ; budget sur un nœud d'appel |
| `max` | la borne d'itérations | boucle sans `max` |
| `pass` / `fail` | l'arête selon le résultat | cible inexistante |
| `stop.event` | l'événement d'arrêt | jugement au lieu d'une commande ou d'un `human:` |
| `suspend.asks` | la question ouverte | pas une question, ou pas de `owner` |

## 4 bis. Composer : embed ou call

Un graphe peut appeler un sous-graphe versionné. Comme en BPMN, un **embedded subprocess** partage la portée du parent ; un **call activity** crée une instance séparée, avec son état, sa version et ses portes.

| Le sous-graphe… | Forme |
|---|---|
| a son propre cycle de vie, sa propre suspension, sa propre version | **call** (`uses: nom@version`) |
| est une simple abréviation de contrôle, sans état propre | embed, ou pas de nœud |
| est réutilisé par plusieurs graphes | **call versionné** |
| n'a aucune porte exécutable propre | refuser |

Le contrat d'appel :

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

1. `uses` est de la forme `nom@version` ; le registre `docs/agent-kit/graphs/` résout la version.
2. `with` fournit toutes les entrées déclarées par le sous-graphe, et rien d'autre.
3. `out` lie les sorties ; il est requis dès que le sous-graphe en déclare.
4. Le nœud d'appel n'a **ni `check`, ni `gate`, ni `sees`** : la porte est celle du sous-graphe. Deux portes peuvent se contredire.
5. Le sous-graphe a **exactement un `stop`**, **au moins une porte exécutable** et une `version`.
6. `max-depth` borne la profondeur ; un cycle d'appels est refusé.
7. L'hôte préfixe les suspensions de l'enfant (`s3.test-design`), mappe son échec sur `fail` et conserve son histoire comme preuve.

Le call ne rend pas le sous-graphe plus honnête ; le rejeu du test sur le code d'avant le correctif reste la preuve externe.

## 5. Les six portes

1. **La vérification exécutable** — `check`. Elle répond oui ou non par son code de sortie.
2. **L'événement d'arrêt** — `stop.event`. Il est observable de l'extérieur du modèle.
3. **La suspension** — `suspend`. Une question ouverte arrête la chaîne au lieu de la laisser deviner.
4. **La borne** — `max`. Une boucle déclare combien de fois elle peut réessayer.
5. **Le disjoncteur** — deux échecs identiques coupent la boucle et remontent (Release It!, p. 115-118).
6. **Le cap** — sans lui, le graphe est une machine à produire du travail, pas de la valeur.

Une septième propriété les tient ensemble : **aucune arête ne dépend du jugement du modèle**. Le modèle remplit un nœud ; il ne décide pas s'il est réussi.

## 6. Arbre de décision

```
Ce travail est-il fini ?
├─ une commande peut le prouver .............. check: `…`, gate: auto
├─ seul un humain peut le juger .............. gate: human:rôle + sees
└─ personne ne peut le juger maintenant ...... suspend: la question ouverte

Un nœud échoue :
├─ première fois .............................. revenir au nœud amont, borne déclarée
├─ même échec, même raison .................... suspendre, ou stop: échec
└─ échec d'infrastructure ..................... disjoncteur : arrêter la chaîne

La demande :
├─ « laisse l'agent décider quand c'est fini » ... refuser : ce n'est pas un arrêt
├─ « boucle jusqu'à ce que ça marche » .......... refuser : sans borne, c'est une boucle ouverte
└─ « pas besoin de porte, c'est évident » ....... refuser : la porte est le test
```

## 7. Signaux d'alerte

| Signal observé | Diagnostic | Action |
|---|---|---|
| Un nœud sans `check` ni `sees` | c'est un prompt dans un graphe | ajouter la porte, ou supprimer le nœud |
| `gate: auto` avec `check: none` | le modèle est sa propre porte | remplacer par une commande |
| `stop` dont l'événement est « c'est fini » | arrêt par jugement | nommer la commande ou le `human:` |
| Une boucle sans `max` | boucle ouverte | déclarer la borne, ou sortir |
| Un réessai immédiat après échec | amplification, aucun apprentissage (p. 113) | borne + disjoncteur |
| Une suspension qui se répond à elle-même | la décision a été prise par l'agent | nommer `owner` et attendre |
| Un nœud « faire toute la feature » | porte incapable de nommer ce qu'elle vérifie | découper |
| Un cap absent ou reformulé par l'agent | méta-intention usurpée | suspendre |
| Une porte qui n'a jamais échoué | elle ne prouve rien | la dégrader volontairement, vérifier qu'elle rougit |
| Une porte verte avant et après le nœud | elle ne prouve pas le nœud | exiger un rouge à l'entrée, ou une porte qui échoue avant le correctif |

## 8. Checklist de revue

- [ ] Le cap est écrit, et il vient de l'humain.
- [ ] Chaque nœud a un `check` exécutable ou un `sees` humain.
- [ ] Chaque `gate: auto` porte une commande backtickée.
- [ ] Chaque `gate: human:` nomme un rôle et ce qu'il regarde.
- [ ] Chaque arrêt est un événement observable, pas une appréciation.
- [ ] Chaque question ouverte a une suspension, un `owner` et un `resume`.
- [ ] Chaque boucle a un `max` et une porte qui peut échouer.
- [ ] Un nœud qui produit du code appelle `tdd-microcycle@1` un comportement par appel, avec un rouge pour la bonne raison — pas un nœud `red` fourre-tout.
- [ ] Une arête `fail` ne renvoie pas vers un nœud dont la porte est déjà verte à l'entrée.
- [ ] Un sous-graphe appelé est versionné, avec un seul arrêt et au moins une porte exécutable.
- [ ] Un nœud d'appel ne porte ni `check`, ni `gate`, ni `sees`, ni `review`/`grid` ; ses entrées et sorties sont liées.
- [ ] Un nœud de revue porte `review: code`, un `grid` en slug minuscule et une gate `human:rôle` ; son rapport n'est pas une approbation.
- [ ] Deux échecs identiques ont une sortie prévue.
- [ ] Aucune arête ne dépend d'une auto-évaluation.
- [ ] Le graphe passe `python3 scripts/graph_check.py` (dépôt du kit), ou chaque item ci-dessus est vérifié à la main.

## 9. Refus explicites

| Demande | Réponse |
|---|---|
| « L'agent s'arrête quand il a fini » | Refuser : « fini » doit être un événement. Nommer la commande ou l'humain qui le constate. |
| « Boucle jusqu'à ce que ça marche » | Refuser : sans `max` ni disjoncteur, c'est une boucle ouverte. |
| « Pas de test, on verra en recette » | Refuser : la porte est le test. Sans porte, le harnais n'existe pas. |
| « On écrira le test après, il suffit qu'il passe » | Refuser : un test écrit après le code ne prouve pas que le code fait ce qu'il faut. La porte précède ce qu'elle vérifie. |
| « Écris tous les tests d'abord, on implémentera après » | Refuser comme TDD : c'est du test-first par lot. Découper en appels `tdd-microcycle@1`, un comportement à la fois. |
| « Corrige les findings, la suite est déjà verte » | Refuser : un test qui n'a jamais échoué ne prouve pas le correctif. Rouge d'abord pour un comportement, refactoring sous filet pour une structure. |
| « Le modèle peut vérifier son propre travail » | Refuser : il produirait le même jugement que sa production. Une porte est extérieure. |
| « Fais-moi un graphe pour tout le projet » | Refuser : un graphe par cap, pas un graphe pour l'entreprise. |
| « Ajoute un nœud qui décide si l'étape est bonne » | Refuser : c'est une auto-évaluation avec un nom de nœud. |
| « Copie le sous-graphe dans le parent » | Refuser : un sous-graphe réutilisable est un call versionné, pas une copie. |
| « Appelle un sous-graphe sans version » | Refuser : `uses` exige `nom@version` ; sinon le parent change sous ses pieds. |
| « Ajoute une porte sur le nœud d'appel » | Refuser : la porte est celle du sous-graphe ; deux portes peuvent se contredire. |
| « On suspendra plus tard » | Refuser : une question ouverte non suspendue sera tranchée par défaut, par l'agent. |
| « Le cap, tu peux le déduire du code » | Refuser : le code dit le quoi, pas le pourquoi. Suspendre. |

## 10. Format de réponse

1. **Le cap** — reformulé en une phrase, avec sa provenance (qui l'a donné).
2. **Le graphe** — un bloc ```` ```graph ```` complet, conforme à la checklist de la section 8.
3. **Les portes** — une ligne par nœud : ce qui le vérifie, et qui décide de continuer. Pour un nœud d'appel, la porte est celle du sous-graphe.
4. **La composition** — les sous-graphes appelés (`nom@version`), les entrées fournies, les sorties liées ; « aucun » si le graphe est plat.
5. **Ce qui reste ouvert** — les suspensions, avec leur question et leur décideur.
6. **Ce que le graphe ne prouve pas** — la ou les propriétés qu'aucune porte ne couvre.
