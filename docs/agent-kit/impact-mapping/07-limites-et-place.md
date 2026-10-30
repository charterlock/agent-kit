# Limites, collisions et place dans le kit

Ce fichier ferme le dossier : ce que le livre laisse dehors, comment il se situe face aux skills voisins, et ce que la pagination de cette édition permet de citer.

## 1. Où le livre s'arrête (p. 124-126)

Les trois dernières pages de contenu sont des renvois : `impactmapping.org/engage`, une affiche (`/poster`), le site `impactmapping.org` et `gojko.net/impact` pour être prévenu des suites (p. 125-126). Adzic annonce dans l'introduction qu'il souhaite que la méthode évolue avec la communauté et qu'un guide d'implémentation avec des études de cas pourra suivre (p. 11-12). Ce livre-ci est donc un **manifeste opérationnel**, pas un manuel de référence.

La bibliographie (p. 127-130) est utile comme carte des dettes intellectuelles. Six sources reviennent dans le texte :

| Référence | Ce qu'elle apporte | Page citée |
|---|---|---|
| Balic & Ottersten, *Effect Managing IT* | la méthode InUse dont la carte est une variante | 8, 127 |
| Brinkerhoff, *The Learning Alliance* | les cartes d'impact pour la formation, les jalons raffinés itérativement | 8-9, 127 |
| Gilb, *Competitive Engineering* | la mesurabilité, les cinq points de mesure, les itérations à 2 % | 8, 84, 106, 127 |
| Matts & Adzic, *Feature Injection* | la descente jusqu'à l'argent | 8, 81, 127 |
| Ries, *Lean Startup* | le cycle build-measure-learn, les métriques actionnables, les pivots | 53, 57, 106, 129 |
| Scott, *Seeing Like a State* | les deux niveaux de métriques et les angles morts d'un plan focalisé | 53-55, 105, 130 |

Le livre dit lui-même que « toutes les bonnes idées clés sont les leurs » et qu'il n'a fait que les relier et les mettre dans la perspective de la livraison logicielle moderne (p. 8).

## 2. Ce que le livre ne donne pas

| Manque | Conséquence pratique | Où le kit le comble |
|---|---|---|
| **Aucune estimation** (coût, durée, vélocité) | impossible de répondre « combien » avec la carte ; le livre propose de déplacer la question vers la valeur | nulle part : c'est un choix assumé (p. 74-76) |
| **Aucun format de story** | la carte dit qu'une story doit tenir sur la carte, pas comment l'écrire | `user-stories` (Cohn) |
| **Aucune technique de découpe développée** | le niveau 3 est une option de haut niveau ; le passage aux tranches est renvoyé à Patton et à la « hamburger method » (p. 98) | `story-slicing` (Patton) |
| **Aucune méthode de test** | le rôle des tests est défini (p. 39), pas leur écriture | `outside-in-tdd`, `tdd-by-example` |
| **Aucun seuil statistique** | les contraintes et cibles sont négociées, pas calculées (p. 84) | `testing-assumptions` pour les seuils en personnes |
| **Aucune formule de priorisation** | Kano et *purpose alignment* sont seulement cités (p. 96) | `prioritizing-opportunities` pour le choix de branche |
| **Rien sur la maintenance** | la méthode est explicitement inapplicable aux projets en mode maintenance (p. 38) | aucun skill : le cas est hors périmètre |
| **Aucun modèle de changement organisationnel** | les erreurs d'organisation sont décrites, pas traitées (p. 109-112) | `scrum` pour les redevabilités, sinon hors kit |
| **Aucune résolution de conflit entre décideurs** | le livre déplace le conflit en séparant les objectifs en jalons (p. 86) | `scrum` pour la redevabilité, pas pour l'arbitrage |
| **Aucune mise à l'échelle au-delà de deux niveaux de cartes** | une organisation plus large n'a que la carte de vision + cartes de jalon (p. 107-108) | hors kit |

## 3. Collisions avec les skills voisins

### 3.1 `framing-outcomes` — objectif contre outcome

Deux vocabulaires se superposent :

| Adzic | Torres |
|---|---|
| **goal** : objectif business du jalon, mesurable, lié à l'argent (p. 18-20) | **business outcome** : résultat business mesurable |
| **impact** : changement de comportement d'un acteur (p. 24-26) | **product outcome** : changement de comportement humain |

Arbitrage : `framing-outcomes` possède le **choix** du résultat à poursuivre et la négociation avec le leadership (leading/lagging, health metrics) ; `impact-mapping` possède la **chaîne** objectif → acteurs → impacts → livrables et la séance qui la produit. Un goal Adzic n'est pas un outcome Torres : le premier est un résultat business de jalon, le second un changement de comportement. Ne pas traduire l'un par l'autre dans une réponse.

### 3.2 `testing-assumptions` — carte d'impact contre carte d'hypothèses

Les deux parlent d'hypothèses, pas des mêmes :

- la carte d'impact **est** une chaîne d'hypothèses causales (livrable → impact → objectif, p. 40) ;
- la carte d'hypothèses de Torres **priorise** les hypothèses par risque (désirabilité, viabilité, faisabilité, utilisabilité, éthique) et choisit le plus petit test.

