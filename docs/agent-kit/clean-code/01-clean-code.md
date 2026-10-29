# Chapitre 1 — Clean Code (p. 1-16)

Le chapitre d'ouverture ne donne aucune technique : il construit la conviction. Martin y affirme que le code ne disparaîtra pas, raconte ce que coûte le désordre, puis fait parler six programmeurs reconnus pour cerner ce que « propre » veut dire. La thèse est double : le désordre n'est pas un accident de jeunesse mais une faute professionnelle, et la propreté n'est pas un supplément esthétique mais le seul moyen d'aller vite. Le chapitre installe aussi une posture : ce livre est une école de pensée, pas une vérité absolue. Ce qui suit — nommage, fonctions, classes, tests — n'aura de sens qu'après cette double conviction.

---

## 1. There Will Be Code (p. 2)

L'objection est contemporaine de 2008 et rejouée à chaque vague d'abstraction : le code ne serait plus le sujet, il faudrait s'occuper des modèles et des exigences ; bientôt tout serait généré, les programmeurs deviendraient inutiles, les gens du métier produiraient les programmes à partir de spécifications.

La réfutation est une thèse sur la nature des exigences, pas une préférence de métier :

> We will never be rid of code, because code represents the details of the requirements. (p. 2)

Les détails ne peuvent être ni ignorés ni abstraits indéfiniment : il faut les spécifier. Et spécifier au degré de précision qu'une machine peut exécuter, c'est programmer ; une telle spécification **est** du code.

Martin accorde volontiers la prémisse technologique : le niveau d'abstraction des langages montera, le nombre de langages métier (`DSL`) augmentera, et ce sera une bonne chose. Mais les spécifications écrites dans ces langages seront encore du code, soumises aux mêmes exigences de rigueur, d'exactitude et de formalisme.

L'analogie finale vise l'illusion, pas la technique : les partisans de la disparition du code ressemblent aux mathématiciens qui espéreraient une mathématique non formelle. Ils espèrent des machines qui fassent ce qu'on **veut** plutôt que ce qu'on **dit**. Or même les humains, avec toute leur intuition, n'ont pas réussi à construire des systèmes à partir des sentiments vagues de leurs clients. La discipline des exigences a enseigné l'inverse : une exigence bien spécifiée est aussi formelle que du code et peut servir de test exécutable de ce code.

| Affirmation | Ce qu'elle règle | Page |
|---|---|---|
| Le code exprime les détails des exigences | L'idée que modèles et exigences rendraient le code superflu | 2 |
| Spécifier exécutablement, c'est programmer | La frontière entre « concevoir » et « coder » | 2 |
| Les DSL et langages de haut niveau produiront du code | L'espoir d'une disparition par abstraction croissante | 2 |
| Des exigences formelles valent tests exécutables | Le fantasme d'une machine qui devine le besoin | 2 |

---

## 2. Bad Code (p. 3-4)

### La prémisse « fragile »

Le chapitre s'ouvre sur une citation de la préface de Kent Beck à *Implementation Patterns* : le livre repose sur la prémisse « plutôt fragile » que le bon code compte. Martin refuse le qualificatif et retourne l'argument : c'est l'une des prémisses les plus robustes du métier, et nous le savons parce que nous avons si longtemps dû composer avec son absence.

### L'entreprise qui meurt de son code (p. 3-4)

L'histoire est simple et volontairement dépouillée. À la fin des années 1980, une entreprise écrit une application très populaire, achetée par des professionnels. Puis les cycles de version s'allongent, les bugs ne sont plus corrigés d'une version à l'autre, les temps de chargement augmentent, les plantages se multiplient. Martin cesse d'utiliser le produit, et l'entreprise ferme peu après.

Deux décennies plus tard, il rencontre un ancien salarié et demande ce qui s'est passé. La réponse confirme son hypothèse : produit poussé trop vite sur le marché, code laissé dans un désordre massif, fonctionnalités ajoutées les unes après les autres jusqu'à l'ingérabilité. Sa conclusion est une phrase de causalité directe : c'est le mauvais code qui a coulé l'entreprise.

**Ce que l'anecdote établit rhétoriquement** : le mauvais code n'est pas un problème de confort, il est un risque d'existence. **Ce qu'elle n'établit pas** : elle repose sur un souvenir et un témoignage unique, sans mesure ni contre-exemple (voir plus bas).

### « Wading »

