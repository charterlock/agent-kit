# Démarrer et tenir le cycle — chapitres 4-5

Ces deux chapitres répondent à la question que le reste du livre présuppose : **comment une fonctionnalité entre-t-elle dans le cycle TDD ?** Le chapitre 4 traite le tout premier pas d'un système ; le chapitre 5, le régime de croisière. C'est ici que se trouve la réponse à « US → scénarios → tests » : la réponse des auteurs n'est pas une méthode de rédaction d'US, c'est un **test d'acceptation par fonctionnalité**, écrit avant tout code et dans le vocabulaire du domaine.

## Ce que ces chapitres règlent

| Question | Réponse | Page |
|---|---|---|
| Par quoi commence un projet ? | Un WALKING SKELETON, pas une fonctionnalité | 32 |
| Comment une fonctionnalité entre-t-elle dans le cycle ? | Par un test d'acceptation rouge | 39 |
| Où commence-t-on à coder une fonctionnalité ? | Aux entrées du système, pas au modèle | 43 |
| Comment savoir si on avance ? | Les tests d'acceptation qui passent | 40 |
| Que faire quand un test est difficile à écrire ? | Corriger le design, pas le test | 44 |

## Chapitre 4 — Démarrer le cycle

### Le paradoxe de la première fonctionnalité

Le TDD décrit au chapitre 1 suppose une infrastructure de tests déjà en place : on insère les tests des nouvelles fonctionnalités dans un dispositif existant. La première n'a rien de tout cela. Comme test d'acceptation, elle doit tourner de bout en bout, ce qui exige d'avoir déjà réalisé « a whole automated build, deploy, and test cycle » — beaucoup de travail avant même de voir un premier rouge (p. 31).

Les auteurs assument l'ordre inverse de l'intuition : commencer par « build, deploy, and test » sur un système qui n'existe pas encore. La justification est un coût observé, pas un principe :

> « We have seen projects canceled after months of development because they could not reliably deploy their system. We have seen systems discarded because new features required months of manual regression testing and even then the error rates were too high. » (p. 31)

### Le WALKING SKELETON

> « A "walking skeleton" is an implementation of the thinnest possible slice of real functionality that we can automatically build, deploy, and test end-to-end. » (p. 32)

Trois propriétés :

1. **la plus fine tranche possible** de fonctionnalité réelle — pas une maquette, pas un squelette vide ;
2. **construite, déployée et testée automatiquement** ;
3. **de bout en bout**, et le « bout » désigne le *processus* autant que le système.

Ce dernier point est celui qu'on rate le plus souvent : le test doit partir de zéro, construire un système déployable, le déployer dans un environnement de production, **puis** exécuter les tests à travers le système déployé. Deux raisons (p. 32) :

- l'automatisation d'une activité error-prone : « nothing forces us to understand a process better than trying to automate it » ;
- le contact avec le reste de l'organisation : si monter une base prend six semaines et quatre signatures, autant le découvrir maintenant.

L'exemple du livre est explicitement imparfait : les tests de `Auction Sniper` tournent contre un serveur factice, pas le vrai site. Les auteurs le signalent comme une dette : « this is a stop-gap […] unknown risks remain until our tests really run end-to-end » (p. 32-33).

Pendant la construction du squelette, **on ne soigne pas l'expression du test**. On se concentre sur la structure. Le soin viendra avec le test de la première vraie fonctionnalité : « then we need to "write the test you want to read" » (p. 33).

### Le coût de l'intégration tardive

Le contre-exemple est instructif. Un projet de deux ans n'avait jamais testé de bout en bout ; les pannes de production étaient fréquentes. Ses composants utilisaient des minuteurs internes planifiant des activités « days or weeks into the future » : impossible de tester en temps réel, impossible d'influencer la planification depuis l'extérieur. Il a fallu **redessiner le système** pour que les activités périodiques soient déclenchées par un planificateur distant remplaçable — et le faire sans couverture de bout en bout (p. 33).

C'est l'argument le plus concret du livre contre « on verra les tests d'intégration plus tard » : certaines décisions de structure ne sont réversibles qu'à un coût qu'on ne peut plus payer.

### La forme du squelette

Dessiner la structure du squelette est le premier moment où l'on tranche l'architecture de haut niveau. La règle des auteurs :

> « Our rule of thumb is that we should be able to draw the design for the "walking skeleton" in a few minutes on a whiteboard. » (p. 33)

Il faut une compréhension du but du système, fonctionnelle et non fonctionnelle ; le travail de cadrage du projet (« chartering ») est explicitement hors du périmètre du livre (p. 34). La carte publique du système sur le mur de l'équipe — la « Mappa Mundi » — sert à garder l'orientation (p. 34).

Ce n'est pas du BDUF, et les auteurs prennent la peine de le dire :

> « We're making the smallest number of decisions we can to kick-start the TDD cycle, to allow us to start learning and improving from real feedback. » (p. 35)

La distinction est utile : BDUF cherche à tout détailler avant de coder ; le squelette cherche le **minimum de décisions qui rend possible le premier retour d'expérience**.

