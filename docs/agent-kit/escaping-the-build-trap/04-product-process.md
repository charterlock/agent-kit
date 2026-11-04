# Partie IV — Le processus de product management

## 16. Le Product Kata

Le Product Kata est le processus systématique qui apprend aux PM à aborder la construction du point de vue de la **résolution de problème** — répété comme un kata d'arts martiaux jusqu'à devenir une seconde nature (p. 97). Il adapte l'*Improvement Kata* de Toyota au produit (p. 76-77).

Il descend la chaîne stratégique : intention stratégique → évaluer l'état courant → problème à résoudre → **initiative produit** ; puis l'initiative se décompose en **options** mesurées par un **objectif d'équipe** à l'horizon de chaque release (p. 98).

Les six questions du kata (p. 98) :

1. Quel est le but ?
2. Où en sommes-nous par rapport à ce but ?
3. Quel est le plus gros problème ou obstacle qui m'empêche de l'atteindre ?
4. Comment essayer de résoudre ce problème ?
5. Qu'est-ce que je m'attends à voir (hypothèse) ?
6. Que s'est-il réellement passé, et qu'a-t-on appris ?

On répond à 1-4 pour planifier, on réfléchit sur 5-6 pour décider de recommencer. Ces questions traversent les trois phases : **exploration de problème, exploration de solution, optimisation de solution** (p. 99).

**Le contexte décide de l'outil** (p. 99). Ne pas sur-designer ce qui n'est pas cœur de la proposition de valeur (conseil de Brian Kalma, ex-Zappos) : si quelqu'un a déjà résolu le problème par une best practice, implémentez-la et itérez ; réservez l'expérimentation lourde à ce qui fait ou défait votre proposition (p. 99). Le but n'est pas de tout shipper — « le mieux que vous puissiez faire, c'est tuer les mauvaises idées. Moins de features, c'est mieux » (p. 99).

## 17. Comprendre la direction et poser les métriques

Avant d'expérimenter, il faut quantifier l'initiative et la relier au revenu : Marquetly a chiffré le problème (55 % de partants pour manque de contenu, churn de 180 k$/mois) avant d'écrire son initiative « augmenter le contenu → doubler l'acquisition et monter la rétention à 70 % → +8 M$/an » (p. 101-102).

**Métriques produit** (p. 104-107) :

