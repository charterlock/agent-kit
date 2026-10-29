---
name: ddd-deep-modeling
description: Modèle profond et design souple chez Eric Evans — knowledge crunching, quatre sources de concepts implicites (langage, gêne, contradictions, littérature), percées, contraintes explicites, SPECIFICATION, INTENTION-REVEALING INTERFACES, SIDE-EFFECT-FREE FUNCTIONS, ASSERTIONS, CONCEPTUAL CONTOURS, STANDALONE CLASSES, CLOSURE OF OPERATIONS, design déclaratif. Use when a model is technically correct but says nothing, when code is painful to change, when a domain word is missing from the code, or when deciding whether to introduce a deeper model or a design pattern. Pour la définition d'un pattern précis, ddd-tactical ; pour la stratégie, ddd-strategic.
---

# DDD — modèle profond et design souple

Référence complète : `agent-kit/docs/ddd/03-deep-modeling.md` et `agent-kit/docs/ddd/04-supple-design.md`.

**Périmètre** : ce skill possède la **découverte du modèle** et le **design souple**. La définition d'un pattern précis (ENTITY, AGGREGATE, FACTORY…) est dans `ddd-tactical` ; le choix des contextes et du cœur est dans `ddd-strategic` ; l'implémentation dans du code réel est dans `ddd-implementing`. SPECIFICATION est traité ici ; `ddd-tactical` y renvoie.

**Thèse** : un bon modèle ne se déduit pas des exigences. Il se **découvre** par itérations, en broyant de la connaissance et en refactorant. « La modélisation est aussi intrinsèquement non structurée que n'importe quelle exploration » (p. 133-134).

## 1. Reconnaître qu'il faut creuser

| Signal | Ce qu'il indique | Où regarder |
|---|---|---|
| Le modèle est correct mais l'expert hausse les épaules | Le modèle décrit la technique, pas le domaine | Langage (p. 145) |
| Chaque nouvelle exigence complique la conception | Un concept manque, ou est mal placé | Gêne (p. 148) |
| Deux experts disent des choses incompatibles | Deux concepts confondus, ou deux contextes | Contradictions (p. 152) |
| Le domaine a une littérature que l'équipe ignore | Une discipline existante est à réinventer | Livre (p. 153) |
| Une zone du code est évitée par l'équipe | Un concept implicite y est enfoui | Gêne, puis essais (p. 154) |
| Les diagrammes sont jugés « trop techniques » | Le modèle n'est pas juste ou pas bien exprimé | Breakthrough (p. 141) |

**Ne pas confondre** : un modèle profond n'est pas un modèle plus abstrait. C'est « une expression limpide des préoccupations premières des experts du domaine, se débarrassant des aspects superficiels » (p. 134). Signature : un langage simple que les experts **aiment utiliser**.

## 2. Les quatre sources de concepts implicites

### Écouter le langage (p. 145-148)

Signaux : un terme qui résume quelque chose de compliqué ; une correction diplomatique de votre vocabulaire ; l'air perplexe qui disparaît quand vous employez une certaine phrase ; un terme utilisé par les experts **et** les développeurs mais absent de la conception.

**Piège** : « les noms sont des objets » est faux. Entendre un mot ne donne qu'une **piste**, à tailler par la conversation.

**Critère de réussite** : « il y a un changement dans la qualité de la discussion » (p. 145).

### Scruter la gêne (p. 148-152)

> « L'endroit où creuser, c'est la partie la plus gênante de votre conception. »

Les procédures compliquées à expliquer, l'endroit où chaque nouvelle exigence ajoute de la complexité. Le mot « gênant » dans la bouche de l'expert est le signal le plus fiable.

**Cas type** : `Interest Calculator` / `Fee Calculator` + deux historiques de paiement. Le point dur : les paiements hors échéance. L'expert corrige le cadrage — « ce ne sont pas des cas particuliers, il y a beaucoup de flexibilité » — puis emploie **accrual**. Résultat : `Asset` → `Accrual Schedule` → `Income Accrual` → `Payment`, avec accumulation et paiement découplés.

### Contempler les contradictions (p. 152)