### Construire les sources de feedback

Le squelette n'est pas une fin : c'est l'outillage qui rend l'apprentissage possible. L'idéal est une livraison régulière en production réelle, qui donne aux parties prenantes le retour sur la compréhension du domaine, et à l'équipe celui sur la qualité de l'implémentation (p. 35-36). L'automatisation de la construction et du déploiement mesure des qualités du système : facilité à couper une version, solidité du design, qualité du code (p. 36).

### Exposer l'incertitude tôt

Le squelette prend « fréquemment » plus de temps que prévu, parce qu'il établit de l'infrastructure et force à poser des questions inconfortables (p. 36). L'observation de Fred Tingey citée par les auteurs : le développement incrémental **front-loads the stress**. Un projet à intégration tardive démarre calmement et finit mal ; un projet incrémental démarre agité et se stabilise (p. 36). D'où la figure 4.4 : l'incertitude visible d'un côté, cachée puis explosive de l'autre.

Bornage : « we limit ourselves to whiteboard-level decisions and reserve the right to change our mind when we have to » (p. 36).

### Le code existant

Sur un système existant, pas de squelette possible : on automatise la construction et le déploiement, on ajoute des tests de bout en bout **sur les zones à modifier**, puis on refactore et on introduit des tests unitaires au fil des fonctionnalités ajoutées (p. 37). Le livre renvoie à Feathers pour le travail legacy, et le dit sans détour : commencer à remanier un système sans tests de régression est risqué.

## Chapitre 5 — Tenir le cycle

### Chaque fonctionnalité commence par un test d'acceptation

> « We start work on a new feature by writing failing acceptance tests that demonstrate that the system does not yet have the feature we're about to write and track our progress towards completion of the feature. » (p. 39)

La règle de rédaction est celle qui manque à la plupart des équipes :

> « We write the acceptance test using only terminology from the application's domain, not from the underlying technologies (such as databases or web servers). » (p. 39)

Deux bénéfices, tous deux architecturaux : le test clarifie ce que le système doit faire **sans lier l'équipe à ses hypothèses d'implémentation**, et il protège la suite des changements d'infrastructure. L'exemple donné : si un partenaire passe de FTP et fichiers binaires à des services web XML, les tests de la logique applicative ne doivent pas bouger (p. 39).

Les auteurs ajoutent un effet qu'on sous-estime : écrire le test avant de coder force à clarifier l'objectif et **révèle les hypothèses implicites** ; il fait regarder le système du point de vue de l'utilisateur plutôt que de l'implémenteur (p. 39-40).

### Tests d'acceptation et tests unitaires ne jouent pas le même rôle

> « Unit tests […] exercise objects, or small clusters of objects, in isolation. They're important to help us design classes and give us confidence that they work, but they don't say anything about whether they work together with the rest of the system. Acceptance tests both test the integration of unit-tested objects and push the project forwards. » (p. 40)

C'est la formulation la plus nette de la double boucle dans le livre : **le test d'acceptation pousse le projet, le test unitaire fait le design**. Aucun des deux ne remplace l'autre.

### Séparer la mesure du progrès de la détection de régression

Trois suites, trois rôles (p. 40) :

| Suite | Rôle | Attendu |
|---|---|---|
| Tests unitaires et d'intégration | soutenir l'équipe | rapides, toujours verts |
| Tests d'acceptation des fonctionnalités terminées | attraper les régressions | toujours verts, plus lents |
| Nouveaux tests d'acceptation | mesurer l'avancement | rouges jusqu'à la fin de la fonctionnalité |

Le corollaire est une règle de maintenance : si une exigence change, il faut **sortir** le test d'acceptation concerné de la suite de régression, le remettre dans la suite « en cours », le réécrire, puis refaire passer le système (p. 40). Un test d'acceptation qu'on laisse rouge « en attendant » détruit la valeur du signal.

### Commencer par le cas de succès le plus simple

Contre une lecture littérale de « do the simplest thing that could possibly work » : les cas dégénérés et d'échec sont souvent plus faciles à écrire, mais n'apportent pas assez de retour sur la validité des idées, et travailler d'abord sur la gestion d'erreur est démoralisant (p. 41). Une fois le succès simple obtenu, on connaît mieux la structure réelle et on peut arbitrer entre les échecs repérés et les succès suivants.

Le geste de mémoire est le même que la Test List de Beck :

> « We find it useful to keep a notepad or index cards by the keyboard to jot down failure cases, refactorings, and other technical tasks that need to be addressed. […] The feature is finished only when we've crossed off everything on the list. » (p. 41)

### Écrire le test qu'on aimerait lire

> « We want each test to be as clear as possible an expression of the behavior to be performed by the system or object. » (p. 42)

La méthode : écrire le test en ignorant qu'il ne compile pas, « act as if the supporting code to let us run the test already exists » (p. 42). Puis construire l'infrastructure jusqu'à ce que le test échoue **de la façon attendue**, avec un message clair. Alors seulement, écrire le code de production.

### Regarder le test échouer

> « We always watch the test fail before writing the code to make it pass, and check the diagnostic message. » (p. 42)

