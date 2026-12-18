---
name: tdd-by-example
description: TDD de Kent Beck — rouge/vert/refactor, Test List, Fake It, Triangulate. Quand on cherche le prochain test ou le premier pas test-first, corrige une barre rouge ou qu'un test est instable.
---

# TDD — la méthode de Kent Beck

Référence complète : `docs/agent-kit/tdd/` (`01-rules-and-rhythm.md` pour le noyau, `04-patterns.md` pour le catalogue, `05-mastering-and-limits.md` pour les limites).

**Périmètre** : ce skill possède le **cycle test-first** — quand écrire le test, lequel choisir, comment progresser, comment isoler. C'est la **boucle interne** : l'entrée d'une fonctionnalité — test d'acceptation en langage métier, WALKING SKELETON, critère de fin — appartient à `outside-in-tdd` ; le raffinement du scénario en **Given-When-Then** appartient à `specification-by-example`. La qualité d'un test existant (nom, F.I.R.S.T., un concept) est dans `clean-code` ; la mécanique d'un refactoring est dans `refactoring` ; la testabilité architecturale est dans `clean-architecture`.

**Postulat de lecture** : TDD gère la **peur** en réduisant l'écart entre décision et feedback (p. 10). Ce n'est ni une garantie de correction, ni une procédure de design. Un agent qui applique ces règles sans savoir dire « ce test n'est pas écrivable » contredit le livre.

## 1. Les règles dures

1. **Aucun code de production sans test rouge préalable.**
2. **Retirer la duplication quand elle est retirable.** Après le vert, éliminer la duplication que le refactoring peut retirer sans changer le comportement. Quand la duplication est une constante fausse pour toute autre entrée (Fake It), le refactoring ne peut pas la retirer : le pas suivant est un **second test** (Triangulate), puis la généralisation (p. 25).
3. **Ne jamais changer du code de modèle sur une barre rouge.** Revenir au vert, écrire le test manquant, refaire.
4. **Ne pas généraliser sans un test qui l'exige.**
5. **Ne pas commenter, désactiver ou affaiblir un test pour faire passer la suite.**
6. **Un test doit être concret, déterministe et automatisé.** Sinon TDD ne s'applique pas : le dire.
7. **Un test qui passe parfois est pire qu'aucun test** : il donne de l'information négative.

Exceptions documentées par Beck, à ne pas ériger en pratique : `toString()` de débogage (p. 46), `tearDown()` écrit avant son test (p. 84), méthodes privées d'une classe créée pendant un refactoring (p. 62). Chacune est locale, motivée et signalée.

## 2. L'arbre de décision — que faire maintenant ?

```
Un test échoue ?
├─ oui, et je ne comprends pas pourquoi
│   ├─ le test est trop gros ......... Child Test : extraire la partie cassée
│   ├─ j'ai changé du code de modèle . revenir au vert, écrire le test manquant
│   └─ le test dépend du hasard/temps . le rendre déterministe ou le retirer
├─ oui, et c'est le test attendu
│   ├─ l'implémentation est évidente .. Obvious Implementation
│   ├─ elle ne l'est pas .............. Fake It, puis remplacer les constantes par des variables
│   └─ l'abstraction est incertaine ... Triangulate : deuxième exemple
└─ non, tout est vert
    ├─ il reste de la duplication ...... refactorer jusqu'à l'élimination
    ├─ un test de la liste est prêt .... écrire le suivant (One Step Test)
    └─ rien n'est prêt ................. ajouter un test plus petit (Starter Test)
```

**Choix du prochain test** : « find a test that will teach you something but which you have confidence you can make work » (p. 87). Si le suivant bloque, reculer de deux pas.

## 3. Écrire le test

Ordre recommandé :

1. **Assertion d'abord** (Assert First, p. 99) : écrire l'attendu avant de construire l'entrée. Cela sépare « quelle est la bonne réponse ? » de « comment la vérifier ? ».
2. **Données évidentes** (Evident Data, p. 101) : l'assertion doit montrer le calcul, pas une constante magique. `100 / 2 * (1 - 0.0015)` plutôt que `49.25`.
3. **Données minimales** (Test Data, p. 100) : si 1 et 2 n'ont pas de différence conceptuelle, utiliser 1. Ne pas disperser des valeurs sans signification.
4. **API désirée** : écrire le test comme on voudrait lire l'API, pas comme l'implémentation existante la contraint (p. 17).
5. **Un seul comportement par test**, nommé par le comportement, et formulé en **Given-When-Then** : Given le contexte et les valeurs concrètes, When l'action, Then le résultat observable.

