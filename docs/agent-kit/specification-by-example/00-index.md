# Specification by Example — carte de lecture

Référence de travail pour les agents qui **spécifient le comportement attendu avec des exemples exécutables, en collaboration** : dériver le scope des objectifs, trois amigos, Given-When-Then, spécification exécutable, living documentation.

**Source** : Gojko Adzic, *Specification by Example: How Successful Teams Deliver the Right Software*, Manning, 2011 (ISBN 978-1-617-29008-4). PDF de **295 pages** : **page imprimée = page du PDF − 23** (p. 1 = PDF 24) ; la matière liminaire est en chiffres romains (romain = PDF + 1).

**Tranche** : les chapitres **1 à 11** — le processus central (bénéfices, les sept patterns, living documentation, amorcer le changement, puis les sept patterns un à un). Les **études de cas** (ch. 12-17) et les *concluding thoughts* (ch. 18) sont exclus : ce sont des témoignages, pas des règles. Les chapitres exclus sont nommés plus bas.

## Carte des fichiers

| Fichier | Contenu | Pages imprimées |
|---|---|---|
| `01-getting-started.md` | Bénéfices, les sept patterns en survol, living documentation, amorcer le changement | 3-62 |
| `02-deriving-scope.md` | Dériver le scope des objectifs : pourquoi/who, valeur, outputs attendus, challenger la demande | 65-76 |
| `03-specifying-collaboratively.md` | Spécifier en collaboration : workshops, trois amigos, modèles, préparation | 77-94 |
| `04-illustrating-examples.md` | Illustrer par des exemples : précis, complets, réalistes, lisibles | 95-113 |
| `05-refining-automating.md` | Raffiner la spécification (Given-When-Then, langage métier) et automatiser sans changer la spec | 114-161 |
| `06-validating-evolving.md` | Valider fréquemment et faire évoluer la living documentation | 162-197 |

## Ce que le livre donne

- La distinction fondatrice : **« construire le produit correctement » ≠ « construire le bon produit »** (p. 3). Specification by Example comble le second, en complément des pratiques techniques (TDD, CI) qui assurent le premier.
- Les **sept patterns** du processus : dériver le scope des objectifs, spécifier en collaboration, illustrer par des exemples, raffiner, automatiser sans changer la spécification, valider fréquemment, faire évoluer la documentation (p. 19-24).
- L'identité **« tests = spécifications ; spécifications = tests »** (p. 23) : une spécification écrite en exemples concrets devient un test d'acceptation exécutable, et inversement.
- La **living documentation** comme artefact de premier ordre, aussi vital que le code (p. 30-35) — la réponse au « system archeology » (reverse-engineer la fonctionnalité depuis le code, p. 30).
- La **taxonomie des expériences de spécification** et des « quand » : grands workshops, trois amigos, pair-writing, exemples précis/complets/réalistes, Given-When-Then, automatisation « sous la peau », langage évolutif.

## Ce que le livre ne donne pas

- **Aucun outillage figé.** Concordion, FitNesse et Cucumber sont cités comme exemples (p. 21-22) ; le livre renvoie à `specificationbyexample.com` et à l'annexe pour les outils. Un agent qui automatise doit nommer l'outil de son langage (Cucumber, SpecFlow, behave, Gherkin…).
- **Pas de catalogue de patterns formalisé** : l'auteur assume de ne pas documenter « forces et changes » au sens d'Alexander, et renvoie les travaux futurs au groupe Agile Alliance (p. 17).
- **Les techniques émergentes de dérivation de scope** — feature injection, effect mapping, user story mapping — ne sont que citées comme pistes (p. 76), pas décrites.
- **Les études de cas ne sont pas des règles** : elles montrent que des équipes réelles en tirent profit, sans mécanique reproductible.

## Ce que le livre contredit ou nuance

- **« Le client a toujours raison »** : faux. Les business users présentent des **solutions**, pas des problèmes ; accepter leur scope tel quel, c'est leur demander d'être architectes logiciels (p. 19, 66).
- **La documentation n'a pas disparu en agile** : elle a changé de nature. Ce n'est pas « pas de documentation », c'est « de la documentation liée au code réel, exécutable » (Brissette, p. 33).
- **Le test de régression n'est pas le principal bénéfice** : l'efficacité de détection de défauts de la régression n'est que de 23 % (Capers Jones, cité p. 29) ; le bénéfice durable est la documentation.

## Chapitres exclus de la tranche

| Chapitre | Pourquoi exclu |
|---|---|
| 12-17 | Études de cas (uSwitch, RainStor, Iowa Student Loan, Sabre, ePlan, Songkick) : témoignages, pas de règles reproductibles. |
| 18 | *Concluding thoughts* : récapitulatif des leçons, déjà couvert par les chapitres 1-11. |
