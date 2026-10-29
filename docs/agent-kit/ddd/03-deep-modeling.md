# Partie III (1/2) — Modèle profond, concepts implicites (p. 133-169)

Thèse de la partie : les bons modèles ne se déduisent pas des exigences, ils se **découvrent** par itérations, en broyant de la connaissance et en refactorant.

---

## 1. Le refactoring vers l'insight (p. 133-135)

Le refactoring « reconçoit sans changer la fonctionnalité ». Deux niveaux au-dessus du micro-refactoring :
- **refactoring vers les patterns** : cible technique de plus haut niveau ;
- **refactoring vers un modèle plus profond** : « les refactorings qui ont le plus grand impact sont ceux motivés par de nouvelles perspectives sur le domaine » (p. 133).

Point essentiel pour un agent : **ne pas chercher une recette**. « La modélisation est aussi intrinsèquement non structurée que n'importe quelle exploration » (p. 133-134).

**Modèle profond** (p. 134) : « une expression limpide des préoccupations premières des experts du domaine et de leur connaissance la plus pertinente, se débarrassant des aspects superficiels ». Signature pratique : **un langage simple que les experts métier aiment utiliser**.

**Boucle** : un modèle profond rend un design expressif possible ; un design souple nourrit en retour la découverte. « Un gant bien usé devient souple aux points où les doigts se plient » (p. 135).

---

## 2. Breakthrough (p. 136-144)

**Les rendements ne sont pas linéaires** (p. 136) : longtemps de petits gains, parfois « un choc ». « Ce n'est pas une technique ; c'est un événement. »

**Le cas des prêts syndiqués** — la démonstration la plus utile :
- Modèle initial : `Facility` (limite), `Loan` (montant), `Investment`, `Loan Investment` (investisseur).
- Symptômes : « nous trébuchions sans cesse sur des exigences inattendues qui compliquaient la conception » ; et des **incohérences d'arrondi** qui résistent à des algorithmes de plus en plus complexes. « Dans une affaire de 100 M$, personne ne se soucie de où vont les centimes, mais ils ne font pas confiance à un logiciel incapable d'en rendre compte méticuleusement » (p. 137).
- Diagnostic : le modèle liait la facility et les parts de prêt **d'une manière qui ne correspondait pas au métier**.
- Percée : les « Investments » et « Loan Investments » n'étaient que deux cas d'un concept général — les **parts**. « Des parts d'une facility, des parts d'un prêt, des parts d'une distribution. Des parts de toute valeur divisible » (p. 140).
- Résultat : `Share Pie` avec `prorate`, `plus`, `minus`, invariant `{sum of Share.amount = 1}` ; le `Loan Adjustment` disparaît, « une grande quantité de logique de cas particuliers est éliminée ».
- Deux signaux a posteriori très instructifs :
  - « Loan investment » n'était **pas un terme bancaire**. Les experts avaient dit qu'ils ne le comprenaient pas ; ils s'étaient rangés à l'avis des développeurs. « En réalité, nous l'avions créé sur la base de notre compréhension incomplète du domaine » (p. 141).
  - Les experts disaient souvent que les diagrammes étaient « trop techniques ». « J'en suis venu à considérer de telles mises en garde comme un avertissement que le modèle n'est pas juste ou n'est pas bien exprimé » (p. 141).

**La décision de refactorer** (p. 141-142) : trois semaines sans points d'arrêt stables, aucune couverture de tests à l'époque, peur réelle. La décision est prise sur quatre questions : combien de temps pour retrouver la fonctionnalité ? peut-on résoudre sans ? pourra-t-on avancer sans ? est-ce la bonne chose à faire ? Puis le chef de projet prend la pression à son compte. Fait en trois semaines, « étonnamment sans heurt ».

**Enseignements opératoires** :
- Ne pas se paralyser à vouloir provoquer une percée : pousser les leviers prévisibles (knowledge crunching, langage, concepts explicites, design souple, distillation) — « généralement un précurseur des percées » (p. 143).
- Documenter la décision et son coût, pas seulement l'élégance du nouveau modèle.
- Après une percée, une **cascade** est fréquente : chez les prêts, un ENTITY manquant (« Transaction ») est apparu ensuite, quand le champ de vision s'est clarifié (p. 143).

---

## 3. Rendre les concepts implicites explicites (p. 145)

