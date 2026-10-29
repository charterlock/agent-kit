# Chapitres 1 et 2 — Design et valeurs (p. 27-42)

Martin ne commence pas par des patterns. Il commence par une addition : combien coûte le désordre. Avant de dire comment structurer, il faut établir que la structure est un actif, que son absence se paie en dollars et en personnes, et que l'argument « on nettoiera plus tard » est faux au présent, pas seulement au futur. Le chapitre 2 en tire la conséquence politique : la structure est la valeur **importante**, jamais **urgente** — donc elle n'est défendue par personne si l'équipe technique ne le fait pas.

Pagination du PDF source (l'exemplaire n'a pas de folio imprimé). Les citations sont courtes et référencées à cette pagination.

---

## 1. Design et architecture ne font qu'un (p. 27-28)

La question d'ouverture est lexicale : « What is design? What is architecture? » (p. 27). L'usage courant réserve *architecture* au haut niveau et *design* au bas niveau. Martin qualifie cet usage de « nonsensical » et tranche : « there is no difference between them. None at all. » (p. 27).

**La démonstration passe par l'architecte de sa maison** (p. 27-28). Les plans ne contiennent pas que des volumes et des élévations : ils portent la place de chaque prise, de chaque interrupteur, la position de la chaudière, le détail de construction des murs et des fondations. Les décisions hautes et basses appartiennent au même document, au même acte.

**Conséquence** : « a continuum of decisions from the highest to the lowest levels » (p. 28). Il n'existe pas de ligne de partage claire, donc pas de deux métiers étanches. Un « architecte » qui ne descend pas dans le détail produit un dessin que personne ne peut construire ; un développeur qui ignore les décisions hautes optimise localement contre la structure.

| Affirmation | Ce qu'elle élimine | Page |
|---|---|---|
| Design = architecture | La hiérarchie architecte/développeur, la séparation haut/bas | 27 |
| Un continuum de décisions | L'idée d'une frontière nette entre les deux activités | 28 |
| L'analogie du bâtiment | L'objection « le logiciel n'est pas du bâtiment » : elle sert à montrer le détail, pas à le justifier | 27-28 |

---

## 2. Le but, et donc la mesure (p. 28)

La définition est opérationnelle, pas esthétique :

> The goal of software architecture is to minimize the human resources required to build and maintain the required system. (p. 28)

Elle est suivie de son corollaire, qui est la seule métrique du livre :

> The measure of design quality is simply the measure of the effort required to meet the needs of the customer. (p. 28)

Trois conséquences à retenir :

1. **Le critère est l'effort, pas l'élégance.** Un design beau mais coûteux à maintenir est mauvais par définition.
2. **Le critère est dynamique.** « If that effort is low, and stays low throughout the lifetime of the system, the design is good » (p. 28). Un design qui fonctionne un an puis se dégrade est mauvais.
3. **La mesure est agrégée.** Elle inclut l'équipe, le temps, le nombre de personnes — pas seulement la vitesse de frappe.

**Lecture d'agent** : cette définition donne un test applicable à une revue. Demander « qu'est-ce que cela coûtera de changer ceci dans deux ans ? » est une question de design, pas une question de style.

---

## 3. Le cas d'étude : la signature d'un désordre (p. 28-31)

Une entreprise réelle, anonymisée, sur huit releases. Cinq courbes (figures 1.1 à 1.5) et une expérience (figure 1.6) :

| Figure | Ce qu'elle montre | Ce qu'elle suggère | Page |
|---|---|---|---|
| 1.1 | Croissance de l'effectif d'ingénierie | Succès apparent | 29 |
| 1.2 | Productivité en lignes de code | Le code « approche une asymptote » malgré plus de développeurs | 30 |
| 1.3 | Coût par ligne de code | Le code coûte **40 fois** plus cher en release 8 qu'en release 1 | 30 |
| 1.4 | Productivité par release, vue des développeurs | Trajectoire vers zéro ; dès la quatrième release, l'issue est acquise | 31 |
| 1.5 | Masse salariale mensuelle de développement | Quelques centaines de milliers de dollars, puis 20 M$ par mois en release 8 | 32 |
| 1.6 | Expérience Gorman : TDD contre non-TDD | Le TDD est plus rapide, y compris dans son pire jour | 34 |