Arbitrage : `impact-mapping` nomme les hypothèses et fixe le **budget d'apprentissage** (p. 97) ; `testing-assumptions` conçoit le test, fixe le seuil en personnes et interprète le résultat. Une carte d'impact sans test n'apprend rien ; un test sans carte ne dit pas quel objectif il sert.

### 3.3 `user-stories` et `story-slicing` — le livrable n'est pas la story

Adzic utilise les user stories comme niveau 4 et suivants (p. 28), et ne fournit ni format ni geste de découpe. Sa seule règle est un **test d'appartenance** : une story qui ne trouve pas sa place sur la carte n'appartient probablement pas au cycle courant (p. 66).

Arbitrage : `user-stories` juge la **readiness** (INVEST, smells de Cohn) ; `story-slicing` produit la **tranche** ; `impact-mapping` possède la chaîne qui justifie l'existence du livrable. Une story peut être prête, bien découpée et ne servir aucun impact : c'est un cas que seul le test de la carte attrape.

### 3.4 `defining-core-functional-jobs` et `mapping-jobs` — travail contre acteur

Adzic cite Ulwick au niveau « How? » : comprendre le travail que le client veut accomplir plutôt que ses idées de produit (p. 24). Mais sa carte ne décrit pas ce travail : elle décrit le **changement de comportement d'un acteur nommé** vers un objectif de jalon.

Arbitrage : `defining-core-functional-jobs` et `mapping-jobs` possèdent le job statement, le job map et les outcomes mesurables, indépendants d'un acteur particulier ; `impact-mapping` possède le lien acteur → impact → objectif pour un jalon. Un job n'est pas un acteur, et un outcome de job n'est pas un impact de carte.

### 3.5 `prioritizing-opportunities` et `mapping-opportunities`

Adzic priorise des **impacts** au niveau 2, ou choisit un acteur à satisfaire d'abord (p. 95-96). Torres priorise des **branches d'opportunités** dans un arbre de besoins. Les objets diffèrent : une opportunité est un besoin non résolu, un impact est un comportement à changer.

Arbitrage : `mapping-opportunities` structure l'espace des besoins ; `prioritizing-opportunities` choisit la branche ; `impact-mapping` reçoit un objectif de jalon et décide quels impacts soutenir d'abord.

### 3.6 `scrum` — qui décide

Adzic exige des décideurs dans la salle (p. 110) et un objectif par jalon (p. 86). Le Guide Scrum définit qui est redevable du Product Goal, du backlog et de l'ordre. Arbitrage : `scrum` possède les redevabilités et les artefacts ; `impact-mapping` possède la chaîne objectif → impacts → livrables. Une carte n'est ni un Product Goal ni un backlog : elle peut alimenter les deux, elle ne les remplace pas.

### 3.7 `use-cases` et `outside-in-tdd`

Adzic mentionne les cas d'usage de base et d'extension comme niveaux 4 et suivants (p. 28), et définit le rôle des tests (p. 39) sans décrire ni scénario ni test. Arbitrage : `use-cases` possède le scénario et ses extensions ; `outside-in-tdd` possède le test d'acceptation. La carte dit **pourquoi** un livrable existe ; elle ne dit ni **comment** il se comporte dans ses branches, ni **comment** on prouve qu'il les respecte.

## 4. Ce que ce dossier ne prétend pas être

- **Un digest des figures.** Les cartes d'impact du livre sont des images ; l'extraction ne restitue que le texte. Les exemples de `01-la-carte-et-ses-quatre-questions.md` listent les nœuds décrits par le texte, pas la disposition graphique.
- **Un digest de la bibliographie.** Les sources citées sont signalées, pas résumées. Aucun des livres de la bibliographie n'est dans le périmètre du kit ; seul Cohn, *User Stories Applied*, y est présent par ailleurs. Les références de Patton dans la bibliographie sont des articles de 2008, pas son livre de 2014.
- **Un guide d'animation.** Le livre donne des principes de facilitation et des erreurs à éviter (p. 109-117), pas un déroulé horaire ni des scripts d'animation.

## 5. Pagination et provenance

Le fichier local est la version Leanpub du **4 décembre 2014**, 140 pages PDF. La page imprimée 1 est la page PDF 8 : **page imprimée = page PDF − 7**. Le livre imprimé est paru le 1<sup>er</sup> octobre 2012 (mention p. 132, ISBN 978-0-9556836-4-0) ; cette version électronique peut différer de l'édition papier de quelques pages.

Deux réserves :

1. **Les figures manquent.** Les pages 34 et 91 ne portent pas de texte courant ; les cartes des exemples (p. 30-33) ne sont connues que par leur description.
2. **Une autre édition ne donnera pas la même pagination.** Citer sans vérifier le fichier produirait une référence fausse : le contrôle `scripts/verify-kit.py` vérifie seulement que la page citée existe dans les 140 pages déclarées, pas qu'elle dit bien ce qu'on lui fait dire.

Le PDF est un livre commercial sans licence de redistribution : il reste hors du dépôt, comme les autres sources du kit. Seules des citations courtes, attribuées et paginées figurent dans ce dossier.
