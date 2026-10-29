# Proxies et tests d'acceptation — chapitres 5-6

Source : Mike Cohn, *User Stories Applied for Agile Software Development*, 2004. Pagination :
pages imprimées 55-74 (PDF 78-97).

## Chapitre 5 — Working with User Proxies

### Le point de départ : l'utilisateur réel est irremplaçable

Cohn ouvre sur une exigence qu'il ne négociera pas : « It is vital that a project include one or
more real users on the customer team » (p. 55). La raison est épistémique, pas politique :
d'autres peuvent *deviner* ce que veut un utilisateur, seule une personne qui utilise réellement
le logiciel le *sait*. Le proxy est donc posé d'emblée comme un pis-aller, jamais comme un
équivalent.

L'accès est souvent bloqué : produit shrinkwrap dont les utilisateurs sont dispersés dans le pays,
ou logiciel interne dont on vous dit que vous ne pouvez pas parler aux utilisateurs. Quand on ne
peut pas réunir assez d'utilisateurs pour représenter les différents points de vue, il faut
recourir à des *user proxies* — des gens qui ne sont pas nécessairement utilisateurs, mais dont le
rôle sur le projet est de représenter les utilisateurs. Leur choix est critique : il faut examiner
parcours et motivations. « A user proxy with a marketing background will approach the stories
differently than will a user proxy who is a domain expert » (p. 55). Tout le chapitre explicite
cette phrase.

### The Users' Manager

Cas le plus fréquent en interne : l'organisation refuse l'accès libre aux utilisateurs mais
concède leur manager. Cohn est net : « Consider this a bait-and-switch unless the manager is also
a true user of the software » (p. 55). Et même si le manager utilise le logiciel, ses schémas
d'usage diffèrent presque certainement de ceux d'un utilisateur typique.

Exemple d'un centre d'appels : l'équipe reçoit accès aux superviseurs de shift. Ceux-ci utilisent
le logiciel, mais réclament surtout de la gestion de files d'appels et du transfert entre agents —
fonctions de quasi aucune importance pour les agents supervisés, véritables destinataires du
produit. Sans insistance des développeurs pour accéder à des utilisateurs plus typiques, ces
fonctionnalités peu fréquentes auraient été surpondérées (p. 55-56).

Variante d'ego : le manager s'auto-désigne porte-parole parce qu'elle estime connaître mieux que
ses utilisateurs ce dont ils ont besoin. Elle reconnaît ne pas être une utilisatrice typique mais
revendique la légitimité. Le développeur doit alors contourner partiellement sans offenser (renvoi
p. 61).

**Encadré « Five Minutes Does Not Equal One Minute » (p. 56).** Sur un projet interne, la « user »
est une vice-présidente qui n'utilise jamais le logiciel et a plusieurs niveaux de managers entre
elle et les utilisateurs finaux. Elle priorise la vitesse des requêtes base de données. L'équipe
est perplexe : elle mesure quotidiennement les temps d'exécution, sans signe de problème. La VP
affirme pourtant que certaines requêtes prennent « up to five minutes ». L'historique montre
quelques requêtes d'une minute — long, mais dans l'enveloppe attendue vu le volume et la rareté de
ce type de recherche. La chaîne d'amplification est reconstituée : l'utilisateur dit une minute à
son manager, le manager dit deux minutes à la VP pour être entendu, la VP dit cinq minutes aux
développeurs. « Users' managers can be sources of misinformation. Whenever possible, corroborate
their statements by talking to real users » (p. 56). Coût du proxy : non pas malveillance, mais
**déformation hiérarchique** de l'information, indétectable sans source indépendante.

### A Development Manager

Cohn le classe parmi les pires choix possibles, sauf si le logiciel s'adresse précisément à des
managers de développement (p. 57). Trois raisons :

1. **Conflit d'intérêts technique** : il peut prioriser des stories parce qu'elles accélèrent
   l'introduction d'une technologie qui l'enthousiasme.
2. **Objectifs corporate non alignés** : son bonus annuel peut être indexé sur une date de
   livraison, ce qui le conduit à considérer le projet terminé plus tôt qu'un utilisateur réel.
3. **Absence d'expérience pratique** : la plupart n'ont pas utilisé le logiciel qu'ils font
   construire et ne sont pas experts du domaine.