Test List avant de commencer (p. 98) : toutes les opérations connues, leur version nulle, et les refactorings prévus. Usage unique : ne pas perdre le fil, ne pas tout traiter d'un coup.

## 4. Choisir la stratégie d'implémentation

| Signal | Stratégie | Gestes |
|---|---|---|
| L'implémentation est courte et sûre | **Obvious Implementation** | Taper directement ; si un rouge surprend, descendre d'un cran |
| Le design n'est pas visible | **Fake It** | Constante → constante nommée → variable → paramètre → expression |
| Deux exemples sont nécessaires pour voir l'abstraction | **Triangulate** | Écrire un second exemple avec des **valeurs différentes**, puis généraliser |
| L'opération doit marcher sur une collection | **One to Many** | Implémenter sans collection, puis migrer les données |

**Garde-fou** : « Obvious Implementation is second gear. Be prepared to downshift if your brain starts writing checks your fingers can't cash » (p. 104).

**Fake It n'autorise pas à généraliser sans preuve.** Tant que la constante n'est vraie que pour le test courant, elle ne peut pas être retirée par un refactoring : changer sa valeur changerait le comportement. Le pas suivant est un **second test** avec des valeurs différentes (Triangulate), puis la généralisation que les deux exemples imposent (p. 25). Si la solution générale est visible, on peut l'écrire directement — Beck le fait (p. 25).