- **Vanity metrics** : brillantes mais inactionnables (nombre d'utilisateurs, de pages vues, de logins). On les rend actionnables en ajoutant une **composante temps** (p. 105).
- **Métriques output** (features livrées, story points) : productivité, pas produit — elles ne relient pas le travail au business (p. 105).
- **Pirate Metrics (AARRR)** : Acquisition, Activation, Retention, Referral, Revenue — le cycle de vie de l'utilisateur en entonnoir (p. 105). L'ordre se réordonne pour un B2B à force de vente.
- **HEART** : Happiness, Engagement, Adoption, Retention, Task success — ajoute la satisfaction et l'usage (p. 106).

**Un système de métriques, pas une seule** : une métrique unique se joue. Marquetly doit surveiller la rétention pendant qu'il pousse l'acquisition — ce que Perri appelle des **paires mutuellement destructrices** (p. 107). Et il faut des **leading indicators** (activation, bonheur, engagement) actionnables maintenant, car la rétention est un **lagging indicator** qu'on ne peut pas corriger avant des mois (p. 107). Une plateforme de mesure (Amplitude, Mixpanel, Pendo, Intercom, Google Analytics) est un prérequis d'une entreprise product-led (p. 107).

## 18. Exploration de problème

La recherche générative sert à **trouver le problème** ; l'évaluative (usability testing) vérifie si on peut *utiliser* une solution, pas si elle résout un problème (p. 111). On va à la source du problème client, on observe, on interroge le contexte.

- **Le piège** : prétendre que le problème est le manque d'une feature. « Quel problème résolvez-vous ? — Nos utilisateurs n'ont pas de dashboards personnalisés. — Donc votre solution ? — Des dashboards. » (p. 112). Derrière un même « dashboard », trois problèmes différents → trois builds différents.
- **Tomber amoureux du problème, pas de la solution** : Josh Wexler, « personne ne veut s'entendre dire que son bébé est laid ». Tuez les mauvaises idées avant d'y être accroché (p. 113).
- **Les utilisateurs ne veulent pas d'une app** : le cas du mentorat « à la Tinder » invalidé dès les premiers entretiens (« Eww, non ») — tester la désirabilité tôt aurait économisé des mois de dev (p. 113-114).
- **Contourner la bureaucratie** : l'anecdote Chris Matts — remonter la chaîne jusqu'à trouver qu'aucune règle n'interdisait de parler aux clients, il fallait juste remplir un formulaire (p. 114). En B2B, utilisez les account managers comme « espions de recherche ».
- **Ce n'est pas au client de résoudre son problème** : quand il dit « je veux un bouton », demandez pourquoi. C'est votre travail de poser les bonnes questions (p. 115).

Le cas Marquetly est la démonstration du kata : l'équipe croyait que le problème était « faire entrer le contenu dans le système », jusqu'à ce qu'une expérience concierge révèle que le vrai problème était **créer les vidéos** (les enseignants passaient 80 h à monter, et ne publiaient pas) (p. 116-117).

## 19. Exploration de solution

Trois expériences « construire pour apprendre, pas pour gagner » (p. 120-126) :

- **Concierge** : délivrer le résultat **manuellement**, sans ressembler au produit final. Rapide, sans code, boucles d'apprentissage serrées ; idéal B2B. Ne scale pas, par nature coûteux en main-d'œuvre (p. 120-122).
- **Wizard of Oz** : le produit **ressemble** au vrai, mais le backend est manuel. Zappos a validé la vente de chaussures en ligne avec Nick qui achetait et expédiait lui-même (p. 122-124). Ne pas le laisser vivre trop longtemps : il reste manuel.
- **Concept testing** : montrer le concept le plus léger possible (landing page, wireframe, vidéo) pour jauger la réaction. Dropbox a levé ses fonds avec une vidéo de démo sans produit (p. 124-125). Pour le rendre évaluatif, il faut un **ask** — un engagement monétaire, en temps, ou un email.

**Quand ne pas expérimenter lourd** : si le problème et la solution sont connus (un bouton manquant), implémentez et mesurez ensuite ; n'ajoutez pas un A/B test inutile (p. 125). Les **prototypes** servent à tester un flow, pas à valider un problème (p. 126).

**Sur le MVP** : « le minimum d'effort pour **apprendre** » — pas « ce qu'on a bâti dans la première release ». Perri a cessé d'utiliser le terme, trop galvaudé, et parle de *solution experimentation* (p. 121).

**Industries complexes et produits internes** : il n'y a pas d'excuse pour ne pas apprendre. GiveVision a simulé ses lunettes pour malvoyants avec un téléphone Android imprimé en 3D au lieu d'attendre six mois de fabrication (p. 126-129). Les outils internes se traitent comme n'importe quel produit — l'auteure a appris à ses dépens qu'une file d'attente d'utilisateurs à son bureau, c'était « sur toi, pas sur eux » (p. 129-130).

## 20. Construire et optimiser la solution

Le choix **build / partner / buy** : Karen (VP) a tranché pour racheter l'éditeur de montage vidéo plutôt que construire un an ou licencier sans ROI (p. 130, 133-134).

- **North Star** : un document qui explique le produit de façon visualisable — le problème, la solution proposée, les facteurs de succès, les outcomes visés. Pas un plan d'action ; il évolue (p. 136).
- **Story mapping** (Jeff Patton) : décomposer le travail et aligner l'équipe autour du but, puis réduire au périmètre de la version 1 (p. 136).
- **Cost of Delay** (Reinertsen) : « la seule chose à quantifier ». Une valeur numérique qui combine urgence et valeur ; la priorisation devient un problème d'optimisation scope × valeur × délai (p. 137-139). Matrice qualitative urgence × valeur (p. 138).

**La vraie Definition of Done** : on a fini de développer une feature **quand elle a atteint ses objectifs**, pas quand elle est livrée. « Version 2 est le plus gros mensonge du développement logiciel » (Gothelf, p. 139). La version 1 est une hypothèse : posez les critères de succès **avant** le lancement, mesurez et itérez ; soyez prêt à rollback si les objectifs ne sont pas atteints (p. 139).
