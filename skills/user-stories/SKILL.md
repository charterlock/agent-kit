---
name: user-stories
description: Écrire, évaluer et découper une user story chez Mike Cohn — trois aspects (carte, conversation, tests), INVEST, slice the cake, stories fermées, stories composées ou complexes, catalogue des smells. Use when preparing a story before development, deciding whether it is ready, splitting a story that is too big, merging stories that are too small, or reviewing a backlog item. Pour le test d'acceptation et la double boucle, outside-in-tdd ; pour coder test par test, tdd-by-example ; pour la mécanique d'un refactoring, refactoring.
---

# User stories — Mike Cohn

Référence complète : `docs/agent-kit/user-stories/` (`01-what-is-a-story.md` pour INVEST, `04-guidelines-and-splitting.md` pour la découpe, `07-story-smells.md` pour le catalogue).

**Périmètre** : ce skill possède **l'entrée du flux** — ce qu'est une story, quand elle est prête, comment la découper ou la regrouper. Il ne possède ni le test d'acceptation comme objet de code (`outside-in-tdd`), ni le cycle unitaire (`tdd-by-example`), ni la qualité du code (`clean-code`).

**Postulat de lecture** : une story est un **placeholder pour une conversation**, pas une spécification (p. 4-5). Ce skill sert à décider *quand* la conversation a assez produit pour qu'on puisse coder — pas à la remplacer par un document.

## 1. Répartition — qui juge quoi

| La question posée | Skill |
|---|---|
| Cette story est-elle prête ? Faut-il la découper ? | ce skill |
| Quel test d'acceptation la démontre, et quand est-elle finie ? | `outside-in-tdd` |
| Comment la coder, test par test ? | `tdd-by-example` |
| Le code produit est-il lisible et sain ? | `clean-code` |

**Attention au mot « scénario ».** Chez Cohn, un *scénario* est un récit détaillé d'interaction utilisateur, plus large qu'une story — et une story n'en est pas un (p. 141-143). Dans le reste du kit, « scénario » désigne un **test d'acceptation** (`Étant donné / Quand / Alors`), ce que Cohn appelle *acceptance test* (p. 67). Ce sont deux objets différents : ne pas confondre, et ne pas citer le chapitre 12 pour refuser des tests d'acceptation.

## 2. Les règles dures

1. **Une story a trois aspects** : une description écrite pour planifier, des conversations pour les détails, des tests pour savoir quand c'est fini (p. 4). Si l'un des trois manque, ce n'est pas une story.
2. **Les détails arrivent juste à temps.** La carte ne porte pas les règles de gestion ; elles se décident quand on implémente (p. 5-7).
3. **Une story non testable n'est pas une story.** Si on ne peut pas dire quand elle est finie, elle n'est pas prête (p. 27).
4. **La découpe est verticale** : « each story must have a little from each layer » (p. 76). Une tranche technique n'est pas une découpe.
5. **Une story fermée se termine par un but atteint** : l'utilisateur peut se lever de sa chaise (p. 76-77). « Gérer ses annonces » n'est pas fermé ; « changer la date d'expiration d'une annonce » l'est.
6. **Une story parle à un seul utilisateur**, à la voix active, avec son but (p. 80-82).
7. **Le client écrit, ou au moins valide** ; les tests d'acceptation sont sa responsabilité (p. 69, 81).
8. **Une story trop petite se regroupe**, elle ne se garde pas telle quelle (p. 26-27).
9. **Ne pas inventer un critère d'acceptation.** Ce que le client n'a pas confirmé est une hypothèse, et une hypothèse ne rend pas une story prête.

## 3. Readiness — les critères

Une story est **PRÊTE** quand les six points suivants sont à oui. Les cinq premiers viennent de Cohn ; le sixième est une pratique du kit, signalée comme telle.

| # | Critère | Source |
|---|---|---|
| 1 | **Rôle, capacité, but** : qui, quoi, pourquoi, en une phrase | p. 80-82 |
| 2 | **Testable** : on sait quelle observation prouve que c'est fini | p. 27, 67-70 |
| 3 | **Fermée** : l'utilisateur atteint un but, il ne reste pas au milieu d'un geste | p. 76-77 |
| 4 | **Petite** : terminable en un flux court, quelques jours au plus. Si l'équipe n'estime pas, « estimable » (INVEST) devient « assez petite pour traverser le flux sans se bloquer » | p. 23-27 |
| 5 | **Négociable et précieuse** : le détail reste ouvert, la valeur est identifiable | p. 18-22 |
| 6 | **Cas d'erreur et hors-périmètre écrits** | pratique du kit, dérivée de GOOS p. 39-41 |