Les figures elles-mêmes ne sont pas restituées par l'extraction ; les valeurs citées viennent des phrases qui les commentent.

Le diagnostic tient en une phrase : « What you are looking at is the signature of a mess. » (p. 30). La signature n'est pas un accident de mesure ; elle apparaît quand les systèmes sont « thrown together in a hurry », que le nombre de programmeurs devient le seul moteur de la production et que personne ne pense à la propreté du code ou à la structure.

**Le point qui compte pour un agent** : la courbe de la figure 1.4 est vue **par les développeurs**, et elle est vécue comme une injustice. « everyone is working hard. Nobody has decreased their effort. » (p. 31). L'effort n'a pas baissé ; il a été réaffecté. Le travail réel devient « moving the mess from one place to the next » (p. 31), pour ajouter une fonctionnalité de plus.

C'est la distinction centrale du chapitre : **l'effort produit n'est pas l'effort utile**. Une équipe peut saturer ses journées et livrer de moins en moins, sans que personne ne puisse être accusé de paresse.

**Ce que les courbes mesurent, et ce qu'elles ne mesurent pas** :

| Question | Réponse du chapitre | Page |
|---|---|---|
| Le désordre se voit-il dans le code ? | Non, il se voit dans le coût marginal et le débit | 30 |
| Les développeurs sont-ils moins productifs ? | Non : leur effort est détourné vers la gestion du désordre | 31 |
| Le problème est-il conjoncturel ? | Non : la pente est structurelle et s'aggrave à chaque release | 30 |
| Une release supplémentaire peut-elle l'absorber ? | Non : la courbe est asymptotique, elle ne se redresse pas seule | 31 |

**Lecture d'agent** : trois indicateurs suffisent à reproduire le diagnostic sur un dépôt réel — nombre de personnes par fonctionnalité livrée, coût d'un changement d'ampleur constante, temps passé hors du code produit (contournements, rustines, recherches). Aucun ne demande d'instrumenter la « qualité ».

---

## 4. La vue de l'exécutif (p. 31-32)

Martin change de caméra. Ce que le développeur vit comme une frustration quotidienne, l'exécutif le lit sur une courbe de paie :

- release 1 : quelques centaines de milliers de dollars par mois ;
- release 8 : 20 millions par mois, « and climbing » (p. 32) ;
- et dans le même temps, presque pas de code supplémentaire.

Le rapprochement des figures 1.2 et 1.5 donne la formule qui frappe un directeur financier : « the final $20 million bought almost nothing! » (p. 32).

**La question que le chapitre laisse ouverte** est volontairement brutale : quelle action reste-t-il ? Un exécutif peut « stamp their feet and rage at the developers » (p. 32), mais cela ne change ni la structure ni la courbe. Le chapitre installe donc un problème auquel ni le management ni les développeurs ne peuvent répondre seuls — ce qui prépare le chapitre 2.

---

## 5. Le lièvre, la tortue et l'expérience Gorman (p. 32-34)

La fable d'Ésope sert de diagnostic moral. Les développeurs modernes ne dorment pas ; ils travaillent « their butts off » (p. 33). Mais une partie de leur cerveau dort : celle qui sait que du code propre et bien conçu compte.

Le mensonge qu'ils acceptent a deux étages :

1. **Le report** : « We can clean it up later; we just have to get to market first! » (p. 33). Il est faux parce que la pression de marché ne retombe jamais ; arriver premier signifie avoir des concurrents à ses trousses.
2. **Le compromis de vitesse** : écrire sale ferait gagner du temps à court terme et en coûterait à long terme. Martin qualifie cette seconde croyance de « bigger lie » (p. 33).

Sa réfutation est un fait, pas une opinion : « making messes is always slower than staying clean, no matter which time scale you are using » (p. 33). Il n'y a donc pas d'arbitrage temporel à faire ; il y a une erreur de fait à corriger.