Deux experts, ou le même à deux moments, énoncent des choses incompatibles. Beaucoup ne sont que des variations de vocabulaire ; « mais il y a un résidu où deux déclarations factuelles semblent se contredire ».

Modèle : le **paradoxe de Galilée**. Tenir les deux énoncés simultanément produit le référentiel inertiel.

**Deux précautions** : « il n'est pas pratique de réconcilier toutes les contradictions, et ce n'est peut-être même pas souhaitable » (plusieurs contextes peuvent coexister) ; la contemplation reste utile même sans résolution.

### Lire le livre (p. 153)

Le domaine a une littérature (comptabilité, assurance, logistique). Deux règles : toujours distiller avec les experts **de votre** problème ; reconnaître ce que la lecture n'a pas résolu.

## 3. Provoquer une percée — ce qui est sous contrôle

Les rendements ne sont pas linéaires (p. 136). « Ce n'est pas une technique ; c'est un événement. » On ne provoque pas une percée, on pousse les leviers prévisibles :

1. knowledge crunching ;
2. langage ubiquitaire ;
3. concepts explicites ;
4. design souple ;
5. distillation du cœur.

« Généralement un précurseur des percées » (p. 143).

**Après une percée** : une **cascade** est fréquente. Chez les prêts syndiqués, un ENTITY manquant (`Transaction`) est apparu ensuite, quand le champ de vision s'est clarifié (p. 143).

**Décision de refactorer un modèle profond** — quatre questions (p. 141-142) :

1. Combien de temps pour retrouver la fonctionnalité ?
2. Peut-on résoudre sans refactorer ?
3. Pourra-t-on avancer sans ?
4. Est-ce la bonne chose à faire ?

Puis : documenter la décision et son coût, pas seulement l'élégance du nouveau modèle.

## 4. Rendre les contraintes et processus explicites

**Contraintes** (p. 155-156) : une contrainte est une catégorie de concept. Extraire une règle dans une méthode au nom révélateur (`constrainedToCapacity(volume)`) la rend discutable et lui donne de la place pour grandir.

Trois signaux qu'une méthode ne suffit plus :

1. l'évaluation exige des données étrangères à la définition de l'objet ;
2. des règles liées apparaissent dans plusieurs objets, forçant la duplication ou un héritage artificiel ;
3. la contrainte est proéminente dans le domaine mais cachée dans du code procédural.

**Processus** (p. 157) : ne pas faire des procédures un aspect proéminent du modèle. Le critère :

> « Est-ce quelque chose dont les experts du domaine parlent, ou est-ce juste une partie du mécanisme du programme informatique ? »

## 5. SPECIFICATION

> « Une SPECIFICATION énonce une contrainte sur l'état d'un **autre** objet, qui peut ou ne pas être présente. » (p. 158)

Trois usages conceptuellement identiques (p. 159) : validation, sélection, construction à la demande. Sans le pattern, la même règle apparaît sous des habillages différents, voire contradictoires.

| | Invariant | SPECIFICATION |
|---|---|---|
| Qui le porte | L'objet lui-même | Un objet séparé |
| Qui le fait respecter | L'objet, à chaque opération | Personne : elle **constate** |
| Portée | Son propre état | L'état d'un **autre** objet |

**Coût** : une implémentation trop élaborée « a produit des millions d'objets très fins qui ont contribué à plomber le système » (p. 196). N'implémenter que les opérateurs réellement nécessaires ; `and` suffit souvent.

## 6. Design souple — choisir le pattern par l'odeur

| Odeur observée | Pattern | Page |
|---|---|---|
| Il faut lire l'implémentation pour utiliser une classe | INTENTION-REVEALING INTERFACES | 172 |
| Une méthode calcule **et** modifie l'état | SIDE-EFFECT-FREE FUNCTIONS | 175 |
| Impossible d'anticiper l'effet d'un appel | ASSERTIONS | 179 |
| Les mêmes règles éclatées entre plusieurs classes | CONCEPTUAL CONTOURS | 183 |
| Une classe de calcul traîne dix dépendances | STANDALONE CLASSES | 188 |
| Le client manipule `Iterator`, boucles, accumulateurs | CLOSURE OF OPERATIONS | 190 |
| Une règle de validation dupliquée en sélection | SPECIFICATION | 158, 193 |
| Des `if` sur un critère de choix dispersés dans un service | STRATEGY | 219 |
| Récursion manuelle pour agréger une hiérarchie | COMPOSITE | 223 |
| Une classe `Manager` sans concept de domaine | SERVICE (dérive) | 75 |
| Un framework déclaratif qui appauvrit le modèle | Design déclaratif — mise en garde | 192 |