Si un critère manque : `PAS PRÊTE`, avec la liste de ce qui manque. Le verdict est binaire — une story à moitié prête n'entre pas en dev.

**Si l'équipe n'estime pas.** Cohn écrit pour une équipe qui estime en points et planifie par itérations ; son livre ignore Kanban et le flux. Rien dans les critères 1, 2, 3, 5 et 6 ne dépend de l'estimation. Seul le critère 4 change de formulation : la story doit être assez petite pour **traverser le flux en quelques jours**, pas pour recevoir un nombre. Les chapitres 8 à 11 — points, vélocité, plan de release, plan d'itération — sont alors hors périmètre, et ce skill ne les utilise pas.

## 4. Arbre de décision — que faire de cette story ?

```
Elle est trop grande ?
├─ plusieurs stories composent l'epic ......... COMPOUND STORY : découper (p. 24-25)
│   ├─ par opération ......................... créer / modifier / supprimer (p. 25)
│   └─ par frontière de données .............. un composant à la fois (p. 25)
├─ elle résiste à la découpe .................. COMPLEX STORY (p. 25-26)
│   ├─ cause = incertitude .................... story d'investigation + story de réalisation
│   └─ cause = algorithme nouveau ............ même schéma, avec timebox sur le spike
└─ elle est livrable en une tranche utile ..... ne pas découper (p. 76)

Elle est trop petite ?
└─ le développeur n'ose pas l'estimer ........ la combiner avec ses voisines (p. 26-27)

Elle est ouverte ?
└─ elle décrit une activité continue ......... l'éclater en actes clos (p. 76-77)

Elle est prête ?
└─ passer à outside-in-tdd : test d'acceptation rouge
```

## 5. Découper — les quatre gestes

**Slice the cake** (p. 75-76). La découpe fautive sépare les couches : « remplir un formulaire » / « écrire le formulaire en base ». Aucune des deux n'est livrable. La bonne découpe garde un peu de chaque couche : d'abord un CV réduit au nom, à l'adresse et à la formation ; ensuite le CV complet.

**Par opération** (p. 25). Créer / modifier / supprimer. Le découpage le plus courant, valable si la story de création reste assez petite.

**Par frontière de données** (p. 25). Chaque composant est ajouté et modifié séparément : formation, emplois, salaires, publications.

**Investigation puis réalisation** (p. 25-26). Pour une story complexe, séparer le spike — **toujours timeboxé** — de la fonctionnalité. Bénéfice politique : le client priorise la recherche séparément de la livraison.

**Ne pas découper** quand une tranche utile existe déjà : « although not ideal » (p. 76) suffit, tant que la tranche traverse le système.

**Partage avec `story-slicing`** : ces quatre gestes sont ceux de Cohn. Le choix du geste parmi les quatre de Patton — outcome, critère d'acceptation, Good-Better-Best, walking skeleton fonctionnel — appartient à `story-slicing`. Une story prête peut être mal découpée ; une tranche bien découpée peut ne pas être prête.

## 6. Écrire — les règles du chapitre 7

| Règle | Ce qu'elle interdit | Page |
|---|---|---|
| Commencer par des **stories de but** | Chercher des écrans au lieu d'intentions | 75 |
| **Slice the cake** | Découper par couche technique | 75-76 |
| Écrire des **stories fermées** | « Gérer… », « Administrer… » | 76-77 |
| Mettre les **contraintes** sur la carte | Cacher une exigence non fonctionnelle dans le code | 77-78 |
| Dimensionner à l'**horizon** | Détail illisible ou story inestimable | 78-79 |
| Garder l'**UI dehors** le plus longtemps possible | Figer l'écran avant de comprendre le besoin | 79-80 |
| Inclure le **rôle** | « L'utilisateur peut… » | 80-81 |
| Écrire pour **un seul utilisateur** | Le « nous » qui dilue la responsabilité | 81 |
| **Voix active** | La story sans acteur | 81 |
| **Ne pas numéroter** les cartes | Croire qu'un numéro est une dépendance | 82 |
| **Ne pas oublier le but** | La fonctionnalité sans bénéfice | 82 |

## 7. Catalogue des smells