**L'expérience de Jason Gorman** (p. 33-34) est le seul dispositif expérimental du chapitre :

- six jours, un programme de conversion d'entiers en chiffres romains ;
- critère d'arrêt : une série de tests d'acceptation prédéfinis ;
- environ 30 minutes par jour ;
- TDD les jours 1, 3 et 5 ; sans discipline les autres jours ;
- résultat : environ **10 % plus rapide** avec TDD ; le jour TDD le plus lent reste plus rapide que le jour sans TDD le plus rapide.

Deux réserves de lecture : l'effet d'apprentissage est signalé par Martin lui-même (les derniers jours sont plus rapides), sans être neutralisé dans la comparaison ; et l'échantillon est de six jours sur une seule personne. Le livre en tire un principe, pas une preuve statistique.

La conclusion du chapitre est un slogan qui vaut comme règle de priorité : « The only way to go fast, is to go well. » (p. 34).

---

## 6. La réécriture est encore le lièvre (p. 34-35)

La tentation suivante est de repartir de zéro. Martin la range dans la même catégorie : « that's just the Hare talking again » (p. 34). La surconfiance qui a produit le désordre est exactement celle qui promet de mieux construire la prochaine fois.

> Their overconfidence will drive the redesign into the same mess as the original project. (p. 34)

C'est l'argument le plus utile du chapitre pour un agent : une réécriture n'est pas une stratégie de qualité, c'est une stratégie de **même discipline appliquée à un code neuf**. Sans changement de pratique, la courbe se reproduit.

La sortie est donc une reconnaissance explicite : « start taking responsibility for the mess that they've made » (p. 34), puis un travail sur ce qui définit une bonne architecture (p. 35). Le livre ne promet pas de méthode miracle ; il promet de décrire à quoi ressemble une architecture propre.

---

## 7. Deux valeurs, dont une seule est défendue (p. 36)

Le chapitre 2 pose la thèse en une phrase : tout système fournit **deux** valeurs aux parties prenantes, le comportement et la structure. Les développeurs doivent tenir les deux. Or « they often focus on one to the exclusion of the other » (p. 36), et le plus souvent sur la moindre.

**Valeur 1 — le comportement** (p. 36-37). Les programmeurs sont engagés pour faire faire à une machine ce qui rapporte ou économise de l'argent. Le véhicule est une spécification fonctionnelle ou un document d'exigences ; le bug se corrige au débogueur. Beaucoup croient que c'est là tout leur métier : « They are sadly mistaken. » (p. 37).

**Valeur 2 — la structure** (p. 37). Le mot *software* est un composé : *ware* = produit, *soft* = la seconde valeur. Le logiciel a été inventé pour être souple, sinon on l'aurait appelé *hardware*. Il doit donc être facile à changer.

Le passage décisif est la distinction **portée / forme** :

> The difficulty in making such a change should be proportional only to the scope of the change, and not to the shape of the change. (p. 37)

La portée est une propriété de la demande ; la forme est une propriété du système. Les coûts explosent quand la seconde s'ajoute à la première. Les parties prenantes voient un flux de demandes d'ampleur comparable ; les développeurs voient « a stream of jigsaw puzzle pieces » (p. 37) à insérer dans un puzzle de plus en plus complexe. D'où l'image des chevilles carrées dans des trous ronds.

| Changement | Portée | Forme | Coût attendu si l'architecture est saine |
|---|---|---|---|
| Ajouter une règle de calcul | Une règle | Aucune | Local |
| Changer la présentation d'un écran | Un écran | Aucune | Local |
| Remplacer la base de données | Une implémentation | Forte | Borné par la frontière |
| Changer la politique de tarification | Un module | Forte | Borné si les dépendances sont inversées |
| Ajouter un canal de vente | Un composant | Forte | Coût de composant, pas de système |

La dernière ligne explique pourquoi le chapitre 2 précède les chapitres techniques : sans inversion des dépendances, la forme du système est figée par son historique, et chaque demande nouvelle se heurte à cette forme.

