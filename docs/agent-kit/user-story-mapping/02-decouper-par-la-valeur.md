# Découper par la valeur — gâteau, cailloux, et qui casse quoi

Chapitres 10 à 12 (p. 131-166), avec un renvoi au chapitre 4 pour la règle « une tranche n'est pas une release ». Trois questions distinctes, souvent confondues : quelle est la bonne **taille** d'une story ? quel **geste** la réduit ? et **qui** mène la conversation qui la réduit ?

## 1. Le gâteau : deux règles, pas une

Patton raconte sa pâtissière, Sydnie, à qui il commande un gâteau d'anniversaire (p. 131). La métaphore porte deux règles différentes, et les confondre est l'erreur la plus fréquente.

### Règle A — si la solution coûte trop cher, changer de solution

> « If the story describes a solution that's too expensive, consider a different solution that helps you reach the goal. » (p. 134)

Ce n'est pas une découpe : c'est un changement d'option. Un gâteau à trois étages hors budget peut devenir une tarte. Patton renvoie au chapitre 7 : revenir au problème et au résultat, puis considérer d'autres alternatives (p. 134).

### Règle B — si la solution est abordable mais grosse, la découper

> « If the story describes a solution that's affordable but big, break it into smaller parts that allow you to evaluate and see progress sooner. » (p. 134)

La justification est double : les financeurs voient des progrès plus tôt, et l'équipe peut évaluer des parties avant la fin (p. 134).

**Test de tri** : avant de sortir le couteau, demander si le problème est le **coût** ou la **taille**. Découper une solution trop chère produit plusieurs morceaux encore trop chers.

## 2. Ne pas découper comme un gâteau

La métaphore casse volontairement au milieu du chapitre, et c'est la partie utile :

> « Most people break down software the same way. Instead of just a little user interface, a little business logic, and a little database interaction, there's lots of each. » (p. 134)

Le résultat de cette découpe « logique » : des semaines de front-end, des semaines de logique métier, des semaines de base de données — et rien à goûter avant la fin (p. 134-135).

> « Don't break down big things into big plans. Break big things into small things with small plans. » (p. 135)

La bonne unité est le **cupcake** : chaque pièce est livrable et contient un peu de chaque ingrédient — « a little sugar, a little flour, an egg or two » (p. 135). Autrement dit : une coupe **verticale**, pas une coupe par couche.

> « With software, the cupcakes are portions of working software that allow users to evaluate if they can effectively complete a user task. » (p. 136)

Et la formule à retenir pour la revue de découpe :

> « You can deliver half a baked cake, not a half-baked cake. » (p. 136, citant Luke Hohman)

Une demi-tranche cuite se goûte ; une tranche à moitié cuite, non. La différence n'est pas la taille, c'est la **complétude de l'expérience**.

**Note d'extraction** : la figure 1 de la page 136 (le gâteau de mariage de Mary Treseler) est une image, absente du texte. La prose seule est citée.

## 3. Trois tailles, trois interlocuteurs

Le chapitre 11 commence par la phrase qui désarme les débats sur « la bonne taille » :

> « A right-sized story from a user's perspective is one that fulfills a need. » (p. 137)

Puis Patton en ajoute deux autres, et refuse de choisir :

| Point de vue | Définition | Page |
|---|---|---|
| Utilisateur | une story qui **accomplit un besoin** | p. 137 |
| Équipe de développement | une story qui prend **quelques jours** à construire et tester | p. 138 |
| Entreprise | une story qui aide à atteindre un **résultat d'affaires** | p. 138 |

> « The right size is the size that's relevant to the conversation you're having. » (p. 138)

C'est la phrase qui empêche l'erreur classique : imposer la taille « quelques jours » à une conversation de cadrage produit. Un besoin utilisateur n'a pas à tenir en trois jours ; c'est la **story de développement** qui doit y tenir, et elle est obtenue par découpe, pas par reformulation du besoin.

Règle de terrain donnée au passage : « A good rule of thumb is to break down stories to something that takes a couple of days to build and test. » (p. 138)

## 4. Les cailloux : le vocabulaire ne fait pas la découpe

> « Think of stories like rocks. » (p. 139)

Un gros caillou se casse en cailloux, qui se cassent en cailloux plus petits — et à chaque taille, c'est encore un caillou (p. 139-140). Le vocabulaire (`boulder`, `pebble`, `epic`, `theme`) sert à **parler**, pas à décider.

Deux définitions données :

> « An epic is a story that we expect is large, and know needs to be broken down. » (p. 141)

> « Use the term theme to describe a group of stories that it's useful to group together. » (p. 142)

Et un avertissement social, qui vaut comme règle de communication :

> « If you are a team member, don't use the term epic as a stick to reprimand someone else. » (p. 141)

Dire à un demandeur que « ce n'est pas une story, c'est un epic » est une faute de conversation : l'epic est peut-être exactement la bonne taille du point de vue du métier ou de l'utilisateur (p. 141). Le désaccord porte sur **qui parle**, pas sur la validité du besoin.

> « Conversations are one of the best tools for breaking down big stories. » (p. 140)

Conséquence dure pour un skill : la découpe n'est pas une opération de traitement de texte sur un ticket. Si personne n'a parlé, il n'y a pas eu de découpe — seulement un redécoupage de libellés.

## 5. Le cycle complet, et où la découpe intervient

Patton décrit un enchaînement en quatre temps (p. 143-154). Chaque étape a son propre geste de découpe, et l'erreur est de vouloir tout casser d'un coup à l'entrée.