Le mot est celui du métier : on « patauge » dans le mauvais code, on se traîne dans un maquis de ronces enchevêtrées et de pièges cachés (p. 3). L'expérience décrite est celle de la recherche d'un indice : on avance dans du code sans signification apparente, en espérant un repère. Le passage passe ensuite du « vous » au « nous » et pose la question qui structure tout le livre : puisque vous avez été gêné par du mauvais code, pourquoi en avez-vous écrit ?

Les réponses proposées sont des pressions, pas des vices : aller vite, la peur de la réaction du chef, la fatigue du programme, le backlog qui exige de souder un module pour passer au suivant. Le constat est collectif : tout le monde a déjà laissé un chantier pour un autre jour, tout le monde a ressenti le soulagement de voir une chose sale fonctionner, tout le monde a promis de revenir nettoyer.

La phrase qui ferme la section est une loi apocryphe, attribuée à LeBlanc :

> Later equals never. (p. 4)

C'est la formule la plus citée du chapitre, et la moins démontrée : elle nomme une régularité d'expérience, pas un théorème.

| Élément | Fonction dans l'argument | Page |
|---|---|---|
| Citation de Beck | Poser la thèse à réfuter : le bon code compterait, mais à peine | 3 |
| Histoire de l'entreprise | Donner un coût existentiel au désordre | 3-4 |
| « Wading » | Nommer l'expérience quotidienne du lecteur | 3 |
| Liste des excuses | Transformer l'accusation en diagnostic partagé | 3 |
| Loi de LeBlanc | Verrouiller le report comme illusion | 4 |

---

## 3. The Total Cost of Owning a Mess (p. 4)

Le constat est gradué par l'ancienneté : après deux ou trois ans, on a probablement été ralenti par le code malpropre d'autres personnes ; plus longtemps, on a probablement été ralenti par du code malpropre. La description de la trajectoire est précise :

- une équipe très rapide au départ peut, en un an ou deux, avancer à vitesse d'escargot ;
- chaque changement casse deux ou trois autres parties du code ;
- aucun changement n'est trivial ;
- chaque ajout exige de « comprendre » les nœuds et les torsions pour en ajouter d'autres.

Puis vient le point de non-retour : le désordre devient si grand, si profond et si haut qu'il n'est plus nettoyable. La productivité décroît alors asymptotiquement vers zéro. Le management fait la seule chose qu'il peut faire : ajouter des personnes. Or les nouveaux ne connaissent pas le design ; ils ne distinguent pas un changement qui respecte l'intention de conception d'un changement qui la contredit. Et toute l'équipe est sous pression pour livrer davantage. Chacun produit donc plus de désordre, ce qui rapproche encore la productivité de zéro.

**Figure 1-1 — « Productivity vs. time » (p. 4)** : l'image n'est pas restituée par l'extraction, seule la légende subsiste. La prose dit la courbe (décroissance asymptotique vers zéro) ; elle ne donne ni axes, ni unités, ni données.

Le raisonnement a une forme de boucle de rétroaction : le désordre réduit le débit, la réponse au faible débit augmente l'effectif et la pression, ce qui augmente le désordre. C'est cette boucle, et non la malveillance, qui explique l'échec collectif.

| Maillon | Mécanisme | Page |
|---|---|---|
| Ralentissement | Chaque changement casse ailleurs ; rien n'est trivial | 4 |
| Irréparabilité | Le désordre dépasse la capacité de nettoyage | 4 |
| Réponse managériale | Ajout d'effectif non formé au design | 4 |
| Effet retour | La pression produit plus de désordre | 4 |

---

## 4. The Grand Redesign in the Sky (p. 5)

La sortie apparente est la révolte : l'équipe déclare qu'elle ne peut plus travailler dans cette base de code et exige une refonte. Le management cède et autorise « the grand redesign in the sky ». Le mécanisme décrit est un piège de gouvernance, en quatre temps :

1. **Une équipe d'élite** (`tiger team`) est constituée ; tout le monde veut en être, car c'est un projet neuf où l'on peut créer quelque chose de beau.
2. **Les autres** continuent de maintenir l'ancien système — et ce sont eux qui subissent le désordre.
3. **La course** : la nouvelle équipe doit reproduire tout ce que fait l'ancien système, **et** suivre les changements continuels apportés à l'ancien. Le remplacement n'aura lieu qu'à parité fonctionnelle complète.
4. **L'issue** : la course peut durer très longtemps — Martin dit avoir vu dix ans. À l'arrivée, les membres d'origine de l'équipe d'élite sont partis, et les nouveaux réclament une refonte du nouveau système, devenu à son tour un désordre.

La conclusion est un argument de survie, pas de qualité : garder son code propre n'est pas seulement rentable, c'est une question de survie professionnelle (p. 5).