**Piège de Triangulate** : ses règles créent une boucle infinie (deux assertions → abstraction → suppression d'une assertion → simplification en constante → nouvelle assertion). L'utiliser seulement quand l'abstraction est réellement incertaine (p. 104).

## 5. Éliminer la duplication

La duplication n'est pas seulement du code répété. C'est aussi :

- **de la donnée** entre le test et le code : le `10` qui vient d'un `5 * 2` (p. 20, p. 55) ;
- **de la logique** : une même condition répétée (p. 20) ;
- **une dépendance** entre le test et le code, qui empêche d'écrire le test suivant sans modifier le code (p. 19).

Quand la duplication est une **donnée fausse** — la constante du Fake It qui ne vaut que pour le test —, le refactoring ne peut pas l'éliminer sans changer le comportement. Le second test est la preuve qui manque (p. 25).

Séquence de refactoring sûre :

1. **Reconcile Differences** : rapprocher deux morceaux jusqu'à ce qu'ils soient identiques, puis unifier.
2. **Isolate Change** : extraire la partie à changer dans une méthode ou un objet avant de la changer.
3. **Migrate Data** : dupliquer temporairement la donnée, écrire dans les deux formats, basculer les lectures, supprimer l'ancien.
4. **Method Object** : quand une méthode a trop de paramètres et de variables locales pour être extraite proprement.

**Règle du dernier pas trivial** : « if you want to make a big change, think about how the last step of the change could be trivial, then work backwards » (p. 123).

## 6. Signaux d'alerte

| Signal | Diagnostic | Action |
|---|---|---|
| Le test casse plusieurs choses à la fois | Pas trop gros, couplage | Child Test, isoler |
| Il faut modifier le test pour faire passer un autre test | Dépendance test/code | Refactorer pour découpler |
| Le test échoue selon l'ordre d'exécution | Test coupling | Fixture recréée par test, aucune globale mutable |
| Le test passe parfois | Non déterministe | Retirer ou rendre déterministe ; ne pas tolérer |
| Le test vérifie un champ privé | White box | Améliorer le design ou passer par le protocole public |
| Le test ne peut échouer | Assertion trop faible | Assertion spécifique, valeur attendue exacte |
| Le test protège une classe supprimée | Test structurel obsolète | Supprimer après avoir constaté qu'on ne perd pas de confiance |
| Le mock ne ressemble pas au vrai objet | Double infidèle | Tester le double, puis le réappliquer au vrai objet |
| Une ressource coûteuse est globale | Couplage caché | Passer la ressource en paramètre |

## 7. Tests isolés et doubles

**Isolation** (p. 97) : « tests should be able to ignore each other completely ». Un test cassé doit produire **un** problème. Conséquences : ordre indifférent, fixture recréée, aucune variable globale mutable.

**Choisir le double** :

| Besoin | Outil |
|---|---|
| Remplacer une ressource interne lente/coûteuse (horloge, système de fichiers) | **Mock Object** |
| Vérifier qu'un objet communique avec un collaborateur | **Self Shunt** |
| Vérifier l'**ordre** des appels | **Log String** |
| Provoquer un chemin d'erreur rare | **Crash Test Dummy** |

**Coût du mock** : il interdit les ressources globales et force à passer les dépendances en paramètre. C'est présenté comme un bénéfice de couplage (p. 112). Le risque est qu'il ne se comporte pas comme le vrai objet : le tester aussi.

**Arbitrage avec GOOS — ce qu'on ne mocke pas.** On ne mocke que ce qu'on **possède** (GOOS, p. 69). Une ressource tierce (bibliothèque, client HTTP, SDK, protocole d'un partenaire) ne se double pas : elle s'adapte derrière une interface mince, et c'est l'interface qu'on remplace. La règle de Beck vise une ressource interne dont on contrôle le comportement ; elle n'autorise pas à simuler un type dont on ne maîtrise ni les règles ni les évolutions.

## 8. Fin de session

| Contexte | Règle | Raison |
|---|---|---|
| Solo | **Broken Test** : laisser le dernier test cassé | Reprendre le fil sans chercher quoi faire |
| Équipe | **Clean Check-in** : tous les tests verts | Repartir d'un état de confiance |
| Bloqué | **Break**, puis **Do Over** si le code est un désastre | La fatigue dégrade le jugement, qui augmente la fatigue |
| Défaut signalé | **Regression Test** : le plus petit test qui échoue | Prouver le défaut avant de corriger |

## 9. Checklist de revue d'une suite de tests

- [ ] Chaque test a-t-il un nom qui décrit un comportement observable, et est-il formulé en Given-When-Then (Given contexte, When action, Then résultat observable) ?
- [ ] Chaque test peut-il échouer pour une raison précise, et échoue-t-il pour cette raison ?
- [ ] Les tests sont-ils indépendants de l'ordre et de l'état global ?
- [ ] Les assertions sont-elles spécifiques (`assertEquals` sur la valeur exacte, pas `assertNotNull`) ?
- [ ] Les données sont-elles minimales et leur relation à l'attendu est-elle visible ?
- [ ] Aucun test ne dépend d'une ressource non maîtrisée sans double ?
- [ ] Aucun test ne vérifie un détail d'implémentation sans raison explicite ?
- [ ] La duplication entre tests est-elle factorisée dans une fixture, sans rendre les tests illisibles ?
- [ ] Les tests obsolètes (structure disparue) sont-ils supprimés, avec la confiance perdue nommée ?
- [ ] La suite tourne-t-elle assez vite pour être lancée à chaque pas ?

## 10. Ce que l'agent doit refuser

- **« J'écris tous les tests d'abord, puis tout le code. »** — C'est du test-first par lot, pas du TDD : un seul test, un rouge, le plus petit vert, refactor, puis le test suivant.
- **« Je testerai après. »** — « You won't test after » (p. 98).
- **« Le test est trop difficile à écrire, je code d'abord. »** — C'est le signal que le design ou le découpage est mauvais, ou que TDD ne s'applique pas. Le dire, ne pas contourner en silence.
- **« J'ai commenté le test pour faire passer la suite. »** — Interdit (p. 116).
- **« J'ai supprimé le test, il était redondant. »** — Nommer la confiance perdue et la structure disparue (p. 38, p. 49).
- **« TDD garantit que c'est correct. »** — Non : c'est un attracteur, pas une garantie (p. 134).
- **« TDD couvre la concurrence. »** — Non (p. 11).
- **« La couverture prouve que la suite est bonne. »** — Non : elle mesure l'exécution, pas la sensibilité des assertions ; la sensibilité est dans `mutation-testing`, pas dans Beck.
- **« J'ai écrit du code de modèle sans test, mais c'était évident. »** — Non (p. 46).

## 11. Format de réponse attendu

Quand tu appliques ce skill, montre :

1. **Le test choisi** et pourquoi il est le prochain pas (One Step Test).
2. **Le test**, précédé du scénario en Given-When-Then, avec l'assertion d'abord.
3. **Le rouge** : la raison exacte de l'échec.
4. **L'implémentation** et la stratégie employée (Fake It / Triangulate / Obvious).
5. **La duplication restante** et le refactoring qui l'élimine.
6. **L'état du vert** : quels tests passent, lesquels restent dans la liste.

Si une étape ne peut pas être faite (test non déterministe, dépendance non mockable, comportement non observable), l'écrire explicitement plutôt que de la sauter.
