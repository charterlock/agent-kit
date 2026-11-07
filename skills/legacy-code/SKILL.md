---
name: legacy-code
description: Changer du code sans tests — seams, Sprout et Wrap, tests de caractérisation, cassage de dépendance. Quand une classe est impossible à instancier en test ou qu'aucun filet n'existe.
---

# Legacy Code — la méthode de Michael Feathers

Référence complète : `docs/agent-kit/legacy-code/` (`01` cadre et algorithme, `02` seams, `03` Sprout, Wrap et édition sans filet, `04` instancier et exécuter, `05` effets et caractérisation, `06` les 24 techniques). **Détail à la demande** : `docs/agent-kit/legacy-code/07-quick-reference.md` (questions avant de toucher § 2, Sprout/Wrap § 5 et 7, édition sans filet § 8, catalogue § 9, refus complets § 10, checklist § 11, limites § 13).

**Périmètre** : changer du code **sans tests** — poser un filet, casser une dépendance, ajouter sans mettre l'existant en danger. La transformation **avec** filet est dans `refactoring` ; le prochain test unitaire dans `tdd-by-example` ; l'entrée test-first dans `outside-in-tdd`. « Legacy code is simply code without tests » (p. xvi) : tant qu'on ne peut pas prouver la préservation du comportement, **on ne change pas, on parie**. Si l'on ne peut ni nommer l'effet ni écrire un test, le livrable est un **rapport de blocage**, pas un pari silencieux.

## 1. Les règles dures

1. **Sans test, on ne sait pas qu'on a préservé le comportement** (p. 7). Un diff non couvert est une hypothèse.
2. **Trois questions** : quels changements, comment savoir qu'ils sont corrects, comment savoir qu'on n'a rien cassé d'autre (p. 8).
3. **Un test unitaire tourne vite et localise** (p. 13-14) ; base, réseau, disque ou configuration : ce n'est pas un test unitaire.
4. **Casser une dépendance est une incision, pas un péché** (p. 18) : le premier pas peut être laid, pas faux.
5. **Une chose à la fois** (p. 312) : un diff qui renomme, déplace et ajoute n'est pas relisible.
6. **Les techniques rendent testable, pas beau** (p. 325). Le design vient après, sous les tests.
7. **On caractérise le comportement réel, on ne teste pas le souhaité** : un characterization test n'a aucune autorité morale (p. 188).
8. **On vérifie que le test exerce le chemin** : « any other way that the test could pass ? » (p. 192).
9. **On nomme l'enabling point** : un seam sans lui n'est pas exploitable (p. 36).

## 2. L'algorithme (p. 18)

1. Identifier les points de changement. 2. Trouver les points de test. 3. Casser les dépendances. 4. Écrire les tests de caractérisation. 5. Changer et refactorer sous leur protection.

C'est un **ordre de priorité** : on part du changement, on cherche où l'effet est visible, on ne casse que ce qui bloque. Chaque épisode laisse la fonctionnalité **et** ses tests.

## 3. Où est le blocage ?

```
Je dois changer ce code, sans test.
├─ Instancier la classe dans un harnais ? (04)
│  ├─ paramètre difficile, constructeur qui crée sa dépendance ou travaille,
│  │  singleton/global, include C++, paramètre en oignon → 04 § 2-8, puis catalogue 06
│  └─ puis exécuter la méthode : privée, classe scellée, effet indétectable → 04 § 10-12
├─ Où écrire le test ? effets depuis le changement, point d'interception, pinch point → 05 § 1, 4, 5
├─ Quel test ? caractériser le réel (05 § 6) ; vérifier la branche (05 § 7)
└─ Livrer aujourd'hui ? ajouter du code testé (03 § 2-6) ; éditer sans filet (03 § 7)
```

**Sprout ou Wrap** : la méthode existante communique un algorithme clair → **Sprout Method** (p. 59) ou **Sprout Class** si la classe est impossible à instancier (p. 63) ; la nouvelle fonctionnalité est aussi importante que l'ancienne → **Wrap Method** (p. 67) ou **Wrap Class** (p. 71). Ces techniques ajoutent du code testé, **pas son usage** : l'appel doit être couvert (p. 59).

## 4. Écrire les tests de caractérisation (p. 186)

1. Mettre le code dans un harnais. 2. Écrire une assertion dont on sait qu'elle échouera. 3. Laisser l'échec dire le comportement. 4. Changer le test pour attendre le comportement observé. 5. Répéter.

- **Pas de « ça devrait »** : on documente ce que le code fait.
- **Comportement faux** : on le marque **suspect** et on escalade ; on ne l'efface pas du test, on ne le corrige pas dans la même étape (p. 188, 190).
- Tester les extrêmes et les invariants (p. 189) ; **Method Use Rule** : tester une méthode avant de s'en servir (p. 189).

## 5. Ce que le skill refuse

- « Je refactore d'abord, j'écrirai les tests après » : c'est le dilemme, pas une solution ; technique conservatrice du catalogue.
- « J'ai ajouté la méthode testée, donc la fonctionnalité est testée » : l'appel n'est pas couvert (p. 59).
- « J'adapte le test pour qu'il passe » : il documente, il ne s'ajuste pas (p. 188).
- « Je corrige tous les bugs en route » : « we'll never finish » (p. 186) ; on note, on marque, on escalade.
- « Le test passe, donc la branche est couverte » : il peut passer par un autre chemin (p. 192).
- « Le compilateur a trouvé tous les usages » : faux avec l'héritage (p. 316).

Liste complète : `07-quick-reference.md` § 10.

## 6. Format de réponse

1. **Point de changement** : fichier, lignes. 2. **Ce qui est préservé** et comment on le prouve. 3. **Le blocage** : instanciation, exécution, observation ou point de test. 4. **La technique**, nommée, avec page et enabling point. 5. **Les tests écrits** : comportement réel, extrêmes, chemin exercé. 6. **Le diff** : une chose, signatures préservées. 7. **Ce qui reste laid** et pourquoi c'est acceptable. 8. **Ce qui n'a pas été fait** : bugs notés, dépendances non cassées, limites.

Une étape impossible (pas de seam, pas de binôme, signatures non préservées) s'écrit, elle ne se saute pas.