L'intérêt du passage est qu'il ne se contente pas de condamner la réécriture : il décrit **pourquoi** elle échoue, par la contrainte de parité et par la fuite des porteurs de connaissance. La réécriture n'est pas un reset, c'est une course contre un système qui continue de bouger.

---

## 5. Attitude (p. 5-6)

Les symptômes sont posés en questions : des semaines pour un travail de quelques heures ; un changement d'une ligne réparti sur des centaines de modules.

Vient alors la question causale : pourquoi du bon code pourrit-il si vite ? Les explications disponibles sont énumérées puis écartées : exigences changées, plannings trop serrés, managers stupides, clients intolérants, marketeurs inutiles, et autres « nettoyeurs de téléphones ». Le retournement est rhétorique et brutal :

> the fault, dear Dilbert, is not in our stars, but in ourselves. We are unprofessional. (p. 5)

L'argument n'est pas que les contraintes n'existent pas, mais que la responsabilité est partagée autrement : les managers et les marketeurs s'appuient sur les développeurs pour promettre et s'engager ; les utilisateurs comptent sur eux pour valider l'insertion des exigences dans le système ; les chefs de projet comptent sur eux pour établir le planning. Les développeurs sont donc « profondément complices » de la planification, et responsables des échecs, en particulier de ceux qui touchent au code.

### L'objection du licenciement

« Si je ne fais pas ce que dit mon manager, je serai viré. » Réponse : probablement pas. La plupart des managers veulent la vérité et du bon code, même lorsqu'ils sont obsédés par le planning. Défendre le planning avec passion fait partie de leur poste :

> It's your job to defend the code with equal passion. (p. 6)

### L'analogie médicale

Un patient exigerait que le chirurgien cesse de se laver les mains, par gain de temps. Le patient est le client, et pourtant le médecin doit refuser : il en sait plus sur le risque d'infection. Céder serait non professionnel, voire criminel.

La note de bas de page (p. 6) donne le précédent historique : en 1847, Ignaz Semmelweis recommande le lavage des mains aux médecins ; la recommandation est rejetée parce que les médecins seraient trop occupés pour se laver entre deux patients. L'analogie est donc doublement chargée : elle oppose expertise et demande du client, et elle rappelle qu'un refus collectif peut durer malgré la preuve.

| Obstacle allégué | Réponse du chapitre | Page |
|---|---|---|
| Exigences instables | Ne dispense pas de défendre le code | 5 |
| Planning trop serré | Le planning est défendu par le manager, le code par vous | 6 |
| Managers incompétents | Ils dépendent de vos informations | 5-6 |
| Risque de licenciement | Peu probable ; la plupart veulent la vérité | 6 |
| Le client exige | L'expertise prime sur la demande (analogie médicale) | 6 |

---

## 6. The Primal Conundrum (p. 6)

Le conflit de valeurs est énoncé sans détour : tout développeur ayant quelques années d'expérience sait que les désordres passés ralentissent ; tout développeur ressent la pression d'en produire pour tenir les délais. Le résumé est une formule en chiasme :

> they don't take the time to go fast! (p. 6)

La résolution consiste à déclarer fausse la seconde moitié du conundrum. On ne tiendra pas le délai en salissant : le désordre ralentit **immédiatement** et fait manquer l'échéance. La seule manière d'aller vite est de garder le code aussi propre que possible en permanence.

C'est la proposition la plus forte du chapitre, et celle qui sera répétée dans tout le livre. Elle a la forme d'une thèse empirique (« le désordre est plus lent, y compris à court terme ») mais elle est ici assertée, pas mesurée.

---

## 7. The Art of Clean Code? (p. 6-7)

Reconnaître le bon code ne suffit pas. L'analogie est la peinture : la plupart des gens distinguent un tableau bien peint d'un tableau raté, sans savoir peindre. De même, savoir reconnaître du code propre ne donne pas la capacité d'en écrire.

La compétence nécessaire est nommée `code-sense` : usage discipliné d'une multitude de petites techniques, guidé par un sens de la propreté acquis laborieusement. Certains l'ont d'emblée, d'autres doivent se battre pour l'acquérir. Sa fonction est double :

- **diagnostiquer** — voir si le code est bon ou mauvais ;
- **prescrire** — choisir la stratégie de transformation du mauvais vers le propre.

La différence entre les deux programmeurs est décrite avec précision : celui qui n'a pas de `code-sense` voit le désordre et ne sait pas quoi en faire ; celui qui en a voit des options et des variantes, choisit la meilleure et trace une séquence de transformations qui préservent le comportement. La dernière image est celle de l'artiste qui part d'un écran blanc et le conduit, par étapes, jusqu'à un système élégamment codé.