| Smell | Symptôme | Remède |
|---|---|---|
| Stories trop petites | Le développeur n'ose pas estimer | Combiner (p. 26-27) |
| Stories interdépendantes | L'une ne peut pas être planifiée sans l'autre | Reformuler ou fusionner (p. 157-158) |
| Goldplating | Le détail dépasse le besoin | Revenir au but (p. 158-159) |
| Trop de détails | La carte est une spec | Retirer, laisser la conversation (p. 159) |
| Détail d'interface trop tôt | La story décrit des écrans | Garder l'UI dehors (p. 159-160) |
| Penser trop loin | La story anticipe des stories futures | Revenir à l'horizon (p. 160) |
| Trop de fractionnements | Le backlog est une poussière de stories | Regrouper (p. 160-161) |
| Le client priorise mal | Tout est priorité haute | Faire trancher par la valeur (p. 161-162) |
| Le client n'écrit pas | Les devs inventent les besoins | Remonter : c'est un blocage, pas un détail (p. 162) |

## 8. Checklist de revue d'une story

1. Le rôle, la capacité et le but tiennent-ils en une phrase ?
2. La story est-elle **fermée** — un but atteint, pas une activité ?
3. Peut-on nommer l'observation qui prouve qu'elle est finie ?
4. La découpe, s'il y en a une, traverse-t-elle toutes les couches ?
5. Les contraintes non fonctionnelles sont-elles sur la carte ?
6. L'interface est-elle absente ou explicitement hors périmètre ?
7. Le détail présent est-il celui nécessaire à l'estimation, pas plus ?
8. Une story plus petite ou plus grosse voisine devrait-elle être fusionnée ou scindée ?
9. Les hypothèses non validées sont-elles nommées comme hypothèses ?

## 9. Refus explicites

| Demande | Réponse |
|---|---|
| « Découpe cette story en base, API, UI » | Refuser : découpe par couches, aucune tranche n'est livrable (p. 76). |
| « Écris tous les cas d'erreur dans la carte » | Refuser le excès : la carte porte les critères, la conversation porte les cas (p. 5-7, 159). |
| « Une story par champ du formulaire » | Refuser : smells « stories trop petites » et « trop de fractionnements » (p. 157, 160). |
| « Donne-moi la liste des patterns de découpe » | Refuser : Cohn donne un principe et quatre gestes, pas un catalogue (p. 75-76, 24-26). |
| « Le client est indisponible, invente les critères » | Refuser : proposer des hypothèses explicites, ne pas les présenter comme validées (p. 69). |
| « Cette story est prête, on verra les tests après » | Refuser : non testable = pas prête (p. 27). |
| « Fais une story par couche depuis cette spec : API, base, UI » | Refuser : découpe par couches, aucune tranche n'est livrable (p. 76). |

## 10. Format de réponse

Pour toute story examinée :

1. **Le verdict** : `PRÊTE` ou `PAS PRÊTE`, avec les critères 1-6 en oui/non.
2. **Le smells identifiés**, s'il y en a, nommés d'après le catalogue.
3. **La découpe proposée**, s'il y en a une : type (compound / complexe), geste (opération, frontière de données, spike), et pourquoi chaque tranche est livrable.
4. **Ce qui reste à valider par le client**, séparé de ce qui est décidé.
5. **Le renvoi** : si la story est prête, le test d'acceptation revient à `outside-in-tdd`.

Ne jamais présenter une hypothèse comme un critère validé, ni une découpe technique comme une tranche.

## 11. Depuis une spécification

Une spécification n'est pas une liste de stories. Pour en extraire des stories candidates :

1. **Une story est un but d'un rôle** (p. 75, 80-81). Une exigence technique, une règle sans acteur ou une décision d'interface ne deviennent pas une story : elles vont dans une section « hors story ».
2. **Une capacité trop grosse se découpe verticalement** (§ 5, p. 76). Une découpe par couche est refusée, même si la spec est écrite par couches.
3. **Chaque story extraite reçoit ses scénarios et son verdict** (§ 3, § 10). Un scénario extrait de la spec n'est pas un critère validé : il reste une hypothèse tant que le client ne l'a pas confirmé (p. 69).
4. **La source est citée** pour chaque story : fichier et section. Sans source, pas de story.
5. **L'écriture du scénario et de ses branches appartient à `use-cases`** : niveau de but, scénario nominal, extensions, deux sorties. Ce skill décide quelles stories existent et quand elles sont prêtes ; il ne décide pas comment écrire leur comportement.