Nuance : s'il est *aussi* expert du domaine, le traiter comme tel et lire la section suivante
avant de décider.

### Salespersons

Le commercial est un mauvais proxy par **biais de mémoire commerciale** : la story la plus
importante pour lui est celle dont l'absence lui a coûté la dernière vente. « If she lost a sale
because the product does not have an undo feature, you can bet that the undo story card will be
instantly sorted right to the top of the pile » (p. 57). Écrire une ou deux stories
supplémentaires pour une vente perdue peut être souhaitable ; une entreprise qui sur-réagit à
chaque vente perdue perd la vision stratégique de long terme.

Il garde une valeur irremplaçable : c'est un **canal vers les utilisateurs**. Cohn recommande
introductions, appels, visites clients, et même tenir un stand au salon professionnel du secteur
(p. 57).

**Encadré « Talk to Your Users » (p. 58).** En 1995, une équipe doit créer l'un des premiers
grands sites d'information santé, sans concurrent pour s'inspirer. Le proxy est un directeur issu
du marketing ; son parcours lui fait pourtant comprendre l'intérêt de parler aux futurs
utilisateurs, mais sous pression de délai il construit le site à l'intuition. Un mois après le
lancement, Cohn entre dans son bureau : sur l'écran, un site pornographique. Le directeur ne le
regarde même pas — il fixe le compteur de visites et dit du site concurrent : « they've had
100,000 hits since yesterday. We've had 200 » (p. 58). « If you want your software to be used, you
have to talk to those who will use it » (p. 58).

### Domain Experts

Les experts du domaine (ou *subject matter experts*) sont critiques par leur compréhension du
domaine. Cohn oppose deux expériences : le logiciel pour avocats et paralegals, complexe mais
compréhensible ; puis le logiciel pour généticiens statisticiens, saturé de *phenotype*,
*centimorgan*, *haplotype*, où chaque développeur dépendait fortement d'un expert (p. 58).

La valeur du proxy dépend d'un critère précis : est-il utilisateur **actuel ou récent** du type de
logiciel visé ? Exemple de la paie : on veut un CPA (Certified Public Accountant) comme expert,
mais les utilisateurs seront des employés de paie, pas des CPA — et ce sont eux qui donneront les
meilleures stories. « Domain experts are ideal resources when building a domain model and
identifying business rules, but workflow and usage issues are better derived from actual users »
(p. 58). Second risque : l'expert écrit pour des utilisateurs qui lui ressemblent ; le produit
devient trop complexe ou inadapté au public visé (p. 59).

### The Marketing Group

Cohn s'appuie sur Larry Constantine et Lucy Lockwood (1999) : les groupes marketing comprennent
les *marchés* plutôt que les *utilisateurs* (p. 59). Conséquence typique : focalisation sur la
**quantité** de fonctionnalités plutôt que sur leur **qualité**. Le marketing peut orienter les
priorités relatives de haut niveau, mais manque souvent de finesse pour le détail des stories.

### Former Users, puis Customers

Un ancien utilisateur peut être excellent si son expérience est très récente ; vérifier comme
toujours l'alignement de ses objectifs et incitations (p. 59).

Distinction fondatrice : « Customers are those who make the buying decision; they are not
necessarily users of the software » (p. 59). Il faut considérer leurs désirs parce que « they, not
your users, are the ones who write the check » (p. 59), sauf lorsque clients et utilisateurs sont
les mêmes personnes.

Exemple : la bureautique en entreprise. La DSI choisit le traitement de texte pour tous les
salariés ; elle est le client, tous les salariés sont utilisateurs — y compris la DSI, qui est les
deux. Le produit doit avoir assez de fonctionnalités pour que les utilisateurs ne crient pas trop
fort, mais aussi celles qui séduisent le décideur : la sécurité, sans importance pour
l'utilisateur de bureautique, est vitale pour la DSI (p. 59-60).