### a. Opportunité — décider d'avancer ou de jeter

> « Use opportunity discussions to agree the problem is worth solving—to make a go-forward or trash decision. » (p. 144)

Le « go » ne veut pas dire « on construit » : il veut dire « on creuse » (p. 144). Un « non » poli s'appelle *trash*, et tuer une opportunité médiocre tôt se célèbre (p. 144).

### b. Discovery — trouver une solution petite et viable

Cinq questions à creuser (p. 145) : qui sont les clients et utilisateurs, comment ils font aujourd'hui sans la solution, ce qui changerait pour eux, à quoi ressemblerait la solution, combien de temps elle prendrait.

> « Use discovery conversations and exploration to find a small, viable solution. » (p. 145)

C'est ici que la découpe est la plus rentable : tout ce qui peut être jeté ou repoussé l'est avant d'entrer dans un backlog de release (p. 146). Un *spike* — travail dont le but explicite est d'apprendre, sans garantie de livrer — se décrit lui aussi comme une story (p. 146).

### c. Delivery — découper au plus fin, en continu

> « Delivery will move fastest and most effectively if we can keep breaking down those pieces into the smallest parts possible—keeping in mind that every part still needs to be something we can build and learn from. » (p. 146)

L'atelier de story (*story workshop*) est la « dernière meilleure conversation » : on y arrête les critères d'acceptation, et c'est là qu'on découvre que la story est trop grosse (p. 147-148).

> « Plan to have lots of frequent, ad hoc story conversations every day. » (p. 148)

### d. Évaluation — trois échelles, trois publics

| Échelle | Question | Page |
|---|---|---|
| Équipe | qualité, plan, façon de travailler | p. 150 |
| Utilisateurs et clients | « est-ce assez pour tester et apprendre ? » | p. 151 |
| Parties prenantes | progrès vers la solution viable minimale | p. 152 |

> « Learn by testing meaningful chunks of working software with customers and users. » (p. 151)

Le seuil pratique : *enough* signifie généralement un écran entier ou un enchaînement d'écrans qui permet à un utilisateur d'accomplir une tâche ou d'atteindre un but significatif (p. 151).

Puis :

> « Use metrics and face time with users to really learn if your target outcomes were met. » (p. 154)

**Point souvent oublié** : après la release, le cycle ne s'arrête pas. Les enseignements retournent au début du modèle (p. 154).

## 6. Qui casse les cailloux

Le chapitre 12 attaque une croyance répandue : qu'une seule personne — le *product owner* — écrive les stories et mène toutes les conversations. Patton donne deux raisons (p. 155) :

1. il y a trop de conversations pour une personne, qui devient un goulot ;
2. une personne n'apporte ni l'expertise ni les points de vue nécessaires.

> « Requiring a single product owner to write all of the stories and be present for all story conversations doesn't work. » (p. 155)

Mais il refuse aussitôt l'excès inverse, le *design by committee* (p. 156) : quand les ressources manquent, un comité compromet et produit ce que personne ne voulait. Le PO reste responsable de la décision.

> « Design by community is not design by committee…design is never democratic. » (p. 156, citant Leisa Reichelt)

### Le triangle valuable-usable-feasible

Repris de Cagan (p. 156) : la solution est à l'intersection de ce qui est **précieux** pour l'entreprise et les clients, **utilisable** par les utilisateurs, et **faisable** avec le temps et les outils disponibles. Aucune personne seule ne couvre les trois ; d'où une petite équipe de découverte de **deux à quatre personnes** (p. 157).

> « A small, cross-functional team led by a product owner orchestrates product discovery work. » (p. 157)

Le mot *triad* désigne les trois **préoccupations**, pas trois corps : on le voit employé pour deux, trois ou quatre personnes (p. 158).

### Les three amigos

Pendant l'atelier de story, trois rôles suffisent (p. 159-160) :

| Amigo | Ce qu'il apporte | Page |
|---|---|---|
| Développeur | ce qui est faisable, sur le code réel | p. 160 |
| Testeur | les « what about », ce qui peut mal tourner | p. 160 |
| Produit / UX / BA | pour qui, pourquoi, à quoi ça ressemble | p. 160 |

C'est dans cette conversation que sortent les critères d'acceptation, la meilleure estimation, et souvent la décision de découper en stories de **un à trois jours** (p. 161).

## 7. Ce que ces chapitres interdisent

| Geste | Pourquoi | Page |
|---|---|---|
| Découper par couche technique | Rien n'est évaluable avant la fin | p. 134-135 |
| Appeler « story » un besoin et exiger qu'il tienne en 3 jours | Confond les trois points de vue | p. 137-138 |
| Découper tout le backlog d'avance | Voir ch. 17 : le backlog se remplit de petits cailloux qui volent partout | p. 240 |
| Confier toutes les conversations au PO | Goulot et perte d'expertise | p. 155 |
| Décider en comité | Compromis que personne ne veut | p. 156 |
| Livrer chaque tranche technique | Ce ne sont pas des releases, ce sont des jalons | p. 56 |

## 8. Ce que ces chapitres laissent ouvert

- **Quel geste pour quel type de story ?** Patton donne des exemples, pas un arbre de décision ; le chapitre 16 en ajoute un (Good-Better-Best), sans les articuler formellement.
- **Combien de tranches ?** Aucun nombre. Le rythme dépend du cycle et du risque.
- **Comment mesurer qu'une tranche est « assez » ?** Renvoi aux métriques et aux entretiens, sans méthode (p. 151-154).
