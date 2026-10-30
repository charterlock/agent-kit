---
name: testing-assumptions
description: Identifier et tester les hypothèses derrière une solution — cinq catégories (désirabilité, viabilité business, faisabilité, utilisabilité, éthique), carte des hypothèses, pré-mortem, simulation d'un moment, seuil en nombre de personnes défini avant le test. Use when a team wants to build a solution without knowing what must be true for it to work, when a test produced an ambiguous result, when someone proposes a large experiment or an A/B test first, or when a result is presented as proof. Pour choisir l'opportunité, prioritizing-opportunities ; pour produire les solutions, generating-solutions ; pour le test d'acceptation, outside-in-tdd.
---

# Testing assumptions — réduire le risque, pas chercher la vérité

## Question à laquelle ce skill répond

**Qu'est-ce qui doit être vrai pour que cette solution marche, laquelle de ces hypothèses risque le plus, et quel est le plus petit test qui la tranche ?**

Ce n'est pas un skill de test logiciel. Un test d'hypothèse mesure un comportement humain ou un fait de marché avant de construire ; un test d'acceptation prouve qu'un code construit fait ce qui a été promis (`outside-in-tdd`). Les deux ne se remplacent pas.

## Règles dures

1. **Une hypothèse = une condition de réussite, formulée positivement.** « Le client se souviendra de son mot de passe », pas « il l'oubliera » (p. 191). Une crainte n'est pas une hypothèse.
2. **Une hypothèse est spécifique.** « Le client aura le temps » ne se teste pas ; « le client passera du temps sur les options de la page d'accueil » se teste (p. 191).
3. **Cinq catégories, pas une.** Désirabilité, viabilité business, faisabilité, utilisabilité, éthique (p. 167-169). Une équipe a toujours un angle mort ; l'éthique est le plus fréquent (p. 186).
4. **On teste un ensemble d'idées, pas une idée.** Tester une seule idée réactive le biais de confirmation et l'escalade d'engagement (p. 193-194).
5. **Le seuil de succès est fixé avant, en nombre de personnes.** « Au moins 3 sur 10 », jamais « 70 % » ni « une partie » (p. 197, 207).
6. **On simule un moment, on observe un comportement.** Pas d'intention déclarée, pas de « utiliseriez-vous… » (p. 194, 205-206).
7. **On commence petit.** Un à deux jours, une semaine maximum ; on monte en puissance seulement après un signal (p. 200, 207).
8. **On ne conclut pas sur un point de données.** Triangulation : plusieurs méthodes, ou plusieurs tests (p. 201-202).
9. **On ne teste pas tout.** Deux ou trois hypothèses « leap of faith » suffisent pour un cycle (p. 190).
10. **Une découverte n'est pas une preuve.** Elle est un élément pour ou contre l'hypothèse ; le but est de réduire le risque, pas d'établir une vérité (p. 203-204).
11. **On s'arrête** quand le risque est suffisamment réduit, ou quand le prochain test coûte autant que de construire (p. 200).

## Arbre de décision

```
Une solution est proposée. Que tester ?
│
├─ Les hypothèses sont-elles écrites ?
│  └─ NON → les produire :
│             story map du solution « comme s'il existait » (p. 169-180)
│             pré-mortem « c'est arrivé, qu'est-ce qui a échoué ? » (p. 180-181)
│             remonter l'arbre : solution → opportunité → outcome (p. 181-182)
│             chercher le mal : données, addiction, exclusion, inégalité (p. 183-185)
│
├─ Sont-elles classées et priorisées ?
│  └─ NON → carte des hypothèses : preuve (x) × importance (y) (p. 186-190)
│            ne garder que les 2-3 du coin haut-droit
│
├─ La catégorie est-elle un angle mort de l'équipe ?
│  └─ OUI → choisir la méthode qui couvre ce point faible (p. 186)
│            (l'éthique n'a pas de test comportemental : elle a des questions)
│
├─ Peut-on simuler le moment en 1-2 jours ?
│  └─ NON → réduire la simulation ; ne pas construire un prototype complet (p. 194, 207)
│
├─ Le seuil est-il en nombre de personnes, écrit avant le test ?
│  └─ NON → l'écrire ; sans seuil, le résultat ne soutient aucune décision (p. 197)
│
├─ Le test peut-il échouer ?
│  └─ NON → il ne teste rien ; le redessiner (p. 208)
│
└─ Le test est-il le plus petit possible ?
   └─ NON → descendre d'un cran : test non modéré, questionnaire à une question,
            donnée existante (p. 204-206)
```

## Les cinq catégories

| Catégorie | Question | Exemples d'hypothèses | Page |
|---|---|---|---|
| **Désirabilité** | Quelqu'un en veut-il ? | « les abonnés veulent regarder du sport » ; « ils penseront à nous pour ça » | 167 |
| **Viabilité business** | Devons-nous le construire ? | « le coût des chaînes locales est couvert par les renouvellements » | 168 |
| **Faisabilité** | Pouvons-nous le construire ? | « la donnée est disponible » ; « le juridique l'autorise » | 168 |
| **Utilisabilité** | Est-ce utilisable ? | « l'utilisateur trouve le sport dans l'interface » | 168 |
| **Éthique** | Quel mal cela peut-il causer ? | « les abonnés acceptent le partage des données de visionnage » | 168-169 |

## La carte des hypothèses

Deux axes, placement **relatif**, dix minutes par idée (p. 186-189).