Deux points à retenir pour la suite du livre :

1. La propreté est une **discipline de transformation**, pas un état initial. On ne « fait propre » qu'en modifiant pas à pas.
2. L'expression « behavior-preserving transformations » annonce exactement le refactoring : le reste du livre ne fera que nommer et outiller ce que celui-ci décrit comme un art.

---

## 8. What Is Clean Code? (p. 7-12)

Martin pose que les définitions sont aussi nombreuses que les programmeurs, puis interroge six praticiens. L'intérêt n'est pas de choisir la bonne : chaque définition ajoute un critère que les autres n'ont pas.

### Bjarne Stroustrup — l'élégance et le détail (p. 7-8)

La définition demande : élégance et efficacité ; logique directe pour que les bugs ne puissent se cacher ; dépendances minimales pour faciliter la maintenance ; gestion d'erreur complète selon une stratégie articulée ; performance proche de l'optimum, pour ne pas inciter à des optimisations sans principes qui enlaidiraient le code. Elle se termine par la formule la plus condensée du chapitre :

> Clean code does one thing well. (p. 7)

Le commentaire de Martin extrait trois idées :

- **« elegant »** renvoie au plaisir : le dictionnaire donne « pleasingly graceful and stylish », « pleasingly ingenious and simple ». Le mot clé est *pleasing* : lire du code propre doit procurer le plaisir d'une boîte à musique bien faite.
- **L'efficacité** est mentionnée deux fois, et pas seulement par réflexe d'inventeur du C++ : des cycles gaspillés sont inefficaces et déplaisants. Le mot décisif est **« tempt »** — le mauvais code *tente* le désordre de croître ; ceux qui le modifient ont tendance à l'aggraver. C'est le point d'articulation avec la métaphore des fenêtres cassées, empruntée à Dave Thomas et Andy Hunt : une fenêtre brisée signale que personne ne se soucie du bâtiment, alors on en casse d'autres, puis on couvre la façade de graffitis.
- **La gestion d'erreur complète** relève de l'attention au détail ; les erreurs abrégées, fuites mémoire, conditions de course et nommages incohérents sont autant de manières de glisser sur les détails.

La clôture « one thing well » est reliée à une famille de principes de conception qui se ramènent tous à cet avertissement. Le mauvais code veut trop faire : intention brouillée, finalité ambiguë. Le code propre est concentré ; chaque fonction, chaque classe, chaque module manifeste une intention unique, sans distraction par les détails alentour.

### Grady Booch — la lisibilité et l'intention (p. 8-9)

La définition est courte et déplace l'accent du produire vers le lire :

> Clean code reads like well-written prose. (p. 8)

Booch ajoute : simple et direct, il n'obscurcit jamais l'intention du concepteur, il est plein d'abstractions nettes (`crisp abstractions`) et de lignes de contrôle directes. Martin file la métaphore littéraire : dans un bon livre, les mots disparaissent au profit des images. Le code propre ne sera jamais *Le Seigneur des anneaux*, mais il doit, comme un roman, exposer les tensions du problème, les porter jusqu'à un climax, puis procurer le « Ah ! évidemment ! » de la résolution.

Le commentaire le plus fin porte sur l'oxymore « crisp abstraction » : *crisp* est presque synonyme de concret (« briskly decisive and matter-of-fact, without hesitation or unnecessary detail »). Le message est que le code doit être factuel plutôt que spéculatif, ne contenir que le nécessaire, et donner au lecteur l'impression d'une décision prise.

### « Big » Dave Thomas — le changement et les tests (p. 9)

La définition est la plus opérationnelle des six : le code propre peut être lu **et enrichi** par un développeur autre que son auteur ; il a des tests unitaires et d'acceptation ; des noms significatifs ; une seule manière de faire une chose plutôt que plusieurs ; des dépendances minimales et explicitement définies ; une API claire et minimale ; il est « literate » — référence à la programmation lettrée de Knuth — car selon le langage, tout ne peut pas être dit clairement dans le code seul.

Martin isole trois apports :

1. **La lisibilité ne suffit pas** : il y a une différence entre le code facile à lire et le code facile à changer.
2. **Les tests font partie de la définition.** Il y a dix ans, cela aurait surpris ; le TDD a changé la donne. La formule est sans nuance : du code sans tests n'est pas propre, quelle que soit son élégance.
3. **« Minimal », deux fois** : le petit vaut mieux que le grand, refrain constant de la littérature logicielle.

### Michael Feathers — le soin (p. 10)