« Ce processus entre vraiment en action quand un concept important est reconnu et rendu explicite. » Quatre sources, à mobiliser dans cet ordre :

### 3.1 Écouter le langage (p. 145-148)

Signaux : un terme qui résume quelque chose de compliqué ; une correction diplomatique de votre vocabulaire ; l'air perplexe qui disparaît quand vous employez une certaine phrase ; un terme utilisé par les experts **et** les développeurs mais absent de la conception.

**Pas** le « les noms sont des objets » : entendre un mot ne donne qu'une **piste**, à tailler par la conversation.

**Cas de l'`Itinerary`** (p. 146-147) : l'expert demande la date de chargement pour chaque étape ; le développeur répond que c'est dérivable et que « la table est normalisée ». L'expert emploie le mot « itinéraire ». Le développeur objecte que c'est « juste un rapport ». Puis comprend : « cet itinéraire est vraiment le lien entre la réservation et les opérations ». Six bénéfices immédiats : interface du service plus expressive, découplage du moteur de routage et des tables, relation claire entre deux applications, duplication supprimée, logique métier rapatriée dans le domaine, langage élargi.

Critère de réussite : « il y a un changement dans la qualité de la discussion » (p. 145).

### 3.2 Scruter la gêne (p. 148-152)

« L'endroit où creuser, c'est la partie la plus gênante de votre conception » : les procédures compliquées à expliquer, l'endroit où chaque nouvelle exigence ajoute de la complexité.

**Cas des intérêts calculés de travers** (p. 148-152) : le modèle a `Interest Calculator` / `Fee Calculator` et deux historiques de paiement. Le point dur : les paiements qui ne tombent pas à échéance. L'expert corrige le cadrage — « ce ne sont pas des cas particuliers, il y a beaucoup de flexibilité » — puis emploie le mot **accrual** : « nos intérêts gagnés et le paiement sont des écritures tout à fait séparées ». Première tentative rejetée par l'expert : « vous l'avez juste déplacé d'un endroit à un autre ». Puis : « cet agrégat que vous avez ici est un peu **gênant** ».

Le mot « gênant » dans la bouche de l'expert est le signal. Résultat : `Asset` → `Accrual Schedule` (Daily Compound Interest, Monthly Fee) → `Income Accrual` → `Payment`. Cinq gains : vocabulaire enrichi, accumulation et paiement découplés, connaissance du grand livre rapatriée dans le domaine, frais et intérêts réunis sans duplication, extension par nouvelles schedules.

### 3.3 Contempler les contradictions (p. 152)

Deux experts, ou le même expert à deux moments, énoncent des choses logiquement incompatibles. Beaucoup ne sont que des variations de vocabulaire ; « mais il y a un résidu où deux déclarations factuelles semblent se contredire ».

Le modèle est le **paradoxe de Galilée** : la Terre semble immobile, pourtant elle tourne. Tenir les deux énoncés simultanément produit le référentiel inertiel.

Deux précautions : « il n'est pas pratique de réconcilier toutes les contradictions, et ce n'est peut-être même pas souhaitable » (renvoi au ch. 14 : plusieurs contextes peuvent coexister) ; et la contemplation reste utile même sans résolution.

### 3.4 Lire le livre (p. 153)

Le domaine a une littérature. Exemple : la développeuse sans accès à l'expert trouve l'**accrual basis accounting** dans un ouvrage de comptabilité et n'a plus à réinventer la discipline.

Deux règles : toujours distiller avec les experts *de votre* problème ; et reconnaître ce que la lecture n'a pas résolu (dans l'exemple, les « Calculators » survivent, la connaissance des grands livres reste hors du domaine).

Effet secondaire sous-estimé : l'expert, voyant un développeur s'intéresser au métier, répond ensuite avec empressement.

### 3.5 Essayer, encore (p. 154)

« Je peux suivre une demi-douzaine de pistes en conversation avant d'en trouver une qui semble assez claire pour être essayée. Je finirai par remplacer celle-là au moins une fois. » Chaque changement intègre un insight ; chaque refactoring laisse le design plus souple pour le suivant.

« Essayer d'éviter les faux pas en conception aboutira à un résultat de moindre qualité parce qu'il sera fondé sur moins d'expérience » (p. 155).

---

## 4. Contraintes explicites (p. 155)

