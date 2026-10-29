# Ce qu'une story n'est pas — chapitres 12-13

Cohn consacre le chapitre 12 à trois frontières négatives — IEEE 830, cas d'utilisation, scénarios de design d'interaction — puis le chapitre 13 à la justification positive des stories et à leurs limites. La structure est délibérée : on ne comprend le format story qu'en voyant ce qu'il refuse de devenir. Les trois artefacts rejetés ne sont pas des versions imparfaites de la story ; ce sont des réponses différentes à des questions différentes.

Le fil commun du chapitre 12 : les trois artefacts produisent un **document**, la story produit une **conversation planifiée**. Cohn ne dit pas que les documents sont inutiles ; il dit qu'ils ne peuvent pas porter la totalité de l'intention, et que leur prétention à la complétude fabrique des problèmes spécifiques — illisibilité, fausse précision, hypothèses d'interface cachées, coût découvert trop tard.

> Note d'extraction : le texte source est complet pour ces deux chapitres. Les figures 12.1 et 12.2 et le tableau 12.1 sont reproduits sous forme textuelle dans le fichier. Coquilles signalées au fil du texte : l'extension 2c de la figure 12.1 duplique 2b (p. 138), et la p. 142 parle d'un « hôtel » là où le contexte est un emploi.

---

## Chapitre 12 — Ce qu'une story n'est pas

### 1. User Stories Aren't IEEE 830

#### La forme « The system shall… »

La norme IEEE 830, révisée en 1998, couvre l'organisation du document d'exigences, le rôle du prototypage et les caractéristiques d'une bonne exigence (p. 133). Son trait distinctif, selon Cohn, est la phrase « The system shall… », présentée comme la manière recommandée d'écrire une exigence fonctionnelle (p. 133). L'exemple donné est une offre d'emploi payée par carte :

> 4.6) The system shall allow a company to pay for a job posting with a credit card.
> 4.6.1) The system shall accept Visa, MasterCard and American Express cards.
> 4.6.2) The system shall charge the credit card before the job posting is placed on the site.
> 4.6.3) The system shall give the user a unique confirmation number. (p. 133)

Cohn concède que documenter à ce niveau est « tedious, error-prone, and very time-consuming » (p. 133) — mais refuse de s'arrêter à l'argument de l'ennui : « Just because something is boring to read is not sufficient reason to abandon it as a technique » (p. 133-134). Son argument réel est ailleurs, et il est plus solide : sur un document de 300 pages, qui ne représente qu'un système de taille moyenne, on doit supposer qu'il ne sera pas lu intégralement. Les lecteurs survolent ou sautent des sections par ennui, et un document écrit à ce niveau de détail rend souvent la vue d'ensemble impossible à saisir (p. 134).

#### L'encadré « A Warning Sign » : le ping-pong du document

Cohn décrit un symptôme de dérive : le document d'exigences fait des allers-retours entre l'équipe de développement et un groupe comme le marketing ou le product management (p. 134). Le scénario typique :

1. Le product management écrit un cahier des charges et le transmet aux développeurs.
2. Les développeurs le réécrivent pour y exprimer leur interprétation.
3. Ils lui donnent un autre nom — « Functional Specification », par exemple — pour masquer qu'il s'agit du même document vu par un autre groupe (p. 134).

Le diagnostic de Cohn est que les deux groupes savent que le document est trop difficile à lire, impossible à comprendre pleinement et impossible à écrire avec la précision souhaitée. Celui qui écrit la version finale peut donc revendiquer la propriété de l'intention. À la fin du projet, en cas d'échec, il pointera des sections pour affirmer que des fonctionnalités manquantes étaient « implicites », ou que des fonctionnalités attendues étaient « clairement hors périmètre » à cause d'une phrase enterrée quelque part (p. 134).

C'est le passage où la critique devient politique plutôt que technique : le document exhaustif n'élimine pas les désaccords, il les **déplace** vers le moment où plus personne ne peut trancher. La story, en déplaçant la référence vers la conversation, rend ce déplacement visible et réparable : « If we talk today and then learn something next month, we talk again » (p. 134).

#### Le « changement de périmètre » est un contresens

Cohn attaque ensuite l'expression « change of scope », employée quand des utilisateurs demandent autre chose après avoir vu le logiciel. Il la juge incorrecte pour deux raisons (p. 135) :

- elle suppose que le logiciel a été, à un moment, suffisamment bien connu pour que son périmètre soit considéré comme entièrement défini ;
- elle renforce la croyance qu'un logiciel est terminé quand il satisfait une liste d'exigences, plutôt que quand il satisfait les objectifs de ses utilisateurs.

Autrement dit : ce qui change, le plus souvent, ce ne sont pas les objectifs de l'utilisateur, ce sont les **détails d'une solution** que l'on avait figés trop tôt. Parler de « changement de périmètre » dans ce cas revient à faire porter à l'utilisateur la faute d'une erreur de méthode.

#### La liste contre l'objectif : la tondeuse et la voiture

Le cœur de l'argument : les exigences de style IEEE 830 détournent l'attention vers une **checklist** au lieu des **objectifs de l'utilisateur**, et une liste ne donne pas la même compréhension d'ensemble qu'une story (p. 135). Cohn cite Carroll (2000) : les concepteurs « may produce a solution for only the first few requirements they encounter » (p. 135).