La définition refuse la liste de qualités pour remonter à leur cause :

> Clean code always looks like it was written by someone who cares. (p. 10)

Le test proposé est celui de l'amélioration impossible : rien d'évident à améliorer, tout a été pensé, et si l'on imagine une amélioration, on revient au point de départ, en appréciation du travail de quelqu'un qui aime son métier.

Martin en tire le mot du livre : *care*. Le sous-titre possible serait « How to Care for Code ». Le code propre est du code dont quelqu'un s'est occupé : temps pris pour le garder simple et ordonné, attention portée aux détails. C'est la seule définition qui ne décrit aucune propriété du code : elle décrit l'**intention** de son auteur, et fait de la qualité une conséquence de l'attention.

### Ron Jeffries — la liste de Beck (p. 10-11)

Jeffries part des règles de Beck sur le code simple, en ordre de priorité :

1. passe tous les tests ;
2. ne contient aucune duplication ;
3. exprime toutes les idées de conception présentes dans le système ;
4. minimise le nombre d'entités (classes, méthodes, fonctions, etc.).

Il se concentre sur la duplication : répéter la même chose signale qu'une idée n'est pas bien représentée dans le code ; il faut identifier l'idée et l'exprimer plus clairement. L'expressivité inclut les noms significatifs — il renomme volontiers plusieurs fois, le renommage étant devenu bon marché avec les outils modernes comme Eclipse. Elle va plus loin : un objet ou une méthode qui fait plus d'une chose doit être scindé ; pour une méthode, c'est `Extract Method`, avec une méthode qui dit **quoi** et des sous-méthodes qui disent **comment**.

Il ajoute une observation d'expérience : tous les programmes sont faits d'éléments très semblables — par exemple « trouver quelque chose dans une collection ». Il enveloppe alors l'implémentation dans une méthode ou une classe plus abstraite, ce qui permet de commencer par une `HashMap` et de changer plus tard, tout en l'empêchant d'implémenter un comportement de collection arbitraire alors que quelques recherches simples suffisent.

Sa synthèse est retenue par Martin comme un résumé du livre : duplication réduite, forte expressivité, construction précoce d'abstractions simples (p. 11).

### Ward Cunningham — l'absence de surprise (p. 11-12)

La définition est la plus difficile à contester et la plus difficile à obtenir : on reconnaît du code propre quand chaque routine se révèle « pretty much what you expected » (p. 11). Le beau code, ajoute-t-il, est celui qui donne l'impression que le langage a été fait pour le problème.

Martin note que la phrase semble si raisonnable qu'elle en devient banale — puis la retourne en question : quand avez-vous vu pour la dernière fois un module conforme à vos attentes ? N'est-ce pas plutôt l'égarement qui est la règle ? La réponse attendue par Cunningham est que le code propre ne surprend pas, n'exige presque aucun effort, est évident, simple et convaincant ; chaque module prépare le suivant et indique comment il sera écrit ; l'ensemble est si bien écrit qu'on ne le remarque pas.

Le second point est une leçon de responsabilité : on accuse volontiers les langages de ne pas être adaptés au problème. Cunningham renvoie la charge au programmeur — c'est à lui de rendre le langage simple d'apparence. Ce n'est pas le langage qui rend le programme simple.

### Ce que chaque définition ajoute

| Auteur | Critère apporté | Ce qu'il ajoute aux autres | Page |
|---|---|---|---|
| Stroustrup | Élégance, efficacité, intention unique | Le plaisir de lecture, l'attention au détail, la tentation du désordre | 7-8 |
| Booch | Lisibilité, intention, abstraction nette | La métaphore du texte et l'exigence de non-spéculation | 8-9 |
| Thomas | Lisibilité **et** facilité de changement | Les tests comme condition, l'API minimale, la littératie | 9 |
| Feathers | Soin porté par l'auteur | La cause motivationnelle, pas une propriété | 10 |
| Jeffries | Duplication, expressivité, abstractions précoces | Une checklist hiérarchisée et des gestes concrets | 10-11 |
| Cunningham | Absence de surprise, adéquation au langage | Le test du lecteur et la responsabilité du programmeur | 11-12 |

Les six définitions ne se contredisent pas ; elles se répartissent sur trois axes : ce que le code **est** (structure, abstraction), ce qu'il **produit** chez le lecteur (plaisir, évidence, absence de surprise), et ce qu'il **permet** (changement, tests, enrichissement par autrui).

---

## 9. Schools of Thought (p. 12-13)

