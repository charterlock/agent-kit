# Partie I — Langage et modèle (p. 12-48)

Trois patterns, un seul mécanisme : le modèle doit être **dit**, **écrit dans le code** et **manié par ceux qui codent**. Aucun ne fonctionne sans les deux autres.

---

## 1. Domaine, modèle, diagramme

- **Domaine** : « le champ auquel l'utilisateur applique le programme » (p. 12). Rarement informatique.
- **Modèle** : « une forme de connaissance sélectivement simplifiée et consciemment structurée » (p. 12). Ce n'est **pas** un diagramme, ni la connaissance brute de l'expert : c'est une abstraction choisie **pour son utilité** (p. 13).
- Un modèle sert trois choses (p. 13) :
  1. dicter la forme du design du cœur du logiciel ;
  2. être la colonne vertébrale d'un langage commun à toute l'équipe ;
  3. être de la connaissance distillée, la façon dont l'équipe a structuré le savoir du domaine.

**Conséquence opératoire** : un diagramme, un document ou un glossaire qui ne change ni le code ni les conversations n'est pas le modèle. « Le modèle n'est pas le diagramme » (p. 32, 292).

---

## 2. Knowledge crunching (p. 15-23)

Le récit fondateur (PCB) donne la méthode concrète : dessiner pendant les discussions, dérouler des scénarios à voix haute avec les objets du modèle, faire corriger par l'expert, coder un prototype minimal pour fermer la boucle.

**Cinq facteurs de réussite, énoncés par l'auteur** (p. 18-19) :
1. lier modèle et implémentation **le plus tôt possible** ;
2. cultiver un langage fondé sur le modèle ;
3. un modèle **riche en connaissance** : les objets portent du comportement et font respecter des règles ;
4. un modèle **distillé** : on ajoute des concepts, mais on en **abandonne** aussi ;
5. traiter les discussions comme des « laboratoires du modèle ».

**Deux pratiques explicitement condamnées** (p. 19) :
- le **waterfall** des analystes : « la connaissance s'écoule dans une seule direction, mais elle ne s'accumule pas » ;
- l'**itération sans abstraction** : on livre des fonctionnalités utiles, mais le logiciel n'atteint jamais le stade où « de puissantes fonctionnalités nouvelles se déploient comme des corollaires des anciennes ».

**Normalité de l'échec partiel** : la fonctionnalité qui a lancé le projet (probe simulation) a été abandonnée en cours de route ; le modèle initial du fret (navires, conteneurs) a été retourné en « transferts de responsabilité » (p. 20, 23). « Le knowledge crunching est une exploration, et vous ne pouvez pas savoir où vous aboutirez » (p. 23).

**Ce qu'un agent doit en retenir** : ne pas figer un modèle avant d'avoir déroulé des scénarios réels ; accepter de supprimer un concept devenu inutile ; ne jamais présenter un modèle initial comme définitif.

---

## 3. UBIQUITOUS LANGUAGE (p. 25-30)

**Problème** : experts et développeurs se traduisent mutuellement. « La traduction est toujours inexacte et masque les décrochages de compréhension » (p. 25). Les quelques bilingues deviennent des goulets d'étranglement ; les mêmes mots finissent par désigner des choses différentes (**faux cognats**) et le logiciel ne s'assemble plus.

**Therefore (p. 26)** :
> Utiliser le modèle comme colonne vertébrale d'un langage. Engager toute l'équipe à l'employer sans relâche, à l'oral comme dans le code, les diagrammes et les documents. Aplanir les difficultés en essayant des formulations alternatives — qui reflètent des modèles alternatifs — puis refactorer le code (classes, méthodes, modules) pour s'y conformer.

**Règles dérivées** :
- Le langage sert **d'abord à parler**, ensuite à écrire. Le « modeling out loud » (p. 29) est l'outil : décrire un scénario à voix haute avec les objets du modèle révèle les aspérités.
- Un terme utilisé par les experts mais absent de la conception est une **opportunité**, pas un détail (« itinéraire », p. 146).
- **Un seul langage par équipe.** « Il ne faut pas protéger les experts métier du modèle » : « si des experts métier sophistiqués ne comprennent pas le modèle, c'est qu'il y a quelque chose qui ne va pas avec le modèle » (p. 30).
- Les dialectes techniques sont des **extensions** du langage, jamais des vocabulaires concurrents pour le même domaine (p. 30).

**Documents et diagrammes (p. 31-34)** — deux critères seulement :
1. un document ne doit pas refaire ce que le code fait déjà bien ;
2. il doit être **impliqué dans le projet** : si ses termes n'apparaissent ni dans les conversations ni dans le code, il ne sert à rien. On l'archive ; on ne le maintient pas « par discipline ».

Rejets explicites : le diagramme UML exhaustif (« à la fois trop complet et trop incomplet », p. 32), la génération de code depuis l'UML (« chaque tentative que j'ai vue a été contre-productive », p. 32), l'idée que le code parle de lui-même (« un nom de méthode peut être ambigu, trompeur, ou périmé », p. 33).