Deux raisons : vérifier les hypothèses sur le code, et traiter le message d'échec comme une partie du design. Un test qui échoue pour une mauvaise raison est un test qui n'apprend rien. Le livre fait de l'amélioration des diagnostics une activité *dans* le cycle, pas après (p. 42-43).

### Développer des entrées vers les sorties

C'est la règle de parcours qui distingue GOOS d'un TDD par le modèle :

> « We start developing a feature by considering the events coming into the system that will trigger the new behavior. » (p. 43)

On part des objets qui reçoivent les événements externes, on traverse les couches intermédiaires, on atteint le modèle de domaine, puis on ressort par les objets qui produisent une réponse visible. L'avertissement vise explicitement l'approche inverse :

> « It's tempting to start by unit-testing new domain model objects and then trying to hook them into the rest of the application. […] we're more likely to get bitten by integration problems later. » (p. 43)

L'argument est un argument de feedback : en commençant par le domaine, on construit des fonctionnalités inutiles ou fausses parce qu'on ne reçoit pas le bon retour au bon moment.

### Tester le comportement, pas les méthodes

> « A test called testBidAccepted() tells us what it does, but not what it's for. » (p. 43)

Le livre raconte l'anecdote d'un jeu de stratégie de Formule 1 écrit test-first, devenu le contenu le plus populaire d'un site, puis impossible à faire évoluer : les tests couvraient chaque méthode de chaque objet, mais aucun ne disait ce que l'objet **était censé faire** (p. 44). La couverture élevée n'est pas un critère de maintenabilité.

### Écouter les tests

> « When we find a feature that's difficult to test, we don't just ask ourselves how to test it, but also why is it difficult to test. » (p. 44)

Réponse des auteurs : dans la majorité des cas, le design doit être amélioré. La structure qui rend le test difficile rendra le changement difficile plus tard. Le geste prescrit est de refactorer **avant** de continuer, pendant que le problème est frais (p. 44-45). C'est la version GOOS de la règle « le test révèle la frontière » : ici, c'est le test qui révèle le design, et le refactor fait partie du cycle, pas d'une phase ultérieure.

### Régler le cycle

Pas de réponse unique à la question « combien de tests unitaires, combien d'intégration » : cela dépend du contexte de l'équipe et de l'environnement (p. 45). Deux erreurs symétriques : trop gros grain, l'explosion combinatoire des chemins bloque le développement ; trop fin grain, on rate les problèmes d'objets qui ne travaillent pas ensemble. Le critère de réussite n'est pas la couverture :

> « The best we can get from the testing part of TDD (which is a lot) is the confidence that we can change the code without breaking it: Fear kills progress. » (p. 45)

## Articulation avec le kit

- Ces chapitres sont la réponse à « d'où viennent les scénarios » : ils ne viennent pas d'une US mieux écrite, ils viennent d'un **test d'acceptation en vocabulaire de domaine**, un par fonctionnalité, écrit avant le code (p. 39).
- La règle « un test d'acceptation par fonctionnalité » ne dit pas comment découper une US trop grosse. GOOS présuppose la fonctionnalité déjà bornée ; le découpage reste hors de son périmètre, comme le cadrage (p. 34).
- L'ordre « entrées → sorties » (p. 43) contredit l'usage courant de commencer par le modèle. Pour un agent, c'est une règle de parcours : le premier test est un test de bout en bout, le premier objet est à la frontière.
- Le WALKING SKELETON (p. 32) est un critère de fin pour un incrément d'infrastructure : il n'est terminé que lorsqu'il est construit, déployé et testé automatiquement.

## Ce que le livre affirme sans le prouver

- Que le squelette « paie » toujours : l'argument est une collection d'anecdotes (projets annulés, systèmes jetés) et une règle empirique de tableau blanc, sans mesure ni contre-exemple documenté.
- Que l'incertitude est toujours *front-loadée* : l'observation de Tingey est présentée comme une règle générale, sans données sur les projets où ce n'est pas vrai.
- Que les tests d'acceptation en vocabulaire de domaine restent stables quand l'infrastructure change : c'est un principe d'architecture, pas un résultat mesuré.
- Que commencer par les entrées évite les problèmes d'intégration : l'affirmation est catégorique (« more likely to get bitten »), mais aucun cas où l'ordre inverse aurait mieux valu n'est examiné.

## Ce qu'un agent peut conclure, et ce qu'il ne peut pas

Il peut conclure : qu'un incrément doit commencer par un test d'acceptation rouge en vocabulaire métier ; qu'un squelette est terminé quand il est construit, déployé et testé automatiquement ; qu'un test unitaire ne remplace jamais un test d'acceptation, et réciproquement ; qu'un test difficile à écrire est un signal de design.

Il ne peut pas conclure : qu'un découpage d'US est correct (le livre ne traite pas la découpe) ; qu'un test d'acceptation couvre réellement le besoin (il couvre ce qui y est écrit) ; qu'une architecture est bonne parce que les tests passent ; ni qu'il faut construire un squelette sur un projet legacy (le livre décrit un autre chemin, sans garantie de coût).