Martin répond à sa propre question en différant : sa définition, c'est le livre entier, « in hideous detail ». Il annonce la tonalité : les opinions seront présentées comme des absolus, sans excuse pour leur intransigeance, parce qu'elles sont, à ce stade de leur carrière, des absolus pour lui et ses collègues. C'est leur école de pensée.

L'analogie est celle des arts martiaux : il n'y a pas d'accord sur le meilleur art ni sur la meilleure technique ; les maîtres fondent leur école — Gracie Jiu Jitsu au Brésil, Hakkoryu Jiu Jitsu d'Okuyama Ryuho à Tokyo, Jeet Kune Do de Bruce Lee aux États-Unis. L'élève s'immerge dans l'enseignement d'un maître, souvent à l'exclusion des autres ; plus tard, il peut changer de maître pour élargir sa pratique ; certains fondent leur propre école.

La conclusion est un relativisme **pratique**, pas sceptique :

- aucune école n'est absolument juste ;
- à l'intérieur d'une école, on agit comme si ses enseignements étaient justes — il y a une bonne manière de pratiquer ;
- cette justesse interne n'invalide pas les autres écoles.

Le livre est donc présenté comme la description de l'« Object Mentor School of Clean Code ». La promesse est conditionnelle : suivre ces enseignements procurera les bénéfices que les auteurs ont connus. Mais il ne faut pas croire qu'ils sont « right in any absolute sense » ; d'autres écoles et d'autres maîtres ont autant de titres au professionnalisme.

Le dernier paragraphe assume la controverse : beaucoup de recommandations sont discutables, certaines seront violemment rejetées, et c'est acceptable — les auteurs ne revendiquent pas l'autorité finale. Ce qu'ils demandent n'est pas l'accord, mais l'examen d'un point de vue nourri de décennies d'essais et d'erreurs.

Il y a là une tension à noter : le texte revendique des absolus **et** refuse l'autorité finale. Les deux ne sont pas contradictoires si « absolu » désigne la force avec laquelle on applique une règle dans une pratique, et non sa vérité universelle.

---

## 10. We Are Authors (p. 13-14)

Le point de départ est un détail de `Javadoc` : le champ `@author` dit qui nous sommes. Nous sommes des auteurs ; un auteur a des lecteurs, et il est responsable de bien communiquer avec eux. La consigne est donc : à chaque ligne écrite, se souvenir qu'on écrit pour des lecteurs qui jugeront l'effort.

### Le ratio lecture/écriture

L'objection est naturelle : combien de fois le code est-il vraiment lu ? L'essentiel de l'effort ne va-t-il pas à l'écrire ?

La réponse est une observation, pas une étude. Dans les années 1980 et 1990, des éditeurs comme Emacs enregistraient chaque frappe ; on pouvait rejouer une heure de travail comme un film accéléré. Le résultat est décrit comme fascinant : la grande majorité du rejeu est du défilement et de la navigation vers d'autres modules.

Le récit détaillé de la session — entrer dans le module, descendre vers la fonction, hésiter, remonter vérifier l'initialisation d'une variable, redescendre, taper, effacer, retaper, effacer, taper à moitié autre chose, effacer encore, aller voir l'appelant, revenir, retaper le même code, hésiter, effacer, ouvrir une fenêtre pour vérifier une redéfinition dans une sous-classe — sert à rendre visible ce que le regard rétrospectif efface : écrire du code est surtout lire du code.

> the ratio of time spent reading vs. writing is well over 10:1. (p. 14)

La conséquence est un renversement d'optimisation : puisque le ratio est si élevé, on veut que la lecture soit facile, **même si cela rend l'écriture plus difficile**. Et l'objection tombe d'elle-même : on ne peut pas écrire sans lire, donc faciliter la lecture facilite en fait l'écriture. Le code écrit aujourd'hui sera facile ou difficile à écrire selon la lisibilité du code alentour. La formule finale est celle qui revient dans tout le livre : si vous voulez aller vite, si vous voulez finir tôt, rendez le code facile à lire.

| Affirmation | Ce qu'elle règle | Page |
|---|---|---|
| `@author` : nous sommes des auteurs | L'idée que le code est un brouillon personnel | 13 |
| Le rejeu montre surtout de la navigation | L'illusion que l'effort est dans la frappe | 13-14 |
| Ratio supérieur à 10:1 | La priorité donnée à l'écriture | 14 |
| Lecture facile rend l'écriture plus facile | Le faux arbitrage lisibilité/vitesse | 14 |

---

## 11. The Boy Scout Rule (p. 14)

Écrire proprement ne suffit pas : il faut **maintenir** la propreté dans le temps. Le code pourrit ; il faut donc agir activement contre la dégradation.