**Encadré « Talk to Your Users Redux » (p. 60).** Une entreprise vend des livres imprimés de
règles médicales négociées entre hôpitaux et assureurs — une appendicectomie n'est justifiée que
si, entre autres, le nombre de globules blancs dépasse un seuil. Le groupe marketing sert de proxy
client pour le logiciel qui remplace le papier. Il refuse de parler aux utilisateurs des livres,
estimant savoir ce qu'ils veulent, choisit une métaphore de livre et livre un « automated book »
au lieu d'exploiter la flexibilité du logiciel ; les utilisateurs sont déçus — l'entreprise aurait
pu le savoir très tôt avec de vrais utilisateurs (p. 60). Second cas : une application alimentée
depuis les systèmes existants des clients. Le client est le CIO, mais les utilisateurs de la
fonctionnalité sont les informaticiens qui écriront le programme d'extraction. Le CIO choisit XML,
technologie récente et « certainly sexier » qu'un CSV non standard ; à la livraison, les
utilisateurs refusent et auraient préféré le CSV, plus simple à générer. Des stories obtenues
directement des utilisateurs auraient évité ce temps perdu (p. 60).

### Trainers and Technical Support

L'intuition semble bonne — ils parlent aux utilisateurs toute la journée — et elle est trompeuse.
Avec un formateur comme proxy, on obtient un système **facile à former** ; avec quelqu'un du
support, un système **facile à supporter**. Le support sous-priorisera par exemple les
fonctionnalités avancées dont il anticipe la charge. Facilité de formation et maintenabilité sont
de bons objectifs, « but they are most likely not what a true user would prioritize » (p. 61).

### Business or Systems Analysts

Cohn est plus favorable : beaucoup d'analystes font de bons proxies parce qu'ils ont « one foot in
the technology world and one foot in the domain of the software » (p. 61). Un analyste qui
équilibre ces cultures *et* parle aux utilisateurs réels est souvent excellent. Deux défauts à
surveiller : **l'intuition au lieu de la recherche** (certains croient déduire depuis leur bureau
ce que veulent les utilisateurs) et **le sur-investissement dans l'amont** (trois semaines là où
un atelier de deux heures de modélisation de rôles et d'écriture de stories suffit à détailler un
plan de release à quatre mois).

### What to Do When Working with a User Proxy

Cohn concède qu'on peut écrire un excellent logiciel avec un proxy. Boîte à outils, classée par
situation.

**Utilisateurs existants mais accès limité (p. 62).** Travailler avec le proxy tout en établissant
une connexion avec des utilisateurs de terrain. Meilleure technique : demander la permission de
créer une *user task force*, de quelques utilisateurs réels jusqu'à deux douzaines. Elle sert de
caisse de résonance ; le proxy reste le décideur final. Il accepte généralement, « especially as
it gives her a safety net to protect her against bad decisions » (p. 62). Ensuite on lui transfère
de plus en plus de décisions quotidiennes : réunions par parties de l'application, puis
identification, écriture et priorisation des stories par la task force. Cas concret : itérations
d'un mois, premiers jours consacrés au prototypage et aux réunions de task force ; le proxy — ici
la manager des utilisateurs — garde le contrôle fin de la direction stratégique, les détails
d'implémentation passent à la task force (p. 62).

**Aucun utilisateur disponible (p. 62-63).** Trois techniques :

1. **Multiplier les proxies** pour éviter un système satisfaisant exactement une personne — et les
   prendre de *types différents* : expert du domaine avec quelqu'un du marketing, pas deux experts.
   Soit deux proxies désignés, soit un seul mais encouragé à s'appuyer sur des proxies informels.
2. **Analyser les concurrents** : quelles fonctionnalités sont citées dans les critiques, discutées
   dans les newsgroups, et sont-elles discutées parce que trop complexes à utiliser ? Cohn glisse
   un argument annexe : il n'a jamais vu un projet se conclure avec un modèle de use cases exact et
   à jour, alors qu'il en a vu beaucoup se conclure avec un guide utilisateur exact et à jour
   (p. 63).
3. **Livrer tôt**, même en préliminaire ou beta : cela révèle les écarts entre la pensée du proxy
   et celle des utilisateurs réels — et ouvre un canal de communication pour la suite (p. 63).

**« Can You Do It Yourself? » (p. 63).** Piège à éviter : croire qu'on connaît l'esprit de ses
utilisateurs et qu'on peut se passer du proxy. Chaque proxy a un défaut qui le rend inférieur à un
utilisateur réel, mais « most developers come with even more shortcomings for pretending to be a
real user » : pas de culture marketing pour arbitrer la valeur relative des fonctionnalités, pas
le contact client des commerciaux, pas l'expertise du domaine.