**Conséquence architecturale** : « architectures should be as shape agnostic as practical » (p. 38 ; le source porte « are practical »). La clause « as practical » est essentielle — le livre ne demande pas l'agnosticité totale, il demande de ne pas préférer une forme par confort.

---

## 8. Laquelle vaut le plus ? L'argument des extrêmes (p. 38)

Les managers répondent souvent « que cela marche ». Les développeurs suivent souvent. Martin juge cette attitude fausse et la réfute par deux cas limites :

| Cas | Ce qui arrive | Verdict |
|---|---|---|
| Programme parfait, impossible à changer | Il cesse de fonctionner dès que l'exigence change, et on ne peut pas le réparer | Devient inutile |
| Programme qui ne marche pas, facile à changer | On le fait marcher, et on le maintient à mesure que les exigences changent | Reste utile |

L'objection prévisible — un programme absolument impossible à changer n'existe pas — est traitée : il existe des systèmes **pratiquement** impossibles à changer, « because the cost of change exceeds the benefit of change » (p. 38). Beaucoup de systèmes atteignent ce point sur certaines fonctionnalités ou configurations.

Le renversement rhétorique est utile : les mêmes managers qui déclarent la fonctionnalité prioritaire seront « furious » (p. 38) si le devis d'un changement est inabordable. Ils ont donc un intérêt réel à la structure, qu'ils n'expriment pas dans le vocabulaire de la structure.

---

## 9. La matrice d'Eisenhower (p. 38-40)

Martin emprunte la matrice importance/urgence et cite Eisenhower :

> I have two kinds of problems, the urgent and the important. The urgent are not important, and the important are never urgent. (p. 39)

Application :

| | Urgent | Non urgent |
|---|---|---|
| **Important** | 1. À traiter | 2. **Architecture** |
| **Non important** | 3. **Comportement** (souvent) | 4. À éliminer |

Classement des priorités selon le livre (p. 39) :

1. urgent et important ;
2. non urgent et important ;
3. urgent et non important ;
4. non urgent et non important.

L'architecture occupe les deux premières places ; le comportement la première et la troisième. Le glissement est nommé sans détour : les managers et les développeurs font monter en position 1 des éléments de position 3. « This failure then leads to ignoring the important architecture » (p. 40).

**Pourquoi le glissement est structurel, pas moral** : un manager n'est pas outillé pour évaluer l'importance d'une architecture ; c'est le métier des développeurs. « That's what software developers were hired to do. » (p. 40). La responsabilité est donc localisée, pas diffuse.

---

## 10. Fight for the architecture (p. 40)

La conséquence est un devoir de conflit. Martin emploie deux mots : *fight*, puis *struggle*, qu'il juge meilleur.

> It's always a struggle. (p. 40)

Trois points à retenir :

- **Le conflit est normal.** Management, marketing, ventes, opérations défendent aussi ce qu'ils croient bon pour l'entreprise. L'équipe technique n'est pas une victime ; elle est une partie.
- **Le développeur est partie prenante.** « you are a stakeholder » (p. 40). Il a un intérêt propre dans le logiciel, et le défendre fait partie du poste.
- **Le devoir est redoublé pour l'architecte**, dont la description de poste porte sur la structure et non sur les fonctionnalités.

L'avertissement final est un enchaînement causal, pas une menace :

> If architecture comes last, then the system will become ever more costly to develop (p. 40)

puis, à terme, le changement devient pratiquement impossible sur une partie ou la totalité du système. Et si cela arrive, la cause est nommée : l'équipe « did not fight hard enough for what they knew was necessary » (p. 40).

**Lecture d'agent** : la formule ne dit pas « imposer l'architecture ». Elle dit « se battre à armes égales », avec des arguments de coût et de forme. Un agent qui refuse une demande sans chiffrer son coût futur n'applique pas ce chapitre ; il l'imite.

---

## 11. Ce que ces deux chapitres installent pour la suite

Trois acquis, que le reste du livre suppose :