La règle empruntée aux Boy Scouts of America :

> Leave the campground cleaner than you found it. (p. 14)

La note (p. 14) en donne l'origine : le message d'adieu de Baden-Powell aux scouts — essayer de laisser le monde un peu meilleur qu'on ne l'a trouvé.

L'application est modeste et cumulative : si chacun enregistre son code un peu plus propre qu'il ne l'a trouvé, le code ne peut pas pourrir. Le nettoyage n'a pas besoin d'être important — renommer une variable, découper une fonction un peu trop grande, éliminer une petite duplication, nettoyer un `if` composite. La vraie question est posée au lecteur : peut-on imaginer un projet où le code s'améliore avec le temps ? Et toute autre option est-elle professionnelle ? L'amélioration continue est présentée comme une composante intrinsèque du professionnalisme.

Deux limites que le texte ne fixe pas : l'échelle du nettoyage (« one variable », « one small bit ») et le lien avec la tâche en cours. La règle est un principe de direction, pas une politique de commit.

---

## 12. Prequel and Principles (p. 15)

Le livre est présenté comme une « préquelle » à *Agile Software Development: Principles, Patterns, and Practices* (PPP, 2002). PPP traite des principes de conception orientée objet et des pratiques des développeurs professionnels. Qui ne l'a pas lu y trouvera la suite de l'histoire ; qui l'a lu retrouvera, au niveau du code, des sentiments déjà exprimés.

Le chapitre annonce enfin les principes de conception cités sporadiquement dans le livre : `SRP` (Single Responsibility Principle), `OCP` (Open Closed Principle), `DIP` (Dependency Inversion Principle), entre autres. Ils ne sont pas démontrés ici : ils sont décrits en profondeur dans PPP. C'est un avertissement de lecture : le vocabulaire SOLID arrive par emprunt, pas par construction.

---

## 13. Conclusion (p. 15)

La conclusion désarme l'attente méthodologique. Les livres sur l'art ne promettent pas de faire de vous un artiste ; ils donnent des outils, des techniques et des processus de pensée que d'autres artistes ont utilisés. De même, ce livre ne peut pas promettre de faire de vous un bon programmeur, ni de vous donner le `code-sense`. Il peut seulement montrer les processus de pensée de bons programmeurs, leurs astuces, leurs techniques et leurs outils.

Le contenu annoncé est concret et abondant : beaucoup de code, du bon et du mauvais, du mauvais transformé en bon, des listes d'heuristiques, de disciplines et de techniques, des exemples en série. Puis vient la phrase qui rend le lecteur responsable : après cela, c'est à vous. La chute est une vieille plaisanterie : un violoniste perdu demande son chemin vers Carnegie Hall à un vieil homme ; celui-ci regarde le violon sous son bras et répond de pratiquer, encore et encore.

Le chapitre se ferme donc sur une thèse cohérente avec son ouverture : le code ne disparaîtra pas, la propreté ne s'achète pas, et la compétence est une pratique. Les chapitres suivants sont des instruments de cette pratique, pas des substituts.

---

## Tableau de synthèse — l'argument du chapitre

| Argument | Ce qu'il répond | Page |
|---|---|---|
| Le code est la forme exécutable des exigences | À l'annonce de la fin du code | 2 |
| Une entreprise est morte de son code | Au « le mauvais code est un défaut esthétique » | 3-4 |
| Le désordre décroît asymptotiquement la productivité | Au « on ajoutera des gens » | 4 |
| La refonte échoue par la course à la parité | À la fuite en avant du grand redesign | 5 |
| La faute est dans le développeur | Au procès des managers et des plannings | 5-6 |
| Salir ne fait pas gagner de temps, même à court terme | Au compromis « vite maintenant, propre après » | 6 |
| Le `code-sense` se voit à la capacité de transformer | À « je reconnais le bon code, donc je sais en écrire » | 7 |
| Six définitions se complètent | À la recherche d'une définition unique | 7-12 |
| Le livre est une école, pas une vérité | À la tentation du dogme | 12-13 |
| Lire coûte plus que écrire (plus de 10:1) | À l'optimisation de la frappe | 14 |
| Laisser le code plus propre qu'on l'a trouvé | À l'idée que la propreté est un état acquis | 14 |

---

## Ce que le chapitre ne dit pas

**Les preuves.** Le chapitre argumente par récit et par autorité, pas par mesure :