### Constituting the Customer Team

« A real user beats a proxy any time » (p. 63) : placer des utilisateurs réels dans l'équipe
client chaque fois que possible, compléter avec des proxies seulement ensuite, en faisant en sorte
que les forces d'un membre compensent les faiblesses d'un autre.

Cohn annonce **quatre étapes** et n'en développe que trois dans ce texte :

1. **Ajouter des utilisateurs réels**, un par type. Exemple d'une application santé dont les
   utilisateurs étaient des infirmières : l'équipe client comptait des généralistes, des
   spécialistes en oncologie, des spécialistes du diabète, etc. (p. 63-64).
2. **Désigner un champion de projet unique**, « first among equals ». En édition logicielle, très
   souvent un *product manager*. Il coordonne la collaboration de l'équipe client ; tous les
   membres sont responsables, dans la mesure de leurs moyens, d'un message cohérent : « While there
   may not be one customer, there must be one customer voice » (p. 64).
3. **Déterminer les facteurs critiques de succès**, variables selon les projets. Pour une nouvelle
   génération d'un produit existant, la facilité de migration des utilisateurs actuels est
   critique — on ajoute alors un formateur à l'équipe client pour couvrir ce facteur (p. 64).

[contenu manquant] La quatrième étape est annoncée mais non énumérée : la phrase « There are four
steps in creating a customer team » n'est suivie que de trois étapes développées.

### Les qualités d'un bon proxy (synthèse du chapitre)

Cohn ne donne pas de liste type, mais le chapitre permet de la reconstituer ; ces
critères sont donc une lecture, pas une citation.

- **Être utilisateur réel du type de logiciel visé**, ou l'avoir été très récemment (p. 58-59).
- **Avoir un usage représentatif**, pas un usage de bord : le manager, le superviseur ou
  l'expert ont des schémas d'usage qui ne sont pas ceux du plus grand nombre (p. 55, 58-59).
- **Avoir des objectifs alignés** avec ceux des utilisateurs réels — le contre-exemple est le
  manager de développement dont le bonus dépend d'une date (p. 57), ou le commercial jugé sur ses
  ventes (p. 57).
- **Rester en contact avec les utilisateurs de terrain**, directement ou par la task force
  (p. 61-62).
- **Connaître et déclarer ses biais** : c'est explicitement une responsabilité du client qui n'est
  pas utilisateur (p. 65).
- **Ne pas confondre son métier avec le besoin** : former, supporter, vendre ou comprendre un
  marché ne sont pas des besoins utilisateurs (p. 57-61).

### Responsabilités énoncées en fin de chapitre

Développeurs (p. 65) : aider l'organisation à choisir le bon client ; comprendre comment chaque
type de proxy raisonne et comment son parcours influence les interactions. Client (p. 65) : si
l'on n'est pas utilisateur du logiciel, savoir de quelle catégorie de proxy on relève ; connaître
ses biais et savoir les surmonter, en s'appuyant sur d'autres ou autrement.

## Chapitre 6 — Acceptance Testing User Stories

### À quoi servent les tests d'acceptation

Première raison : **capturer les détails issus des conversations** entre client et développeurs.
Plutôt que de longues listes « The system shall… », on utilise des tests pour remplir les détails
d'une story (p. 67).

Le test est un processus en **deux temps** : (1) des **notes de futurs tests** griffonnées au dos
des cartes, à tout moment, dès que quelqu'un pense à un test ; (2) leur transformation en **tests
complets** démontrant que la story a été correctement et complètement codée (p. 67). Pour « A
company can pay for a job posting with a credit card », les notes au dos seront : tester Visa,
MasterCard et American Express (succès) ; tester Diner's Club (échec) ; tester des numéros de
carte bons, mauvais et absents ; tester des cartes expirées ; tester différents montants, dont un
au-delà de la limite.

Ces notes **capturent les hypothèses du client**. Avec BigMoneyJobs, le client écrit « A Job
Seeker can view details about a specific job » ; la conversation identifie les faits à afficher —
titre, description, lieu, fourchette de salaire, modalités de candidature. Mais toutes les
entreprises ne fournissent pas tout : si aucun salaire n'est fourni, le client ne veut même pas
voir le libellé « Salary range ». Cette attente doit devenir un test, parce que le programmeur
peut supposer que toute annonce comporte un salaire (p. 67-68).