---

## 4. MODEL-DRIVEN DESIGN (p. 37-40)

**Deux échecs symétriques** (p. 37) : un beau modèle d'analyse jamais relié au code ; un code construit sans modèle. « Le produit final de ces deux processus était très similaire » : illisible, inmaintenable, sans intention.

**Problème** : le modèle d'analyse séparé est **abandonné dès le début du codage**, et la seconde passe se fait sans discipline. Le fossé est « mortel » : l'insight de l'analyse ne nourrit pas le design, et réciproquement (p. 38-39).

**Therefore (p. 39)** :
> Concevoir une portion du système de façon à refléter le modèle **de manière très littérale**, pour que le mapping soit évident. Revisiter le modèle et le modifier pour qu'il s'implémente naturellement. Exiger **un modèle unique** qui serve bien les deux fins. Avoir un modèle, et lier l'implémentation servilement à lui.

**Trois conséquences** :
- Si un nouveau langage apparaît pendant l'implémentation, **le modèle a changé** : le changement doit revenir dans la discussion (p. 40).
- Le modèle doit être **façonné pour l'implémentation** : un modèle impraticable se remplace, il ne se force pas.
- Le design devient le document : les lignes de découpe conceptuelles sont aussi les lignes de refactoring.

**Paradigmes (p. 40-42)** : le pattern exige une correspondance littérale, donc un paradigme de modélisation outillé. L'objet convient ; Prolog convient à la logique ; le procédural ne capture pas les aspects actifs du domaine — sauf domaines mathématiques où les fonctions *sont* le concept.

**Exemple canonique : le « bus » du PCB (p. 41-45)**. Les ingénieurs écrivaient des scripts qui inféraient un concept (le bus) par tri de chaînes et convention de nommage. « Ce qu'ils essayaient de faire, c'était compléter le modèle de domaine de l'outil avec le concept de bus » (p. 43). Le design model-driven rend `Bus` explicite, avec `AbstractNet.assignRule()` et `Net.assignedRules()` qui agrège les règles du bus. Le test porte sur le concept, pas sur la convention de nommage. Bilan : les scripts passent à l'échelle jusqu'à vingt opérations, pas au-delà.

**« Letting the bones show » (p. 45-46)** : quand le modèle reflète les préoccupations réelles des utilisateurs, on peut exposer le modèle dans l'interface. L'exemple des favoris d'Internet Explorer (un favori = un fichier de raccourci) montre le coût d'un modèle caché : messages d'erreur incompréhensibles, données modifiées silencieusement.

---

## 5. HANDS-ON MODELERS (p. 47-48)

**Thèse** : « le développement logiciel est tout entier du design » ; séparer modélisation et programmation casse le MODEL-DRIVEN DESIGN.

**Récit** : un modélisateur à qui l'on interdit de coder produit un « beau modèle cœur » qui ne sera jamais mis au travail, pour deux raisons — l'intention se perd dans la transmission des détails (« l'effet global d'un modèle peut être très sensible aux détails »), et les implications de performance ne remontent que des mois plus tard, trop tard.

**Therefore (p. 48)** :
> Toute personne technique qui contribue au modèle doit passer du temps à toucher le code. Toute personne responsable de modifier le code doit apprendre à exprimer un modèle à travers le code. Chaque développeur participe à la discussion sur le modèle et a des contacts avec les experts métier.

Formule à retenir : « Les programmeurs sont des modélisateurs, que cela plaise ou non » (p. 48).

---

## Signaux d'alerte — Partie I

| Signal observé | Ce que le livre en dit | Page |
|---|---|---|
| Le modèle vit dans un document, pas dans le code | Dichotomie analyse/design ; le modèle sera abandonné | 38 |
| Deux personnes emploient le même mot différemment | Faux cognat, « plus insidieusement nuisible » | 241 |
| Les experts ne comprennent pas les diagrammes | « Le modèle n'est pas juste ou n'est pas bien exprimé » | 141 |
| Un diagramme contient tous les objets du code | Personne ne voit la forêt derrière les arbres | 32 |
| Un développeur doit lire l'implémentation pour utiliser une classe | La valeur de l'encapsulation est perdue | 172 |
| Un concept n'existe que sous forme de script ou de requête | Le modèle est incomplet, pas l'outil | 43 |
| Un modèle « parfait » sur papier n'est pas implémentable | Il faut chercher un autre modèle, pas forcer celui-là | 39 |

## Ce que la Partie I interdit de faire

- Produire un glossaire ou un diagramme sans effet sur le code.
- Traiter un modèle comme définitif une fois validé par les experts.
- Livrer une fonctionnalité « parce que c'est plus simple » quand elle cache une règle métier dans une clause de garde (p. 22).
- Confondre un modèle explicatif (pédagogique) avec le modèle de design (p. 34).
