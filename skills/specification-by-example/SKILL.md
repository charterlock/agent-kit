---
name: specification-by-example
description: Specification by Example et BDD — exemples exécutables, trois amigos, Given-When-Then, living documentation. Quand une exigence arrive comme une solution ou une spec se lit de plusieurs façons.
---

# Specification by Example — Gojko Adzic

Référence complète : `docs/agent-kit/specification-by-example/` (`01-getting-started.md` pour les bénéfices et la living documentation, `02-deriving-scope.md` pour le pattern 1, `03-specifying-collaboratively.md` pour le pattern 2, `04-illustrating-examples.md` pour le pattern 3, `05-refining-automating.md` pour les patterns 4-5, `06-validating-evolving.md` pour les patterns 6-7). Page imprimée = page du PDF − 23.

**Périmètre** : ce skill possède la question « **comment spécifier le comportement attendu avec des exemples exécutables, en collaboration ?** » — le processus de spécification (sept patterns) et son artefact (la living documentation). Il ne possède ni le test d'acceptation comme définition de « fini » dans la boucle TDD (`outside-in-tdd`), ni la découpe de la story (`user-stories`, `story-slicing`), ni la carte but→acteurs→livrables (`impact-mapping`).

**Postulat de lecture** : une exigence écrite en prose est ambiguë ; une spec écrite en exemples concrets et automatisée sans traduction devient un test d'acceptation exécutable et de la documentation fiable (p. 20-23). La collaboration (business + dev + test) est la condition non négociable : une spec écrite seul, même exemplaire, est garantie coûteuse à maintenir (p. 77-78).

## 1. Les règles dures

1. **Construire correctement ≠ construire le bon produit.** Les pratiques techniques (TDD, CI) assurent le premier ; Specification by Example assure le second (p. 3). Les deux sont requis.
2. **Une exigence est souvent une solution, pas un problème.** Le business user n'est pas concepteur logiciel (p. 19) ; confier le scope au client, c'est lui demander de designer le logiciel. Remonter au pourquoi et au qui avant d'accepter (p. 68).
3. **Tests = spécifications ; spécifications = tests.** Une spec écrite en exemples très concrets sert de test ; automatisée sans traduction, elle devient un test d'acceptation exécutable. Une seule source de vérité (p. 21-23).
4. **Pas de collaboration, pas de Specification by Example.** Des specs écrites en isolation (par les devs ou les testeurs) garantissent des tests coûteux à maintenir (p. 77-78). Le business, le dev et le test sont présents au moment où la spec se définit.
5. **Les exemples sont la cible et le critère de fin.** Si le système marche pour tous les exemples clés, il satisfait la spec convenue (p. 20). Un exemple à réponse oui/non ne vérifie rien (p. 96).
6. **Ne pas répliquer la logique métier dans la couche de test**, ni vérifier la logique métier à travers l'UI (p. 147, 149). Automatiser sous la peau de l'application, le long des frontières.
7. **La living documentation est un artefact de livraison**, aussi vital que le code (p. 35). Elle va en version control, reste en langage métier, et sa clarté n'est pas de la dette technique.
8. **Attendre les événements, pas le temps écoulé** (p. 170). Les `sleep` fixes produisent des tests instables.
9. **Une US du kit reste la spec canonique.** Quand le scénario arrive avec un identifiant `S<n>` (US de `docs/us/`), le test le *projette* : son nom porte `S<n>`, il reprend les valeurs concrètes, et le scénario n'est ni reformulé, ni renuméroté, ni complété. Un changement de comportement passe par le PO. Contrat : `docs/agent-kit/scenarios-executables.md`.

## 2. Arbre de décision — par où commencer ?

```
On me donne une exigence. Qu'en faire ?
├─ Est-ce une solution déguisée ? ............. oui → remonter au problème (pourquoi / pour qui, p. 68)
│   ├─ pas de contrôle du scope ............... demander « comment ce serait utile » (p. 73)
│   └─ contrôle du scope ..................... dériver le scope des objectifs (p. 67-75)
├─ Le scope est fixé, il faut spécifier ...... qui doit être dans la pièce ?
│   ├─ démarrage / gros domaine ............... grand workshop toutes équipes (p. 79)
│   └─ clarifications fréquentes .............. « Three Amigos » : business + dev + testeur (p. 79-81)
├─ La spec est en prose ....................... l'illustrer par des exemples concrets, pas d'oui/non (p. 95-106)
├─ La spec est en exemples bruts .............. la raffiner : Given-When-Then, langage métier, self-explanatory (p. 119-135)
├─ La spec est raffinée ....................... l'automatiser sans la changer (p. 136-160)
├─ La spec est automatisée .................... la valider fréquemment, gérer les tests en échec (p. 162-181)
└─ Les specs s'accumulent ..................... les organiser en living documentation, faire évoluer le langage (p. 183-197)
```

**La question de sortie** : « cet exemple, est-il lisible par un business user, exécutable par un dev, et maintenable par un testeur ? » Si l'un des trois dit non, la spec n'est pas finie.

## 3. Le processus (les sept patterns, p. 19-24)

1. **Dériver le scope des objectifs** — partir du but business, pas de la solution suggérée.
2. **Spécifier en collaboration** — business, dev et test ensemble.
3. **Illustrer par des exemples** — précis, complets, réalistes, lisibles.
4. **Raffiner la spec** — ce que fait le logiciel, pas comment ; Given-When-Then (Given contexte, When action, Then résultat observable).
5. **Automatiser sans changer la spec** — pas de traduction, une seule source de vérité.
6. **Valider fréquemment** — la spec reste synchrone avec le code.
7. **Faire évoluer la documentation** — organiser, nommer en personas, écouter la doc.