1. **Une définition testable** : la qualité se mesure à l'effort humain sur la durée de vie (p. 28). Tout ce qui suit — SOLID, frontières, politique de dépendances — est jugé à cette aune.
2. **Un fait économique** : le désordre coûte plus cher que l'ordre, y compris à court terme (p. 33). Ce n'est donc pas un emprunt sur l'avenir : il coûte déjà au présent.
3. **Un rapport de force** : la structure n'est jamais urgente, donc jamais défendue par les autres parties prenantes (p. 39-40). Sa défense est un travail technique, continu, argumenté en coûts.

La suite du livre répond à la question laissée par le chapitre 1 : à quoi ressemble une architecture qui garde l'effort bas ? Les chapitres 3 à 6 commencent par le plus petit niveau, le code, et par ce que trois paradigmes nous ont appris à ne plus faire (p. 41-45).

---

## Tableau de synthèse — argument de Martin

| Argument | Ce qu'il répond | Page |
|---|---|---|
| Design et architecture sont un continuum | À la séparation des rôles et au mépris du détail | 27-28 |
| Le but est de minimiser les ressources humaines | À l'architecture comme exercice esthétique | 28 |
| Le coût par ligne est multiplié par 40 en release 8 | À l'idée que le désordre est un problème de goût | 30 |
| La productivité s'effondre alors que l'effort augmente | À l'accusation de paresse | 31 |
| 20 M$ par mois achètent presque rien | À l'idée que le budget résout le problème | 32 |
| Salir est toujours plus lent, à toute échelle de temps | Au compromis « vite maintenant, propre plus tard » | 33 |
| Gorman : TDD 10 % plus rapide | Au « on n'a pas le temps de bien faire » | 33-34 |
| La réécriture reproduit le désordre | À la fuite en avant | 34 |
| Le comportement est urgent, l'architecture importante | À la dictature du ticket | 39 |
| La vitesse de changement ne doit dépendre que de la portée | À l'idée que tout changement coûte cher « par nature » | 37 |
| Un programme inchangeable devient inutile | À « la fonctionnalité d'abord » | 38 |
| La responsabilité de l'importance est technique | Au « ce n'est pas mon rôle » | 40 |

---

## Signaux d'alerte

| Signal observé | Ce que le livre en dit | Page |
|---|---|---|
| L'équipe livre plus vite en salissant le code | « making messes is always slower than staying clean » | 33 |
| Chaque release exige plus de monde pour moins de code | La courbe est la signature d'un désordre | 30-31 |
| Le coût par ligne monte à chaque release | Les tendances ne sont pas soutenables, quelle que soit la rentabilité | 30 |
| Personne dans l'équipe ne sait définir une bonne architecture | On ne peut pas prendre la qualité au sérieux sans le savoir | 35 |
| « On nettoiera après la sortie » | La pression de marché ne retombe jamais | 33 |
| Le débat ne porte que sur les fonctionnalités | Le comportement est urgent et souvent non important | 39 |
| Quelqu'un propose de tout réécrire | C'est encore le lièvre qui parle | 34 |
| La structure est un sujet « entre développeurs » | Les managers ne sont pas équipés pour l'évaluer | 40 |
| Un changement d'ampleur constante coûte de plus en plus cher | L'architecture n'est pas agnostique à la forme | 37 |
| Le design est jugé sur sa beauté | Le critère est l'effort sur la durée de vie | 28 |

## Ce que le livre interdit

- Séparer le design (bas niveau) de l'architecture (haut niveau) et confier l'un à des gens qui ignorent l'autre (p. 27-28).
- Juger une architecture sur autre chose que l'effort humain nécessaire pour construire et maintenir (p. 28).
- Affirmer qu'écrire sale fait gagner du temps à court terme : c'est une erreur de fait, pas un arbitrage (p. 33).
- Présenter la réécriture comme la sortie du désordre (p. 34).
- Traiter le comportement comme la seule valeur du logiciel (p. 36-37).
- Accepter une architecture qui « préfère une forme » sans nécessité (p. 38).
- Confondre urgence et importance, ou laisser monter un élément de position 3 en position 1 (p. 40).
- Laisser l'architecture au dernier rang et s'en étonner ensuite (p. 40).
- Justifier une demande par l'urgence sans jamais en chiffrer le coût de forme (p. 38, 40).