Deuxième fonction : fournir un **critère de fin**, meilleur moyen de ne pas mettre trop — ou pas
assez — de temps dans une story. Analogie domestique : quand sa femme fait un gâteau, son test
d'acceptation est de planter un cure-dent ; s'il ressort propre, le gâteau est cuit. Lui accepte
le gâteau en passant un doigt dans le glaçage et en goûtant (p. 68).

### Write Tests Before Coding

Les tests donnent aux programmeurs de l'information **avant** le code : le test « différents
montants, dont un au-delà de la limite » rappelle qu'il faut gérer le refus pour crédit
insuffisant ; sans lui, certains l'oublieront (p. 68). Trois moments d'écriture : quand client et
développeurs parlent de la story et veulent capturer des détails explicites ; lors d'un effort
dédié en début d'itération, **avant** la programmation ; quand de nouveaux tests sont découverts
pendant ou après la programmation.

Au début d'une itération, le client repasse sur les stories et écrit tous les tests auxquels il
pense, en posant quatre questions par story (p. 68) : de quoi les programmeurs ont-ils encore
besoin ? qu'est-ce que je suppose sur l'implémentation ? y a-t-il des circonstances où la story se
comportera différemment ? que peut-il mal se passer ?

**Story Card 6.1 (p. 69).** Sur un système de numérisation, un utilisateur peut scanner des pages
et les insérer dans un **nouveau** document ; si un document est déjà ouvert, l'application doit
prévenir et fermer le document courant. L'attente est ici au recto, mais pourrait être un test au
verso. L'essentiel : « the expectation is reflected somewhere on the card prior to the programmers
starting on the story » (p. 69). Sinon, les programmeurs coderaient vraisemblablement l'autre
comportement — insérer les pages dans le document courant.

### The Customer Specifies the Tests

Le logiciel réalise une vision portée par le client : les tests d'acceptation doivent donc être
spécifiés par le client. Celui-ci peut travailler avec un programmeur ou un testeur pour les
fabriquer, mais au minimum il doit **spécifier** les tests qui diront si la story est correctement
développée. L'équipe — surtout si elle compte des testeurs expérimentés — ajoutera généralement
des tests auxquels le client n'a pas pensé (p. 69).

### Testing Is Part of the Process

Contre-exemple : dans une entreprise, la testeur comprenait le logiciel par les programmeurs.
Ceux-ci codaient une fonctionnalité, l'expliquaient, elle validait que le programme faisait ce qui
avait été décrit. Les programmes passaient ces tests, puis se couvraient d'erreurs dès que les
utilisateurs s'en servaient. « The tester was testing that the programmer did what she said she
did. Without involvement from customers or users, no one was testing that the software did what
they wanted it to do » (p. 69-70).

Avec les user stories, le test est **partie du processus de développement**, et non
ce qui arrive « after coding is done » (p. 70). La spécification est souvent partagée entre un
*product manager* — les objectifs organisationnels — et un testeur — son « suspicious mindset ».
En début d'itération, ils spécifient ensemble autant de tests initiaux que possible ; puis, à
mesure que les détails se précisent, des tests supplémentaires apparaissent.

### How Many Tests Are Too Many?

Le client continue d'écrire des tests **tant qu'ils ajoutent de la valeur et de la
clarification** : inutile de tester qu'une Visa expirée est refusée si un test équivalent existe
pour une MasterCard expirée (p. 70). Une bonne équipe a par ailleurs des **tests unitaires** pour
beaucoup de cas de bas niveau — par exemple identifier le 30 février et le 31 juin comme dates
invalides. Le client n'est pas responsable de tous les tests possibles ; il concentre son effort
sur ceux qui clarifient l'intention de la story (p. 70).

### The Framework for Integrated Test

Un test d'acceptation démontre que l'application est acceptable aux yeux du client qui a guidé son
développement. Donc **c'est le client qui doit exécuter les tests**, au minimum à la fin de chaque
itération. Comme du code fonctionnel peut être cassé par l'itération suivante, il faut rejouer les
tests de **toutes** les itérations précédentes — l'exécution devient de plus en plus coûteuse,
d'où la recommandation d'automatiser tout ou partie (p. 70).