Ces étapes ne s'enchaînent pas d'un coup : elles sont **just-in-time**, au début de l'itération ou du milestone concerné (p. 18).

## 4. Signaux d'alerte

| Signal observé | Diagnostic | Action |
|---|---|---|
| L'exigence décrit des clics et des champs | une solution UI, pas un comportement (p. 20) | demander pourquoi, puis reformuler en comportement |
| La spec contient des réponses oui/non | un exemple qui ne vérifie rien (p. 96) | remplacer par un exemple concret avec donnée d'entrée et sortie attendue |
| Les devs ne peuvent pas automatiser les tables des testeurs | specs écrites en isolation (p. 78) | passer aux trois amigos, pairer dev + testeur |
| La couche de test réimplémente la logique métier | duplication, specs couplées au code (p. 147) | automatiser sous la peau, ne garder qu'une source de vérité |
| Des `sleep` dans les specs | attente du temps au lieu d'événements (p. 170) | attendre l'événement, rendre l'async optionnel |
| Des tests désactivés sur place | suite qui pourrit sans trace (p. 181) | pack de régressions connues + contrôle des désactivations |
| Des specs en jargon technique | la doc n'est plus lisible par le business (p. 132) | baser le langage sur des personas, évoluer le langage |

## 5. Checklist de revue

- [ ] Le scope a été dérivé d'un objectif business, pas accepté comme une solution.
- [ ] Le pourquoi et le qui sont établis pour chaque exigence.
- [ ] La spec a été produite en collaboration (business + dev + test), pas en isolation.
- [ ] Les exemples sont concrets (données réelles, pas d'oui/non, pas de classes abstraites).
- [ ] La spec est raffinée : comportement, pas design ; Given-When-Then ; langage métier.
- [ ] L'automatisation n'a pas changé la spec (pas de traduction, pas de réplication de logique).
- [ ] La validation est fréquente, avec gestion des tests en échec.
- [ ] La living documentation est organisée, versionnée, et son langage est évolutif.

## 6. Ce que le skill refuse

| Demande | Réponse |
|---|---|
| « Le client a dit ça, on implémente » | Refuser : une exigence est une solution à remonter au problème (p. 19, 66) ; demander pourquoi/pour qui. |
| « J'écris la spec, puis je la passe aux devs » | Refuser : une spec écrite seul est garantie coûteuse à maintenir (p. 77-78) ; collaboration obligatoire. |
| « Le test dit juste “ça marche” » | Refuser : un exemple à réponse oui/non ne vérifie rien (p. 96) ; exiger entrée concrète → sortie attendue. |
| « Je copie la logique métier dans le test » | Refuser : répliquer la logique, c'est deux sources de vérité (p. 147) ; automatiser sous la peau. |
| « Je valide la logique en cliquant dans l'UI » | Refuser : la logique métier ne se vérifie pas à travers l'UI (p. 149) ; l'UI ne vérifie que la fonctionnalité UI. |
| « On documentera plus tard, une fois le code fini » | Refuser : la living documentation est un artefact de livraison, produit au fil de l'eau (p. 35), pas un post-traitement. |
| « Je reformule le scénario `S1` en l'automatisant » | Refuser : la US reste la spec ; le test la projette sous le même `S<n>`, sans la réécrire (`docs/agent-kit/scenarios-executables.md`). |
| « Je remplace le test d'acceptation par ces specs » | Refuser : la spec exécutable est le *quoi* ; le test d'acceptation comme définition de « fini » en TDD est ailleurs (`outside-in-tdd`). |

## 7. Format de réponse

Quand tu appliques ce skill, montre :

*Si le scénario arrive déjà avec son `S<n>` (règle 9), saute les points 1 et 4 : montre le test, la commande qui le prouve, et ce que tu n'as pas changé.*

1. **L'exigence** reformulée en objectif → problème → comportement, ou le refus motivé.
2. **Le modèle de collaboration** choisi (workshop, trois amigos, pair-writing) et pourquoi.
3. **Les exemples clés** avec leurs données concrètes d'entrée et de sortie attendue.
4. **La spec raffinée** (Given-When-Then, langage métier), distincte de tout design logiciel.
5. **La stratégie d'automatisation** (frontière du système, sous la peau, sans répliquer la logique).
6. **La place dans la living documentation** : comment la spec sera organisée, versionnée, et comment son langage évolue.

## 8. Limites à énoncer, jamais à masquer

| Limite | Conséquence pratique |
|---|---|
| **Pas d'outil figé** | Concordion, FitNesse et Cucumber sont des exemples (p. 21-22) ; l'outil se nomme par langage (Cucumber, SpecFlow, behave…). |
| **Pas de catalogue de patterns formalisé** | Les sept patterns ne sont pas documentés au sens d'Alexander (p. 17) ; pas de forces/changes à citer. |
| **La dérivation de scope émergente est hors du livre** | Feature injection, effect mapping, story mapping sont cités (p. 76), pas décrits. |
| **Modèle moins adapté à l'UI** | Le modèle documentation-centric vaut pour les processus métier complexes ; un projet centré UI en tirera moins (p. 35). |
| **Pas de preuve de l'efficacité anti-régression** | La régression ne détecte que 23 % des défauts (Capers Jones, p. 29) ; le bénéfice est la documentation, pas le filet. |