- L'histoire de l'entreprise (p. 3-4) est un souvenir personnel, complété vingt ans plus tard par un témoignage unique. La causalité (« le mauvais code a coulé l'entreprise ») est une attribution, pas une démonstration : ni chiffres, ni comparaison, ni examen du marché, de la concurrence ou de la gestion.
- La « loi de LeBlanc » (p. 4) est un aphorisme. Elle décrit une régularité d'expérience, sans mécanisme ni vérification.
- La décroissance « asymptotique » de la productivité (p. 4) est affirmée ; la figure 1-1 n'est pas restituée par l'extraction, et aucune donnée n'est donnée dans le texte.
- Le ratio « well over 10:1 » (p. 14) vient d'un rejeu de sessions d'édition personnelles, sans échantillon, sans protocole, sans distinction entre langages ou tailles de base de code.
- L'affirmation que salir ralentit **immédiatement** (p. 6) est la thèse centrale du chapitre et n'est étayée par aucune expérience contrôlée.

**Les définitions.** Les six définitions (p. 7-12) sont des opinions d'experts, non des critères opérationnels. Elles se recouvrent largement ; le chapitre ne fournit aucune procédure pour arbitrer un désaccord entre elles, ni pour mesurer « l'élégance », « le soin » ou « l'absence de surprise ». Le lecteur doit les traiter comme des axes de revue, pas comme une métrique.

**Le contexte.** Le livre date de 2008 : langages de niche et `DSL` en croissance, `Javadoc`, Eclipse cité comme outil rendant le renommage bon marché, rejeux de sessions sous Emacs. Les allusions culturelles (Dilbert, les nettoyeurs de téléphones, les arts martiaux, Carnegie Hall) situent le ton de l'époque. La thèse sur la disparition du code vise la génération automatique à partir de spécifications ; elle ne traite pas de l'apprentissage statistique, qui produit du code sans spécification formelle préalable — cas auquel l'argument « le code est la forme précise des exigences » ne répond pas directement.

**Le périmètre.** Le chapitre ne contient aucun exemple de code : pas un listing, pas un avant/après. Il ne dit pas comment mesurer un désordre, à partir de quel seuil une base est « irrécupérable », ni comment arbitrer entre nettoyage et échéance au-delà du principe « garder propre ». Il ne traite pas du code hérité qu'on ne peut pas modifier, ni des contraintes organisationnelles qui rendent la refonte impossible. La règle du Boy Scout n'est pas bornée : aucune limite de temps, de taille ou de périmètre n'est fixée, ce qui laisse ouvert le risque de dérive.

**La posture.** Le chapitre revendique des « absolus » (p. 12) tout en refusant l'autorité finale (p. 13). Cette tension est assumée rhétoriquement, mais elle n'est pas résolue : le lecteur doit décider seul du degré d'application.

---

## Lecture d'agent

*Interprétation, pas contenu du livre.*

1. **Optimiser la lecture, pas la production.** Le ratio supérieur à 10:1 (p. 14) signifie qu'un agent passe l'essentiel de son temps à reconstruire du contexte : chercher la définition, l'appelant, l'initialisation, la sous-classe. Une modification qui réduit ce coût pour le prochain lecteur — un nom, une frontière, un test lisible — vaut mieux qu'une modification qui n'ajoute que des lignes. Le critère de réussite d'un diff n'est pas sa taille, mais la diminution du travail de compréhension qu'il laisse derrière lui.

2. **Traiter la règle du Boy Scout comme une politique de diff bornée.** Le livre demande de laisser le terrain plus propre, et donne l'échelle : une variable, une fonction, une duplication, un `if`. Un agent peut l'appliquer comme contrainte de sortie : toute modification laisse au moins une amélioration locale, petite et sans changement de comportement, séparée du changement fonctionnel. La version non bornée de la règle — « nettoyer tant qu'on y est » — produit des diffs illisibles et des régressions, ce que le chapitre ne prévoit pas.

3. **Utiliser les six définitions comme grille de revue, pas comme score.** Chaque définition isole un échec différent : intention multiple (Stroustrup), intention obscure (Booch), impossible à changer ou sans tests (Thomas), travail non soigné (Feathers), duplication et manque d'expressivité (Jeffries), surprise du lecteur (Cunningham). Une revue peut demander laquelle de ces six propriétés est cassée, au lieu de disputer d'un « niveau de qualité » global.

4. **Suivre l'école locale, pas les absolus du livre.** Le chapitre présente ses règles comme une école de pensée parmi d'autres (p. 12-13). Dans un dépôt réel, l'école locale — conventions de nommage, structure des modules, style de tests — est ce qui rend le code prévisible pour ses lecteurs. Un agent qui applique les absolus d'un livre contre les conventions du dépôt fabrique exactement la surprise que Cunningham définit comme l'échec de la propreté.