L'exemple, adapté de *The Inmates Are Running the Asylum* (Cooper 1999), est une suite d'exigences sur un « produit » :

- moteur à essence ;
- quatre roues ;
- un pneu en caoutchouc monté sur chaque roue ;
- volant ;
- carrosserie en acier (p. 135).

Tout lecteur visualise une automobile — une décapotable rouge pour l'un, un pick-up bleu pour l'autre — et les différences sont censées être couvertes par d'autres exigences (p. 135). Si l'on énonce plutôt les objectifs :

- « The product makes it easy and fast for me to mow my lawn »
- « I am comfortable while using the product » (p. 135)

alors le produit visé n'est pas une voiture mais une **tondeuse autoportée** (p. 136). La conclusion est nuancée et importante : « These goals are not user stories, but where IEEE 830 documents are a list of requirements, stories describe a user's goals » (p. 136). Les objectifs ne sont donc pas encore des stories ; ils sont le matériau dont la story est l'indice.

#### Le coût invisible et le registre de mariage

Dernière différence : avec IEEE 830, le coût de chaque exigence n'apparaît qu'une fois **toutes** les exigences écrites (p. 136). Le scénario typique : un ou plusieurs analystes passent deux ou trois mois (souvent plus) à écrire un long document ; les programmeurs répondent que le projet prendra vingt-quatre mois au lieu des six espérés. On a perdu du temps à écrire les trois quarts du document que l'équipe n'aura jamais le temps de développer, puis on en perd encore à négocier ce qui tient dans le délai (p. 136).

Avec les stories, une estimation est associée à chaque story **dès le départ** ; le client connaît la vélocité de l'équipe et le coût en points de chaque story ; quand il a écrit assez de stories pour remplir toutes les itérations, il sait qu'il a terminé (p. 136). Kent Beck fournit l'analogie du registre de mariage : on n'y voit pas le prix des cadeaux, on fait une liste de souhaits. Cela fonctionne pour un mariage, pas pour du logiciel : « When a customer places an item on her project wish list, she needs to know the cost of it » (p. 136).

#### Encadré « How and Why Will the Feature Be Used? »

Les listes d'exigences décrivent le comportement du logiciel, pas le comportement ni les objectifs d'un utilisateur, et répondent rarement à la question « comment et pourquoi quelqu'un utilisera-t-il cette fonctionnalité ? » (p. 136). Cohn cite Steve Berczuk :

> I can't count the number of times that I saved a whole lot of work by taking a feature list and asking a customer to create scenarios that use those features. Often the customer will realize that the feature really isn't needed. (p. 136)

La question « comment et pourquoi » est l'outil de coupe le plus rentable du chapitre : elle transforme une liste de fonctions en récits d'usage, et fait parfois disparaître la fonction.

### 2. User Stories Are Not Use Cases

#### Définition et figure 12.1

Un cas d'utilisation, introduit par Jacobsen (1992) et aujourd'hui surtout associé au Unified Process, est « a generalized description of a set of interactions between the system and one or more actors, where an actor is either a user or another system » (p. 137). Il peut être rédigé en texte libre ou selon un gabarit ; ceux de Cockburn (2001) sont les plus répandus (p. 137).