L'outil mis en avant est le *Framework for Integrated Test* de Ward Cunningham, FIT, où les tests
s'écrivent dans un tableur ou un format tabulaire familier. Bob et Micah Martin ont mené
**FitNesse**, extension de FIT qui facilite l'écriture ; les tests sont des tableaux dans des
pages web, ce qui réduit fortement l'effort côté client (p. 70-71).

**Table 6.1 (p. 71)** — validité de cartes, colonnes `CardType`, `Expiration`, `Number`,
`valid()`. Chaque ligne est un jeu de données ; la dernière colonne donne le résultat attendu :
Visa 05/05, numéro 4123456789011, valide ; Visa 05/23 au numéro trop long, invalide ; MasterCard
valide ; MasterCard expirée 12/98, invalide ; MasterCard au numéro manifestement trop court,
invalide ; American Express valide. Un programmeur écrit le code qui répond aux commandes FIT et
invoque le validateur applicatif ; le client n'a qu'à créer le tableau. À l'exécution, la colonne
de résultat passe au vert (succès) ou au rouge (échec) (p. 71).

### Types of Testing

Pour la plupart des systèmes, le test de story est largement du **test fonctionnel**. Mais client
et équipe doivent ensemble vérifier que les autres types nécessaires sont pratiqués (p. 72) :
**interface utilisateur** (les composants de l'IU se comportent comme attendu), **utilisabilité**
(l'application est facile à utiliser), **performance** (comportement sous différentes charges),
**stress** (valeurs extrêmes d'utilisateurs, de transactions, ou de tout ce qui met le système
sous tension).

**Encadré « Testing for Bugs, Not Coverage » (p. 72).** Sur un projet agile piloté par les
stories, le test n'est pas l'activité antagoniste qu'il devient ailleurs : pas de mentalité « I
gotcha » quand un bug est trouvé, pas de coupable désigné quand un bug atteint la production — la
mentalité « we're all in this together » l'empêche. On teste pour **trouver et éliminer des
bugs**, pas nécessairement pour 100 % de couverture ou toutes les conditions limites ; on s'appuie
sur l'intuition, la connaissance et l'expérience, et le test est fait par celui qui est le mieux
équipé. Le client spécifie les tests d'acceptation, avec l'aide des développeurs et des testeurs
dédiés. Retour à la Table 6.1 : la seule carte expirée testée est une MasterCard, alors qu'une
couverture complète exigerait les autres types ; mais en parlant aux développeurs, le client
apprend que toutes les cartes sont traitées identiquement et qu'une carte invalide d'un type
suffit. Avec le temps, la communication fréquente et l'observation des tests qui échouent
apprennent à l'équipe où concentrer l'effort (p. 72).

### Responsabilités et résumé du chapitre

Développeurs (p. 73) : automatiser l'exécution si l'équipe le choisit ; penser à des tests
supplémentaires au démarrage d'une story ; faire ses tests unitaires pour que les tests
d'acceptation n'aient pas à couvrir les menus détails. Client (p. 73) : écrire les tests
d'acceptation ; les exécuter.

Le résumé (p. 73) ajoute deux formulations utiles : les tests **documentent les hypothèses** du
client qui n'ont peut-être pas été discutées avec un développeur ; et ils sont écrits **par le
client, pas par un développeur**.

Les questions de fin de chapitre (p. 74) recoupent les deux axes : qui spécifie les tests, qui
aide ; et pourquoi spécifier les tests avant que les stories soient codées.

## Ce que le livre affirme sans le prouver

- **La supériorité du réel sur le proxy** est un principe (« a real user beats a proxy any time »,
  p. 63), illustré par des anecdotes, jamais par une comparaison mesurée : aucune donnée ne
  chiffre l'écart de qualité de stories ni le coût de retouche entre proxy et utilisateur réel. -
  **La typologie des proxies** repose sur l'expérience de consultant de Cohn et sur des cas
  racontés (centre d'appels, VP et ses cinq minutes, site santé de 1995, livres de règles
  médicales, CIO et XML) : illustrations, pas échantillon. - **L'efficacité de la user task
  force** est affirmée sur un cas de succès (« one project team I worked with », p. 62), sans
  condition d'échec ni coût de coordination chiffré. - **Le caractère non antagoniste du test
  agile** (« no 'I gotcha' mentality », p. 72) est posé comme propriété de la méthode ; Cohn ne
  discute pas les cas où la pression de livraison recrée la relation antagoniste. - **« Stop when
  tests stop adding value »** (p. 70) est juste mais circulaire : le client estime seul la valeur,
  sans signal observable du point de dépassement. - **FIT et FitNesse réduisent l'effort client**
  est affirmé sans mesure (p. 71) ; le coût se déplace vers les *fixtures* côté programmeur,
  mentionné mais non quantifié. - **La croissance du coût de ré-exécution** est identifiée (p.
  70), mais aucune règle n'arbitre entre automatiser, échantillonner ou abandonner des tests
  anciens. - **Le lien story-test** est traité comme évident : sans attente sur la carte avant le
  codage, « it is likely the programmers could have coded different behavior » (p. 69). Plausible,
  non démontré. - Le chapitre 5 annonce **quatre étapes** de constitution de l'équipe client et
  n'en développe que trois (p. 64) : défaut du texte, qui laisse ignorer si une étape a été omise
  à l'édition.

## Ce qu'un agent peut conclure, et ce qu'il ne peut pas

**Ce qu'un agent peut faire.**

1. **Choisir un proxy en connaissance du coût.** Chaque substitut a un biais nommable : le manager
   amplifie l'information par la hiérarchie (p. 56) ; le manager de développement a des objectifs
   divergents et pas d'usage réel (p. 57) ; le commercial raisonne en ventes perdues (p. 57) ;
   l'expert du domaine écrit pour des experts (p. 58-59) ; le marketing compte les fonctionnalités
   (p. 59) ; le formateur optimise la formation et le support la supportabilité (p. 61).
2. **Distinguer les questions qui exigent un utilisateur.** Modèle du domaine et règles métier :
   l'expert suffit. Workflow et usages réels : il faut un utilisateur (p. 58). Critère
   opérationnel pour router une question.
3. **Appliquer la séquence de secours** : utilisateurs réels → task force supervisée par le proxy →
   proxies de types différents → analyse concurrentielle → livraison précoce (p. 62-63). L'ordre
   est explicite et priorisé.
4. **Refuser de se substituer soi-même.** Les développeurs cumulent les défauts de tous les
   proxies sans leurs avantages (p. 63). Un agent qui « sait ce que veut l'utilisateur » sans
   source reproduit l'analyste qui intuitionne depuis son bureau (p. 61).
5. **Structurer le travail de test** : notes au verso des cartes puis tests complets ; tests avant
   le codage ; quatre questions de relance ; arrêt quand le test n'éclaire plus ; cas bas niveau
   renvoyés aux tests unitaires (p. 67-70).
6. **Attribuer les rôles** : le client spécifie et exécute ; le programmeur outille et complète ;
   le testeur apporte le doute ; le product manager les objectifs organisationnels (p. 69-73).

**Ce qu'un agent ne peut pas conclure.**

- Qu'un proxy est *équivalent* à un utilisateur, ni extrapoler un taux d'erreur : le livre ne
  fournit aucune base comparative.
- Que le succès d'une tâche avec un proxy garantit la satisfaction des utilisateurs réels — les
  encadrés du site santé (p. 58) et de l'« automated book » (p. 60) montrent l'inverse.
- Que « le client spécifie les tests » signifie « le client écrit du code de test » : le texte
  sépare spécification (client) et automatisation/*fixtures* (équipe).
- Que le nombre de tests est une métrique de qualité : Cohn refuse la couverture totale (p. 72) et
  fait dépendre l'arrêt d'un jugement de valeur.
- Que FIT ou FitNesse sont nécessaires : ce sont des exemples d'outils « excellent » et populaires
  (p. 70-71), pas une condition de la pratique.
- Reconstituer la quatrième étape de constitution de l'équipe client (p. 64).
- Généraliser les anecdotes à un contexte non décrit — notamment un utilisateur ou un client qui
  ne seraient pas humains : le livre suppose un client humain capable d'engager sa responsabilité.
