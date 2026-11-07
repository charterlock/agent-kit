---
name: clean-code
description: Qualité du code à l'échelle de l'unité — noms, fonctions, commentaires, erreurs, tests, classes, smells. Quand on écrit ou relit une fonction, un nom ou un chemin d'erreur.
---

# Clean Code — la discipline de l'unité

Référence complète : `docs/agent-kit/clean-code/` (`02`-`06` règles par unité, `08` les 66 smells, `09` concurrence avancée). **Détail à la demande** : `docs/agent-kit/clean-code/10-quick-reference.md` (tables de noms, commentaires, tests et classes § 9, checklist § 12, refus § 13, limites § 15).

**Périmètre** : la qualité de l'unité (nom, fonction, classe, commentaire, test comme code). Hors périmètre : le cycle test-first (`tdd-by-example`), la mécanique des transformations (`refactoring`), les frontières entre composants (`clean-architecture`), le modèle métier (`ddd`). Une règle se justifie par un lecteur qui comprend plus vite ou un changement qui casse moins ; sinon c'est une préférence.

## 1. Les règles dures

1. **Laisser le code plus propre qu'on ne l'a trouvé** (p. 14) : nettoyage local, pas réécriture.
2. **Un commentaire ne compense jamais du mauvais code** (p. 54-55). Renommer, extraire, simplifier d'abord.
3. **Le code commenté se supprime** (p. 68). Git le retrouve.
4. **Une fonction fait une chose, à un niveau d'abstraction** (p. 35-37), et reste petite (p. 34) : seuil indicatif.
5. **Pas d'argument booléen** (p. 41) ; 0 à 2 arguments, 3 à éviter (p. 40-42).
6. **Pas d'effet de bord caché** (p. 44) ; commande ou requête, pas les deux (p. 45).
7. **Exceptions, pas codes d'erreur** (p. 46, 104) ; ni retourner ni passer `null` (p. 110-111).
8. **Les tests sont du code de première classe** (p. 123-124) : un concept par test, un nom de comportement, F.I.R.S.T. (Fast, Independent, Repeatable, Self-Validating, Timely, p. 131-133).
9. **La duplication est l'ennemi principal** (p. 48, 173).
10. **Une classe change pour un seul acteur** (SRP, p. 138-140).
11. **Suivre la convention de l'équipe**, pas son goût (p. 90) ; ne pas reformater hors périmètre.
12. **La concurrence est un sujet à part** (p. 178-190).
13. **Les 66 heuristiques sont des signaux, pas une checklist** (p. 285-286) : traiter ce qui bloque le changement.

## 2. Arbre de décision

```
Le code gêne un changement ou une relecture précise ?
├─ Non → ne pas intervenir.
└─ Oui → symptôme dominant :
   ├─ nom qui ment ou sans intention → renommer (02, p. 18-27)
   ├─ fonction longue, niveaux mêlés → extraire par intention (02, p. 34-39)
   ├─ booléen, trop d'arguments → découper, objet de paramètres (02, p. 40-43)
   ├─ commentaire qui explique un bloc → fonction ou variable nommée (03, p. 54-55, 67)
   ├─ commentaire obsolète ou code commenté → supprimer (03, p. 59-71)
   ├─ données exposées, `a.getB().getC()`, `null` → Demeter, Special Case (04, p. 97-111)
   ├─ codes d'erreur → exceptions avec contexte (04, p. 104-109)
   ├─ API tierce partout → adapter + learning tests (04, p. 114-120)
   ├─ tests absents, lents, illisibles → F.I.R.S.T. (05, p. 121-133)
   ├─ classe grosse, plusieurs acteurs → SRP (05, p. 136-149)
   ├─ construction mêlée à l'usage → `main`, DI (06, p. 154-157)
   ├─ bug de timing ou d'état partagé → concurrence (06, p. 180-190 ; 09)
   └─ frontière entre composants → `clean-architecture`
```

Traiter le symptôme qui **bloque le changement demandé**, pas le plus visible.

## 3. Ce que l'agent refuse

- « Je nettoierai plus tard » (p. 4) : maintenant, ou un ticket explicite.
- « Le commentaire explique le code, c'est suffisant » : c'est le code qu'il faut changer (p. 54-55).
- « Les tests marchent, peu importe leur qualité » (p. 123-124).
- « J'ajouterai les tests après le refactoring » : filet d'abord (`refactoring`).
- « Je reformate tout le fichier » : bruit dans le diff (p. 90).

Liste complète : `10-quick-reference.md` § 13.

## 4. Format de réponse

1. **Le symptôme** : fichier, lignes, ce qui gêne.
2. **La règle ou le smell** : règle du livre avec la page, ou code du catalogue (`G30`).
3. **Le changement minimal**, et pourquoi celui-là.
4. **La preuve** : tests lancés, comportement inchangé. Un comportement modifié n'est plus du clean code : l'annoncer.
5. **Ce qui n'a pas été touché** : smells hors périmètre, dette, limites.
6. **Le relais** : `clean-architecture` ou `refactoring` plutôt qu'improviser.

Une règle inapplicable (pas de test, convention contraire, code généré) s'écrit explicitement. Limites : seuils indicatifs, exemples datés (§ 15 de la référence rapide).