La figure 12.1, équivalente à la story « A Recruiter can pay for a job posting with a credit card », contient : titre, acteur principal (Recruiter), niveau (*actor goal*), précondition (les informations de l'offre sont saisies mais non visibles), garanties minimales (aucune), garanties de succès (offre publiée, carte débitée), un scénario nominal en cinq étapes et des extensions (p. 138). Le **Main Success Scenario** décrit le chemin nominal ; les **Extensions** décrivent les chemins alternatifs, souvent pour les erreurs, mais aussi pour des chemins secondaires réussis comme l'extension 3a (p. 137). Chaque chemin est appelé un *scenario* : le scénario alternatif 1, 2, 2a, 2a1, 2, 3, 4, 5 est une séquence, pas un document séparé (p. 137).

#### Granularité : la story est un scénario, pas le cas d'utilisation

Les deux artefacts sont dimensionnés pour délivrer de la valeur métier, mais la story est maintenue plus petite par des contraintes explicites — Cohn donne l'exemple de dix jours de développement maximum — afin de servir à la planification (p. 137). Un cas d'utilisation couvre presque toujours une portée bien plus large.

D'où l'observation centrale : une story est proche d'**un seul scénario** du cas d'utilisation. La story « A Recruiter can pay for a job posting with a credit card » correspond au scénario nominal de la figure 12.1 ; mais une story peut aussi correspondre à une extension : « When a user tries to use an expired credit card the system prompts her to enter a different credit card » équivaut à l'extension 2b (p. 137). Il n'y a donc pas de correspondance bijective story ↔ scénario nominal.

#### Complétude : la carte plus les tests

James Grenning : le texte d'une carte de story « plus acceptance tests are basically the same thing as a use case » (p. 137). Traduction de Cohn : la carte correspond au scénario nominal, les tests d'acceptation correspondent aux extensions (p. 137-138). Les tests donnés en exemple — Visa/MasterCard/American Express en succès, Diner's Club en échec, numéros de carte bons, mauvais ou absents, cartes expirées, montants divers dont un au-delà de la limite — recoupent les extensions de la figure 12.1 (p. 138-139).

La différence de complétude n'est donc pas une différence de nature : c'est une différence de **support**. Le cas d'utilisation écrit les alternatives dans le document ; la story les confie aux tests et à la conversation.

#### Longévité

Les cas d'utilisation sont souvent des artefacts permanents, qui vivent aussi longtemps que le produit est développé ou maintenu. Les stories, elles, ne sont pas destinées à survivre à l'itération où elles ont été ajoutées ; beaucoup d'équipes archivent les cartes, d'autres les déchirent (p. 139). C'est un critère de discrimination immédiat : un artefact qu'on conserve pour toujours n'est pas une story.

#### L'hypothèse d'interface cachée

Les cas d'utilisation sont plus enclins à contenir des détails d'interface, malgré les mises en garde (Cockburn 2001 ; Adolph, Bramble et al. 2002), pour deux raisons : ils produisent beaucoup de papier et il n'y a pas d'autre endroit où mettre les exigences d'interface ; leurs rédacteurs se concentrent trop tôt sur l'implémentation plutôt que sur les objectifs métier (p. 139).

La figure 12.2 (« Compose and send email message ») est l'exemple négatif : elle présuppose un menu « New Message », une boîte de dialogue de composition, des champs destinataire et objet, un bouton Send (p. 139). Ces hypothèses, apparemment anodines, interdisent une interface où l'on cliquerait sur le nom d'un destinataire pour initier le message, et excluent la reconnaissance vocale (p. 140). La story équivalente — « A user can compose and send email messages » — ne porte aucune hypothèse cachée ; l'interface surgira pendant la conversation avec le client (p. 140).

Les **cas d'utilisation essentiels** de Constantine et Lockwood (1999) sont la réponse à ce problème : un cas d'utilisation dépouillé des hypothèses technologiques et des détails d'implémentation. Le tableau 12.1 met face à face intention de l'utilisateur et responsabilité du système : composer un message, indiquer les destinataires, collecter contenu et destinataires, envoyer le message, envoyer (p. 140). Ce qui est intéressant, note Cohn, c'est que ces intentions utilisateur pourraient être **directement interprétées comme des stories** (p. 140).

#### Finalité, et le cas du « use case brief »

Les deux artefacts sont écrits pour des buts différents (Davies 2001) : le cas d'utilisation est dans un format acceptable à la fois par le client et par les développeurs, afin que chacun puisse le lire et l'approuver ; sa fonction est de **documenter un accord**. La story sert à la planification de release et d'itération, et de **placeholder** pour les conversations sur les besoins détaillés (p. 140).

Le *use case brief* de Cockburn, rédigé en texte non structuré, en diffère de deux façons : sa portée reste celle d'un cas d'utilisation, donc il raconte généralement plus d'une story ; et il est destiné à vivre aussi longtemps que le produit, alors que la story est jetée (p. 140).

Dernière opposition, qui résume tout : les cas d'utilisation sont généralement le **résultat** d'une activité d'analyse ; les stories sont des **notes** qui servent à initier des conversations d'analyse (p. 141). C'est peut-être la formulation la plus opérationnelle du chapitre.

### 3. User Stories Aren't Scenarios (p. 141)

C'est la section la plus importante du fichier, et la plus mal comprise en pratique, parce que le mot « scénario » y a deux sens qu'il faut séparer.

#### Deux sens du mot « scénario »

1. Dans un cas d'utilisation, un scénario est **un chemin** : le scénario nominal ou une extension (p. 137).
2. En design d'interaction (HCI), un scénario est « a detailed description of a user's interaction with a computer » (p. 141).

Cohn précise que les scénarios de design d'interaction ne sont pas les mêmes que les scénarios d'un cas d'utilisation ; ils sont typiquement **plus grands, plus englobants, qu'un cas d'utilisation entier** (p. 141). La hiérarchie implicite est donc : scénario d'interaction > cas d'utilisation > story.

#### Le scénario de Maria

Cohn donne un scénario complet (p. 141), dont voici la trame :

- Maria envisage de changer de carrière ; après le boom dot-com, elle a travaillé comme testeuse chez BigTechCo ; ancienne professeure de mathématiques au lycée, elle décide de retourner à l'enseignement.
- Elle va sur BigMoneyJobs.com, crée un compte avec identifiant et mot de passe, puis crée son CV.
- Elle cherche un poste de professeure de mathématiques dans l'Idaho, de préférence près de Coeur d'Alene où elle travaille actuellement.
- Elle trouve quelques offres correspondantes ; la plus intéressante est au North Shore School, un lycée privé de Boise.
- Elle a une amie, Jessica, à Boise ; elle lui envoie le lien de l'offre par courriel avec un mot demandant si elle connaît quelqu'un à l'école.
- Le lendemain matin, Jessica répond qu'elle ne connaît personne mais que l'école a une excellente réputation.
- Maria clique sur un bouton qui soumet son CV à North Shore.

Ce texte contient des éléments qui ne sont pas des exigences : l'histoire professionnelle de Maria, l'existence de Jessica, le délai d'un jour, la réputation de l'école. C'est précisément ce que Cohn appelle du **détail** — et c'est ce qui distingue le scénario du cahier des charges.

#### Les quatre éléments caractéristiques (Carroll 2000)

Un scénario comporte, selon Carroll (2000) :

- un **cadre** (*setting*) ;
- des **acteurs** ;
- des **objectifs** ;
- des **actions et événements** (p. 141-142).

Cohn détaille chacun :

- **Cadre** : le lieu où l'histoire se passe. Pour Maria, probablement son ordinateur personnel — mais comme ce n'est pas dit, cela pourrait être son bureau pendant la journée de travail (p. 142). Le cadre est donc une information narrative, pas une contrainte système.
- **Acteurs** : au moins un, parfois plusieurs. Maria est l'actrice principale parce que le scénario décrit surtout ses interactions ; Jessica est actrice secondaire parce qu'elle reçoit un courriel du système puis utilise le site pour consulter l'offre (p. 142). Différence décisive avec les cas d'utilisation : dans un scénario de design d'interaction, les acteurs sont **toujours des personnes, jamais d'autres systèmes** (p. 142).
- **Objectifs** : chaque acteur poursuit un ou plusieurs buts, principaux ou secondaires. L'objectif principal de Maria est de trouver un emploi approprié dans la région souhaitée ; ses objectifs secondaires incluent consulter le détail d'une offre ou partager une information avec une amie (p. 142). Le texte imprimé dit « viewing detailed information about a hotel » — coquille évidente pour un emploi dans un scénario de recherche d'emploi.
- **Actions et événements** : Carroll appelle cela l'**intrigue**. Ce sont les étapes qu'un acteur accomplit pour atteindre son but, ou la réponse du système. Chercher un emploi dans l'Idaho est une action de Maria ; l'affichage d'une liste d'offres correspondantes est l'événement réponse (p. 142).

#### Pourquoi une story n'est pas un scénario

La réponse de Cohn tient en une phrase : « The primary differences between user stories and scenarios are scope and detail » (p. 142). Trois conséquences.

**Premièrement, la portée.** Un scénario couvre généralement **plusieurs stories**. Le scénario de Maria contient au moins quatre stories possibles (p. 142) :

- un utilisateur peut envoyer l'information sur une offre à un ami par courriel ;
- un utilisateur peut créer un CV ;
- un utilisateur peut soumettre son CV à une offre correspondante ;
- un utilisateur peut chercher un emploi par région géographique.

**Deuxièmement, le détail.** Le scénario est beaucoup plus détaillé, mais d'un détail qui n'est pas du même type que celui d'une story : cadre, biographie, relations, chronologie. Ce détail sert à **comprendre une situation**, pas à **estimer un travail**. Une story ne peut pas être estimée à partir de l'histoire de Maria ; elle peut l'être à partir de « un utilisateur peut créer un CV ».

**Troisièmement, la fonction.** Une story est un placeholder pour une conversation et une unité de planification ; un scénario est un artefact de conception d'interaction, qui sert à explorer et à communiquer une situation d'usage. Un scénario n'est pas découpé pour être planifié ; une story l'est par construction.

#### Le scénario laisse lui aussi des détails ouverts

Point subtil, que Cohn prend soin d'établir : même avec leur luxe de détail, les scénarios — comme les stories — laissent des détails à régler en discussion (p. 142). Deux exemples sont donnés :

- Maria s'est connectée avec identifiant et mot de passe. Tous les utilisateurs doivent-ils se connecter ? Ou la connexion active-t-elle seulement certaines fonctionnalités qu'elle a utilisées, comme l'envoi de courriel ? (p. 142)
- Quand Jessica reçoit le courriel, contient-il les informations sur l'offre, ou seulement un lien vers une page du site ? (p. 142)

La leçon est double : le détail narratif ne garantit pas la précision des exigences, et l'absence de ces précisions n'est pas un défaut du scénario — c'est le point où la conversation doit commencer.

#### La hiérarchie complète

Le résumé du chapitre la formule explicitement : un scénario typique est bien plus grand qu'une story ; « One scenario may comprise multiple use cases, which, in turn, may comprise many user stories » (p. 143). La chaîne est donc :

**scénario d'interaction → plusieurs cas d'utilisation → plusieurs stories → tests d'acceptation**

Et à l'intérieur d'un cas d'utilisation, les scénarios au sens 1 (nominal, extensions) sont les chemins ; une story correspond à l'un de ces chemins, ou à un morceau de l'un d'eux.

#### Tableau : les quatre artefacts

| Critère | Exigence IEEE 830 | Cas d'utilisation | Scénario d'interaction | Story |
|---|---|---|---|---|
| Unité | une phrase « The system shall… » | un acteur, un objectif, des chemins | un récit d'interaction situé | un objectif utilisateur estimable |
| Portée | micro, emboîtée | large | très large, plusieurs cas d'utilisation | petite, planifiable |
| Détail | précis mais atomisé | structuré, souvent avec interface | narratif, contexte et biographie | volontairement insuffisant |
| Durée de vie | document de projet | artefact permanent | artefact de conception | l'itération |
| Fonction | documenter un accord | documenter un accord | explorer une situation | planifier et déclencher la conversation |
| Risque principal | illisibilité, coût tardif | hypothèses d'interface, lourdeur | confondre contexte et exigence | relations entre stories, traçabilité |

### 4. Ce que le chapitre 12 ajoute au-delà des définitions

Trois idées méritent d'être retenues comme critères de diagnostic, et pas seulement comme taxonomie.

**Le test de la phrase unique.** Si l'on ne peut pas dire en une phrase d'objectif utilisateur ce que l'artefact apporte, on est probablement en train d'écrire une exigence ou un scénario, pas une story.

**Le test de la durée de vie.** Si l'artefact doit survivre à l'itération, ce n'est pas une story. Ce critère est plus fiable que la forme : une carte peut ressembler à une story et être conservée comme un contrat.

**Le test de l'interface.** Si l'artefact nomme un menu, un bouton, un champ ou un écran, il a déjà tranché une question de conception. La story laisse cette question à la conversation (p. 140).

---

## Chapitre 13 — Pourquoi les stories ?

Cohn annonce huit avantages (p. 145), puis trois objections (p. 153). L'ordre compte : les avantages ne sont pas indépendants, ils dérivent tous du même choix — privilégier la conversation et le report du détail.

### 1. Communication verbale

L'argument est présenté par une plaisanterie sur la tradition orale : les mythes et l'histoire se transmettaient oralement jusqu'à ce qu'un dirigeant athénien fasse écrire *L'Iliade* pour ne pas l'oublier. « Our memories must have been a lot better back then and must have started to fade sometime in the 1970s » — puisqu'on ne pouvait même plus retenir « The system shall prompt the user for a login name and password » (p. 145). L'ironie vise la prétention de l'écriture à remplacer la mémoire.

Le diagnostic central : « We shifted focus to a shared document and away from a shared understanding » (p. 146). L'illusion est que tout écrire et tout approuver supprime le désaccord. En réalité, le client obtient « the developers' interpretation of what was written down » (p. 146), qui peut ne pas être ce qu'il voulait.

Trois exemples montrent l'imprécision du langage écrit :

- **Le menu.** « Entrée comes with choice of soup or salad and bread. » Deux lectures possibles : soupe ou (salade et pain), ou (soupe ou salade) et pain (p. 146). La serveuse lève l'ambiguïté en parlant — « Would you like soup or salad? » — et en posant une corbeille de pain sur la table.
- **Buffalo.** « Buffalo buffalo buffalo » et « Buffalo buffalo Buffalo buffalo » : selon que *buffalo* désigne le bison, la ville ou le verbe « intimider », les deux phrases signifient des choses différentes (p. 146). L'exemple est extrême, mais Cohn le juge à peine pire que « The system should prominently display a warning message whenever the user enters invalid data » (p. 146) : que signifie *should* ? que signifie *prominently* ? (p. 147)
- **Le nom de dossier.** « The user can enter a name. It can be 127 characters. » On ne sait pas si le nom est obligatoire, si une valeur par défaut existe, ni si une autre longueur est admise (p. 147).

Cohn ne nie pas les avantages de l'écrit : il pallie les limites de la mémoire à court terme, les distractions et les interruptions (p. 147). Mais il soutient que les sources de confusion liées à l'imprécision et aux sens multiples disparaissent si l'on parle. L'oral a ses propres problèmes, mais il permet une **boucle de rétroaction courte** et un apprentissage mutuel ; surtout, il n'a pas la fausse apparence de précision de l'écrit : « No one signs off on a conversation and no one points to it and says, "Right there, three months ago on a Tuesday, you said passwords could not contain numbers." » (p. 147)

Le but n'est pas de tout documenter : c'est d'écrire « a few short placeholding sentences » qui rappellent aux développeurs et aux clients de tenir de futures conversations (p. 147). Cohn note qu'il utilise intensivement le courriel, mais que pour un sujet compliqué il décroche le téléphone ou va voir la personne (p. 147).

Il termine par la critique des formations aux « perfect requirements » : même si chaque phrase était parfaite, deux problèmes subsistent — les utilisateurs affinent leurs opinions en apprenant, et rien ne garantit que la somme des parties parfaites forme un tout parfait (p. 147). Tom Poppendieck : « 100 perfect left shoes does not yield a single perfect pair of shoes » (p. 147). L'objectif valable n'est pas la perfection, c'est « to augment adequate stories with frequent conversations » (p. 148).

### 2. Compréhensibles par tous

Les cas d'utilisation et les scénarios ont déjà un avantage sur IEEE 830 : ils sont compréhensibles par les utilisateurs et les développeurs, alors qu'un document IEEE 830 contient trop de jargon technique pour les utilisateurs et trop de jargon métier pour les développeurs (p. 148).

Les stories vont plus loin. Constantine et Lockwood (1999) ont observé que l'accent mis par les scénarios sur le réalisme et le détail peut **obscurcir les questions plus larges** et rendre difficile la compréhension de la nature fondamentale des interactions (p. 148). Les stories, ternes et toujours écrites pour montrer une valeur client ou utilisateur, sont immédiatement compréhensibles par les gens du métier comme par les développeurs (p. 148).

Cohn ajoute une étude de la fin des années 1970 (Bower, Black et Turner 1979) : les gens mémorisent mieux des événements organisés en histoires, et se souviennent mieux non seulement des actions énoncées mais aussi des actions **inférées** (p. 148). D'où l'argument : des stories plus courtes qu'une spécification ou qu'un cas d'utilisation produisent néanmoins un meilleur rappel, parce qu'elles sont écrites et discutées comme des histoires.

### 3. La bonne taille pour planifier

Prioriser des exigences IEEE 830 produit régulièrement le même résultat : environ 90 % de mandatory, 5 % de très souhaitable mais différable brièvement, 5 % différable plus longtemps (p. 148). Cohn explique pourquoi avec un exemple emboîté : 4.6 (réserver une chambre par carte), 4.6.1 (accepter Visa, MasterCard, American Express), 4.6.1.1 (vérifier que la carte n'a pas expiré), 4.6.2 (débiter le tarif indiqué), 4.7 (numéro de confirmation unique) (p. 148-149).

Chaque niveau d'imbrication exprime une relation. Il est irréaliste de croire qu'un client pourra prioriser 4.6.1.1 séparément de 4.6.1 ; et si des éléments ne peuvent être ni priorisés ni développés séparément, peut-être ne devraient-ils pas être écrits séparément — s'ils le sont seulement pour être testés isolément, autant écrire directement les tests (p. 149). Sur des milliers ou des dizaines de milliers de phrases, la priorisation est structurellement impossible.

Les cas d'utilisation et les scénarios souffrent du problème inverse : ils sont trop gros. Prioriser quelques dizaines de cas d'utilisation est parfois facile, mais le résultat est rarement utile, car il est rare que tous les éléments de priorité 1 soient plus importants que tous ceux de priorité 2 (p. 149). Beaucoup de projets corrigent cela en écrivant beaucoup de petits cas d'utilisation — et basculent trop loin dans l'autre sens (p. 149).

La story se situe entre les deux : assez petite pour être planifiée, assez grosse pour porter une valeur. Le résumé du chapitre le dit avec précision : les stories sont « typically smaller in scope than use cases and scenarios but larger than IEEE 830 statements » (p. 154).

### 4. Compatible avec le développement itératif

On n'a pas besoin d'écrire toutes les stories avant de coder la première : on en écrit quelques-unes, on code, on teste, on recommence, à n'importe quel niveau de détail (p. 149). L'exemple est l'epic « the user can compose and send email », qu'on peut découper plus tard en une douzaine de stories : composer un message, inclure des graphiques, envoyer, planifier l'envoi à une heure donnée (p. 150).

Les scénarios et les documents IEEE 830 ne se prêtent pas à ces niveaux progressifs de détail. Un document IEEE 830 implique que, si aucune phrase « The system shall… » n'existe, alors le système ne doit pas le faire — ce qui rend impossible de distinguer une exigence manquante d'une exigence pas encore écrite (p. 150). Quant aux scénarios, leur puissance est dans le détail : commencer sans détail pour en ajouter progressivement n'a pas de sens et les viderait de leur utilité (p. 150).

Les cas d'utilisation peuvent, eux, être écrits à des niveaux progressifs, et Cockburn (2001) propose d'excellentes manières de le faire. Mais la plupart des organisations définissent un **gabarit standard** et imposent que tous les cas d'utilisation s'y conforment ; beaucoup de gens se sentent alors obligés de remplir chaque case. Fowler (1997) appelle cela le *completism* (p. 150). En pratique, peu d'organisations arrivent à écrire certains cas d'utilisation au niveau résumé et d'autres au niveau détaillé. Les stories conviennent aux complétistes parce que, « so far — no one has proposed a template of fields to be written for each story » (p. 150).

### 5. Différer le détail

Une story de niveau objectif — « A Recruiter can post a new job opening » — peut être écrite comme placeholder, puis remplacée par plus de détails quand ceux-ci deviennent importants (p. 150). Cela rend les stories adaptées aux projets sous contrainte de temps : une équipe écrit très vite quelques dizaines de stories pour se faire une idée d'ensemble, puis plonge dans le détail de quelques-unes et commence à coder bien plus tôt qu'une équipe qui se sent obligée de terminer une spécification IEEE 830 (p. 150).

Le report n'est pas de la paresse : c'est un choix de **séquencement**. On reporte le détail qui n'a pas encore d'usage décisionnel.

### 6. Développement opportuniste

Cohn rappelle la tentation : écrire toutes les exigences, puis « penser » la solution de haut en bas. Parnas et Clements (1986) ont montré, selon lui, qu'on ne verra jamais un projet fonctionner ainsi, pour cinq raisons (p. 151) :

- les utilisateurs et clients ne savent généralement pas exactement ce qu'ils veulent ;
- même si les développeurs connaissent toutes les exigences, beaucoup de détails nécessaires n'apparaissent qu'en développant ;
- même si tous les détails étaient connus d'avance, les humains sont incapables d'en comprendre autant ;
- même si on pouvait tout comprendre, les changements de produit et de projet arrivent ;
- les gens font des erreurs.

L'étude de Guindon (1990) est mobilisée : des développeurs confrontés à la conception d'un système de contrôle d'ascenseur sont observés et filmés ; ils ne suivent pas du tout une démarche descendante, mais une démarche **opportuniste**, passant librement des exigences à l'invention et à la discussion de scénarios d'usage, puis à la conception à divers niveaux d'abstraction (p. 151).

Les stories répondent aux cinq problèmes par leur dépendance à la conversation et leur facilité à être écrites et réécrites à divers niveaux de détail : elles ne supposent pas que l'utilisateur connaisse et communique d'avance ses besoins exacts, ni que le développeur comprenne une masse de détails, et elles embrassent le changement (p. 151). Puisqu'aucun processus ne peut aller linéairement des exigences de haut niveau au code, les stories permettent de circuler entre les niveaux (p. 152).

### 7. Design participatif

Les stories, comme les scénarios, sont engageantes : parler des objectifs des utilisateurs plutôt que des attributs d'un système produit des discussions plus intéressantes, et beaucoup de projets ont échoué faute de participation des utilisateurs (p. 152).

En design participatif (Kuhn et Muller 1993 ; Schuler et Namioka 1993), les utilisateurs font partie de l'équipe qui conçoit le comportement de leur logiciel. Ils n'y entrent pas par décret managérial — « Thou shalt form a cross-functional team and include the users » — mais parce que les techniques d'exigences et de conception les engagent (p. 152). Ils participent par exemple au prototypage de l'interface dès le début, et non seulement une fois un premier prototype disponible (p. 152).

Le contraste est avec le **design empirique**, où les concepteurs décident en étudiant les utilisateurs potentiels et les situations d'usage ; il repose sur l'entretien et l'observation, mais les utilisateurs ne deviennent pas de vrais participants (p. 152).

L'argument de Cohn sur l'accessibilité est précis : stories et scénarios sont dépourvus de jargon technique, donc pleinement compréhensibles ; un cas d'utilisation bien écrit peut éviter le jargon, mais le lecteur doit apprendre à interpréter son format — peu de lecteurs novices comprennent d'emblée les extensions, préconditions et garanties ; un document IEEE 830 cumule le jargon et la difficulté d'un long document hiérarchique (p. 152). Cette accessibilité alimente un cercle vertueux : les utilisateurs apprennent à formuler leurs besoins dans des stories utiles aux développeurs, et les développeurs s'engagent davantage (p. 152).

### 8. Connaissance tacite

Par l'accent mis sur la communication en face à face, les stories favorisent l'accumulation de **connaissance tacite** dans l'équipe : plus les développeurs et les clients se parlent, plus le savoir se construit (p. 153). Cohn ne définit pas la notion davantage ; il l'utilise au sens courant d'un savoir partagé qui ne s'écrit pas.

### 9. « Why Not Stories? » — les trois objections

Cohn termine par les inconvénients, et il faut les retenir avec la même précision que les avantages.

**Objection 1 — les relations entre stories.** Sur un grand projet comportant beaucoup de stories, il est difficile de comprendre les relations entre elles. On peut atténuer le problème en utilisant des rôles et en gardant les stories à un niveau moyen ou élevé jusqu'au moment de les développer (p. 153). Les cas d'utilisation ont une hiérarchie inhérente qui aide face à un grand nombre d'exigences : un seul cas d'utilisation, par son scénario nominal et ses extensions, rassemble l'équivalent de plusieurs stories (p. 153). C'est un avantage réel de l'artefact que Cohn vient de critiquer.

**Objection 2 — la traçabilité.** Si le processus impose une traçabilité exigences → tests, il faut augmenter les stories avec de la documentation. Cela peut rester très léger : dans un projet sous-traité pour une grande entreprise certifiée ISO 9001, l'équipe produisait au début de chaque itération un document listant les stories prévues ; les noms des tests étaient ajoutés au fur et à mesure ; le document était tenu à jour en ajoutant ou retirant les stories entrant ou sortant de l'itération. Coût estimé : « probably cost us an hour a month » (p. 153).

**Objection 3 — l'échelle.** Les stories excellent à accroître la connaissance tacite dans une équipe, mais passent mal à l'échelle des très grandes équipes : certaines communications doivent être écrites, sinon l'information ne se diffuse pas (p. 153). Cohn assume le compromis : beaucoup de gens savent peu (documents écrits, faible bande passante) contre moins de gens savent beaucoup (conversations en face à face, haute bande passante) (p. 153).

### 10. Responsabilités

Le chapitre se clôt sur deux responsabilités (p. 155) :

- le développeur doit comprendre **pourquoi** il a choisi sa technique, et connaître les avantages des autres approches ainsi que les cas où elles conviennent — par exemple, si un désaccord persiste sur une fonctionnalité, discuter un scénario de design d'interaction ou développer un cas d'utilisation peut aider ;
- le client doit devenir un participant actif de la conception de ce que fera son logiciel, puisque c'est l'un des principaux avantages des stories.

Cette double responsabilité est ce qui empêche de lire le chapitre 12 comme un simple rejet : les artefacts concurrents restent des outils disponibles, à mobiliser quand la situation l'exige.

---

## Ce que le livre affirme sans le prouver

- **Le lien entre forme IEEE 830 et échec de projet.** Cohn décrit un « warning sign » et un mécanisme de responsabilité, mais ne présente aucune donnée reliant le format « The system shall… » à un taux d'échec, à un coût ou à une qualité moindre. Le lien est argumenté par le raisonnement et l'anecdote, pas mesuré (p. 134-136).
- **L'impossibilité de spécifier entièrement.** « It is effectively impossible to write all of a system's requirements this way » (p. 134) est posé comme un fait d'expérience. Les cinq raisons de Parnas et Clements (1986) sont des affirmations générales, pas des résultats expérimentaux (p. 151).
- **Les études citées.** Bower, Black et Turner (1979) est résumé en deux phrases, sans protocole ni taille d'échantillon (p. 148) ; Guindon (1990) est décrit comme une observation filmée d'un « small set of software developers » sur un seul problème, sans chiffres (p. 151). Ces études sont convoquées comme illustrations, pas comme preuves.
- **Le 90/5/5 de la priorisation.** Présenté comme « the usual result », sans source ni échantillon (p. 148).
- **Le coût d'une heure par mois.** Anecdote d'un projet unique, non vérifiable et probablement dépendante de l'échelle (p. 153).
- **La supériorité de compréhension des stories.** L'affirmation que les stories sont « always readily comprehensible » (p. 148) est absolue et non testée ; elle repose sur la concision et l'absence de jargon, pas sur une mesure de compréhension.
- **L'effet du support sur le rappel.** Le passage de l'étude de 1979 à la conclusion que « recall will be greater » pour les stories du projet est une extrapolation (p. 148).
- **L'absence de gabarit de story.** « So far — no one has proposed a template of fields » (p. 150) est une affirmation datée de 2004 ; elle ne prouve pas qu'un gabarit serait nuisible, seulement qu'il n'était pas imposé à l'époque.
- **Le procès de l'interface dans les cas d'utilisation.** Les figures 12.1 et 12.2 sont des exemples choisis par l'auteur ; ils montrent une dérive possible, pas une propriété nécessaire du format. Cohn le reconnaît en partie en citant les cas d'utilisation essentiels (p. 140).
- **La typologie des scénarios.** La distinction scénario d'interaction / scénario de cas d'utilisation est nette dans le livre, mais elle dépend d'usages de vocabulaire variables selon les communautés ; Cohn ne discute pas ces variations au-delà de la note liminaire (p. 141).
- **Le coût du changement de périmètre.** L'argument que le « change of scope » est un contresens est normatif : il redéfinit ce qui devrait compter comme périmètre (les objectifs) plutôt que de démontrer que la pratique est inefficace (p. 135).

## Ce qu'un agent peut conclure, et ce qu'il ne peut pas

**Ce qu'il peut conclure.**

- Distinguer les artefacts par des critères observables : une story est courte, estimable, centrée sur un objectif utilisateur, destinée à une itération, et laisse l'interface ouverte ; un cas d'utilisation est plus large, plus complet, plus durable et sert d'accord ; un scénario d'interaction est plus large encore, narratif, et couvre plusieurs stories (p. 137-143).
- Choisir l'artefact selon la fonction : scénario pour explorer une situation, cas d'utilisation pour figer un accord ou couvrir un domaine complexe, story pour planifier et déclencher la conversation, test d'acceptation pour expliciter les variantes (p. 140, 143, 155).
- Utiliser la question « comment et pourquoi cette fonctionnalité sera-t-elle utilisée ? » comme filtre de périmètre, avec l'effet documenté par Berczuk : la fonctionnalité disparaît parfois (p. 136).
- Découper une story trop grosse en stories plus petites, et remonter à un scénario ou à un cas d'utilisation quand la compréhension d'ensemble manque (p. 150, 153).
- Refuser de traiter un scénario comme une story : il contient du contexte non estimable et couvre plusieurs unités de planification (p. 142).
- Reconnaître qu'un document de style IEEE 830 peut rester nécessaire pour la traçabilité, à condition de le produire de façon légère et continue plutôt qu'exhaustive et préalable (p. 153).

**Ce qu'il ne peut pas conclure.**

- Que les stories sont **toujours** supérieures. Cohn lui-même liste trois inconvénients sérieux — relations entre stories, traçabilité, échelle — et reconnaît que les cas d'utilisation ont une hiérarchie utile (p. 153).
- Qu'il faut supprimer les cas d'utilisation ou les scénarios. Le livre en recommande l'usage lorsque la compréhension d'une fonctionnalité bloque (p. 155).
- Qu'un projet sans documentation écrite est conforme à la méthode. Le livre parle de conversations **et** de placeholders écrits, et admet que la trace écrite reste nécessaire à grande échelle (p. 147, 153).
- Qu'on peut chiffrer le gain des stories. Aucune métrique de productivité, de qualité ou de coût n'est fournie ; l'argument est qualitatif.
- Que la frontière story / cas d'utilisation est stable. Elle dépend de la taille de la story, du gabarit adopté et de l'usage de l'organisation ; Cohn lui-même signale que beaucoup de petits cas d'utilisation finissent par ressembler à des stories (p. 149).
- Que la distinction story / scénario se lit dans la forme du texte. Un récit court peut être un scénario minimal, et une story peut être rédigée de façon narrative ; le critère est la **fonction** (planifier, estimer, placeholder) et la **portée**, pas la longueur apparente (p. 142).
- Que le vocabulaire du livre est normatif. « Scenario », « use case » et « story » ont des acceptions différentes selon les écoles ; le livre fixe les siennes pour les besoins de sa démonstration (p. 141).

**Le point le plus transférable.** La section sur les scénarios (p. 141-142) donne un critère qui vaut au-delà du livre : un artefact qui contient du contexte non décisionnel n'est pas une unité de planification. Inversement, une story qui ne peut pas être comprise sans son contexte est probablement un scénario déguisé — et doit être soit découpée, soit assumée comme artefact d'exploration.