Une contrainte est une catégorie de concept à part entière. Extraire une règle dans une méthode au nom révélateur (`constrainedToCapacity(volume)`) la rend discutable et lui donne de la place pour grandir (p. 156).

**Trois signaux qu'une méthode ne suffit plus** :
1. évaluer la contrainte exige des données étrangères à la définition de l'objet ;
2. des règles liées apparaissent dans plusieurs objets, forçant la duplication ou un héritage artificiel ;
3. la contrainte est proéminente dans le domaine mais cachée dans du code procédural.

Alors : la factoriser en objet explicite, avec les invariants écrits (`{sum(cargo.size) < voyage.capacity * 1.1}` pour le surbooking).

---

## 5. Les processus comme objets du domaine (p. 157)

Avertissement préalable : « nous ne voulons pas faire des procédures un aspect proéminent de notre modèle ». Il s'agit des processus qui **existent dans le domaine**.

Deux traitements : un SERVICE de domaine (algorithme complexe encapsulé) ou un objet à part entière quand plusieurs façons d'exécuter le processus existent (chaque variante devient une STRATEGY).

**Le critère, à retenir tel quel** :
> « Est-ce quelque chose dont les experts du domaine parlent, ou est-ce juste une partie du mécanisme du programme informatique ? » (p. 157)

---

## 6. SPECIFICATION (p. 157-169)

### Problème

Une méthode de test simple (`isOverdue`) devient `isDelinquent`, puis gère les délais de grâce, l'historique de paiement, les politiques par ligne de produit. « La clarté d'Invoice comme demande de paiement sera bientôt perdue dans la masse même du code d'évaluation des règles » (p. 157). La refactorer vers la couche application est **pire** : « les règles ont été séparées de la couche domaine, laissant derrière un objet de données mort ».

### Définition

> « Une SPECIFICATION énonce une contrainte sur l'état d'un **autre** objet, qui peut ou non être présente. […] Une SPECIFICATION peut tester n'importe quel objet pour voir s'il satisfait les critères spécifiés » (p. 158).

**Therefore (p. 159)** : créer des VALUE OBJECTS explicites, de type prédicat, à usage spécialisé.

### Les trois usages unifiés (p. 159)

| Usage | Question |
|---|---|
| Validation | L'objet satisfait-il ce qu'on exige de lui ? |
| Sélection | Quels objets de cette collection satisfont le critère ? |
| Construction à la demande | Construire un objet qui satisfera le critère |

« Ces trois usages sont les mêmes sur le plan conceptuel. » Sans le pattern, la même règle apparaît sous des habillages différents, voire contradictoires.

### Rapport à l'invariant — distinction à ne pas confondre

| | Invariant | SPECIFICATION |
|---|---|---|
| Qui le porte | L'objet lui-même | Un objet séparé |
| Qui le fait respecter | L'objet, à chaque opération | Personne : elle **constate** |
| Portée | Son propre état | L'état d'un **autre** objet |
| Page | 156, 179 | 158 |

Un `Bucket` garantit `{contents <= capacity}` ; une SPECIFICATION dit si un candidat satisfait un critère, sans le modifier.

### Extension déclarative (p. 193-199, détaillée dans `04`)

Les prédicats sont **clos** sous `and`, `or`, `not` : on peut les combiner sans introduire de concept nouveau. C'est là que la SPECIFICATION rejoint CLOSURE OF OPERATIONS.

### Coût, à ne pas oublier

Une implémentation trop élaborée « a produit des millions d'objets très fins qui ont contribué à plomber le système » (p. 196). Règle : n'implémenter que les opérateurs réellement nécessaires ; `and` suffit souvent.

---

## Checklist — appliquer cette partie

- [ ] Chaque terme du métier employé par les experts existe-t-il dans le code ou le glossaire ?
- [ ] La zone la plus pénible du code a-t-elle été examinée pour un concept manquant (plutôt que refactorée mécaniquement) ?
- [ ] Les règles métier sont-elles nommées, ou cachées dans des `if` et des requêtes ?
- [ ] Les contraintes proéminentes du domaine sont-elles des objets, ou du code procédural ?
- [ ] Les processus modélisés sont-ils ceux dont parlent les experts, ou des détails d'implémentation ?
- [ ] Une règle de sélection et une règle de validation identiques sont-elles exprimées une seule fois ?
- [ ] Le modèle proposé tient-il dans une phrase que l'expert peut répéter ?