**Règles transversales** :

- Les noms disent l'**effet**, jamais le **moyen**.
- Une commande ne retourne pas de donnée du domaine ; un calcul ne modifie pas l'état.
- Un calcul complexe vit dans un VALUE OBJECT.
- Un pattern n'est retenu que s'il dit quelque chose du **domaine**. Sinon, c'est de la virtuosité.
- Une opération de valeur est **close** : le retour a le type des arguments.

## 7. Ce que le design souple ne justifie pas

> « Ne remaniez pas la veille d'une release. N'introduisez pas de "supple designs" qui ne sont que des démonstrations de virtuosité technique et ne touchent pas au cœur du domaine. N'introduisez pas de "modèle plus profond" que vous ne pourriez pas convaincre un expert du domaine d'utiliser, si élégant qu'il paraisse. » (p. 232)

Exiger un calcul de bénéfice avant tout refactoring « rend une chose déjà difficile impossiblement difficile » (p. 232). Mais cela n'autorise pas le refactoring sans hypothèse : il faut nommer le scénario que le nouveau modèle rend possible.

## 8. Checklist

- [ ] Chaque terme du métier employé par les experts existe-t-il dans le code ou le glossaire ?
- [ ] La zone la plus pénible a-t-elle été examinée pour un concept manquant, plutôt que refactorée mécaniquement ?
- [ ] Les règles métier sont-elles nommées, ou cachées dans des `if` et des requêtes ?
- [ ] Les contraintes proéminentes sont-elles des objets, ou du code procédural ?
- [ ] Les processus modélisés sont-ils ceux dont parlent les experts ?
- [ ] Une règle de sélection et une règle de validation identiques sont-elles exprimées **une seule fois** ?
- [ ] Les noms disent-ils l'effet, jamais le moyen ?
- [ ] Les commandes sont-elles séparées des calculs ?
- [ ] Chaque pattern employé est-il **nécessaire**, ou anticipé ?
- [ ] Le modèle tient-il dans une phrase que l'expert peut répéter ?

## 9. Refus

| Demande | Réponse |
|---|---|
| « Refactore ce code pour qu'il soit plus propre » | Pour un refactoring de **modèle**, refuser sans hypothèse de domaine : nommer le concept manquant ou la gêne observée. Pour une transformation de code sans changement de modèle, charger `refactoring`. |
| « Applique COMPOSITE / STRATEGY ici » | Vérifier la parenté conceptuelle ; sinon, refuser l'indirection (p. 223, 229) |
| « Fais un modèle plus abstrait » | Un modèle profond n'est pas plus abstrait ; il est plus **chargé de sens métier** |
| « Prouve que ce modèle est meilleur » | Un modèle ne se prouve pas ; énoncer le scénario qu'il rend possible et celui qu'il rend impossible |
| « On verra les tests après le refactoring » | Signaler que la couverture est ce qui rend le refactoring de modèle praticable (p. 141-142) |
| « Il faut tout réconcilier » | Certaines contradictions relèvent de contextes différents ; ne pas les fusionner de force (p. 152) |

## 10. Format de réponse

1. **Constat** — la gêne, le mot manquant, la contradiction, avec la citation ou le fichier.
2. **Concept candidat** — nommé dans le langage du métier, en une phrase que l'expert pourrait répéter.
3. **Ce qu'il remplace** — quel code, quelle duplication, quel cas particulier disparaît.
4. **Coût** — code à déplacer, migration de données, formation, risque de régression.
5. **Scénario de validation** — le cas concret qui doit devenir plus simple, et celui qui doit rester possible.
6. **Ce qui reste incertain** — la question à poser à l'expert, ou l'expérience à tenter.
