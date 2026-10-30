# User Story Mapping — Jeff Patton

**Source** : Jeff Patton (avec Peter Economy), *User Story Mapping: Discover the Whole Story, Build the Right Product*, O'Reilly, 2014, ISBN 978-1-491-90490-9. PDF de **324 pages**, texte extractible.

**Pagination** : la page imprimée 1 est la page PDF 47. La correspondance est **page imprimée = page PDF − 46**. Les liminaires sont en chiffres romains : **page romaine = page PDF − 2** (`xi` = PDF 13, `xxix` = PDF 31). Toutes les références (`p. 137`) renvoient à la **page imprimée**, jamais à la page PDF.

**Nature du fichier** : PDF de l'édition anglaise, avec une couche texte réelle — donc citable à la page, contrairement au scan chinois qui occupait l'étagère. Son `startxref` est corrompu : `pypdf` le répare seul, mais `qpdf --check` doit être passé avant d'automatiser une extraction.

## Périmètre : une tranche, pas le livre entier

Ce dossier couvre les chapitres qui traitent **la découpe du travail** — la seule question que le kit n'avait pas de propriétaire pour trancher. Le reste du livre est nommé, pas digéré.

| Fichier | Chapitres | Pages | Contenu |
|---|---|---|---|
| [01-construire-moins.md](01-construire-moins.md) | 2-3 | 21-50 | « il y a toujours trop à faire », résultat contre fonctionnalité, les trois définitions du MVP, construire moins que le minimum |
| [02-decouper-par-la-valeur.md](02-decouper-par-la-valeur.md) | 10-12 | 131-166 | gâteau et cupcakes, les trois tailles d'une story, cailloux, epics et thèmes, opportunity → discovery → delivery, ateliers, évaluation |
| [03-petits-pas-et-juste-a-temps.md](03-petits-pas-et-juste-a-temps.md) | 4, 16-17 | 51-66, 217-246 | walking skeleton, budget de livraison, da Vinci, atelier de story, *split and thin*, Good-Better-Best, astéroïdes |
| [04-limites-et-collisions.md](04-limites-et-collisions.md) | — | — | ce que le livre ne donne pas, collisions avec Cohn et Torres, dessein du skill |

**Chapitres écartés et pourquoi** : 1 et 5-9 (récit, *backbone*, cartes et conversations) décrivent la fabrication d'une carte, pas la découpe ; ils sont cités ponctuellement quand ils éclairent une règle. 13-15 (opportunités, discovery, apprentissage validé) recouvrent `mapping-opportunities`, `generating-solutions` et `conducting-weekly-customer-interviews` : les digérer ici créerait un second propriétaire. 18 (apprentissage en production) appartient à la mesure, hors kit.

## Ce que le livre ne donne pas

- **Aucun catalogue nommé de patterns de découpe.** Patton donne des *gestes* (couper par résultat, par étape de workflow, par règle métier, par acceptance criteria, par Good-Better-Best), pas une liste numérotée. Un skill qui prétendrait citer « le pattern 7 » inventerait.
- **Pas de définition du MVP qui tranche.** Trois définitions coexistent (p. 33-35) et l'auteur assume l'ambiguïté du mot ; il préfère *minimum viable solution*.
- **Pas de méthode de mesure.** Le livre dit « utilisez des métriques » (p. 153-154) sans dire lesquelles : c'est `framing-outcomes`, ou rien.
- **Pas de règle de priorisation.** Il refuse la priorisation par fonctionnalités (p. 29) et renvoie au résultat ; le choix entre deux résultats reste hors livre.

## Défauts d'extraction à déclarer

- **`Y ou` pour `You`** : 182 occurrences, artefact de crénage sur le Y majuscule en début de mot. Toute citation doit recomposer le mot, et le signaler si la lettre compte.
- **16 pages sans texte exploitable** (figures, planches, pages blanches) : les cartes, les schémas et les photos ne sont pas extractibles. Les digests ne décrivent que ce que la prose en dit ; aucune figure n'est reconstituée.
- Les tableaux sont parfois aplatis (colonnes perdues) ; chaque cas rencontré est signalé dans le fichier concerné.

## Place dans le kit

Le livre ne possède qu'un skill : `story-slicing`. Il ne prend pas la place de `user-stories` (readiness, INVEST, smells de Cohn) ni de `mapping-opportunities` (structure de l'espace des problèmes). Il répond à une seule question : **ce travail est trop gros — où et comment le couper ?**