| | Peu de preuves | Beaucoup de preuves |
|---|---|---|
| **Difficile à contourner** | **leap of faith — à tester en premier** | à surveiller |
| **Facile à contourner** | à tester si le temps le permet | ignorer |

Le coin haut-gauche est la cible : importante et non étayée. On commence par les deux ou trois plus proches du coin, pas par tout le quadrant (p. 190).

## Dessiner le test : quatre champs obligatoires

```
Hypothèse      : <condition de réussite, positive, spécifique>
Catégorie      : désirabilité | viabilité | faisabilité | utilisabilité | éthique
Simulation     : <le moment simulé, en une phrase>
Participants   : <qui, combien, comment diversifiés>
Critère        : au moins <n> sur <N> <comportement observable>
Coût / durée   : <jours, effort>
Ce que ça change: <si succès → ? ; si échec → ?>
```

Sans les quatre champs — hypothèse, simulation, participants, critère — le test produira un résultat ambigu (p. 192-193, 207).

## Signaux d'alerte

| Signal | Ce qu'il révèle | Réponse |
|---|---|---|
| « On va faire un A/B test en prod » comme premier test | saut d'échelle | commencer par un signal à 1-2 jours (p. 198-200) |
| « 70 % des utilisateurs » | seuil ambigu, surinterprétation | convertir en « 7 sur 10 » (p. 207) |
| « Les gens disent qu'ils l'utiliseraient » | intention, pas comportement | simuler le moment, observer le choix (p. 194) |
| « On teste l'idée » | test trop large | redescendre aux hypothèses (p. 167) |
| « C'est prouvé » | confusion preuve / indice | rappeler : indice pour ou contre (p. 203-204) |
| « On verra l'éthique plus tard » | angle mort | poser les questions de la p. 183-185 avant |
| « 5 personnes, c'est trop peu pour décider » | exigence de représentativité | expliquer le coût du faux négatif (p. 200-202) |
| Résultat non interprétable | seuil absent ou mal défini | ne pas conclure ; refaire avec un seuil |

## Checklist de revue d'un test d'hypothèse

- [ ] L'hypothèse est **positive**, **spécifique**, et une seule par test.
- [ ] Sa **catégorie** est nommée, et ce n'est pas toujours la même que les précédentes.
- [ ] Elle vient de la **carte**, pas d'une intuition de dernière minute.
- [ ] La **simulation** tient en une phrase et ne dépasse pas ce qui est nécessaire.
- [ ] Les **participants** ont le besoin réel, et sont diversifiés.
- [ ] Le **critère** est en nombre de personnes et a été écrit **avant**.
- [ ] Le test **peut échouer** — et l'équipe a dit ce qu'elle ferait alors.
- [ ] Le test est **le plus petit** qui donne un signal.
- [ ] Un **second test** est prévu pour trianguler, ou la décision attendra.

## Format de réponse

```
## Hypothèse à tester

**Solution** : <une phrase>
**Hypothèse** : <condition de réussite>
**Catégorie** : <...>
**Pourquoi elle** : <position sur la carte : importance, preuves>

## Test proposé

| Champ | Valeur |
|---|---|
| Simulation | ... |
| Participants | ... |
| Critère de succès | au moins n sur N ... |
| Coût / durée | ... |

**Si succès** : <prochaine étape, pas « on construit »>
**Si échec** : <ce qu'on apprend, ce qu'on change>
**Risque du test** : <faux positif / faux négatif, et pourquoi acceptable>

**Ce que ce test ne prouve pas** : <limite explicite>
```

## Refus explicites

- Refuser de tester **une idée entière** : on teste des hypothèses (p. 167).
- Refuser un **seuil en pourcentage** ou un « une partie des gens » (p. 197, 207).
- Refuser de lancer un test **sans critère écrit avant** (p. 197).
- Refuser de conclure sur **un seul point de données** (p. 201-202).
- Refuser de qualifier un résultat de **preuve** (p. 203-204).
- Refuser de **sauter l'éthique** parce que le produit « n'est pas dangereux » (p. 169, 183).
- Refuser de commencer par la **grande expérience** (p. 198-200).
- Refuser de présenter un **test d'acceptation** comme un test d'hypothèse : le premier prouve un code, le second réduit un risque (`outside-in-tdd`).
- Refuser d'inventer un **seuil statistique** : le nombre se négocie, il ne se calcule pas dans le livre (p. 197).

## Délégations

| Situation | Skill |
|---|---|
| Quel résultat poursuivre, et comment le mesurer ? | `framing-outcomes` |
| Quelle opportunité travailler maintenant ? | `prioritizing-opportunities` |
| Comment produire trois solutions candidates ? | `generating-solutions` |
| Comment structurer l'espace des opportunités ? | `mapping-opportunities` |
| Comment mener les entretiens qui alimentent les hypothèses ? | `conducting-weekly-customer-interviews` |
| Quelle découpe de la solution, une fois l'hypothèse validée ? | `story-slicing` |
| Comment prouver que le code construit est fini ? | `outside-in-tdd` |
| Quel test unitaire écrire maintenant ? | `tdd-by-example` |

## Référence complète

`docs/agent-kit/continuous-discovery/` — chapitres 9 et 10 : `08-hidden-assumptions.md` (générer et prioriser) et `09-testing-assumptions.md` (concevoir et interpréter). Pagination de l'édition de 271 pages, avec la réserve déclarée dans `00-index.md` : la source est une traduction dérivée, non revérifiée contre l'anglais.
