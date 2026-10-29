# Processus et standards de projet

## Travailler en binôme

Trois façons d'écrire : seul, en binôme, ou en grand groupe avec un facilitateur (p. 185).

Le livre recommande cette séquence (p. 185) :

1. **commencer en groupe** : brainstormer acteurs et buts, relire la liste acteur-but, écrire ensemble un récit d'usage ;
2. **passer en binômes** : deux personnes rédigent, vérifient le scénario nominal, brainstorment les échecs, traquent l'interface et les mauvais niveaux de but ;
3. **faire circuler** : sur papier, les commentaires arrivent en une fois et l'on fait une seule passe d'édition, au lieu de réviser en boucle pour satisfaire chacun ;
4. **relire avec un concepteur et un expert métier** : le premier vérifie qu'il y a assez de détail pour implémenter (hors données et interface), le second que les exigences sont réelles ;
5. **revue de groupe** : concepteurs, experts métier, experts usage et concepteurs d'interface ;
6. **mettre à jour** : le cas d'usage atteint sa ligne de base, la conception peut commencer.

Le binôme a une raison précise : les deux personnes se posent mutuellement les questions de règle métier et distinguent l'exigence réelle de l'habitude héritée de l'ancien système (p. 185).

## Retour d'expérience : recueillir des cas d'usage

Le livre reproduit un article d'Andy Kraus (Object Magazine, mai 1996) sur des sessions de 15 à 20 participants (p. 185-189). Les leçons opérationnelles :

| Leçon | Détail |
|---|---|
| valider les exigences du RFP | deux ans s'étaient écoulés depuis leur rédaction (p. 186) |
| séparer le « quoi » du « comment » | les sessions ne parlent pas de maquettes, ce qui évite les débats triviaux (p. 186) |
| ne pas lésiner sur la salle | on y vit des semaines, il faut la garder (p. 186) |
| les bonnes personnes, pas les bonnes fonctions | analystes, officiers, enquêteurs, opérateurs de saisie (p. 186) |
| les grands groupes sont plus durs à animer | de 8 à 25 personnes (p. 187) |
| ne pas dépasser une demi-journée en session | le traitement du matériau prend autant de temps que le recueil (p. 187) |
| impliquer le management | administrateur et chef de projet présents (p. 187) |
| l'architecte présent | il forme aussi à l'écriture (p. 187) |
| un scribe dédié | rapide, silencieux, sans éditorial (p. 187) |
| afficher la production cumulée | les murs couverts de cas d'usage accélèrent la suite (p. 187-188) |
| au-delà de 50 cas d'usage, outiller | le traitement de texte ne suffit plus (p. 188) |
| le titre de poste n'est pas un acteur | les casquettes de baseball ont débloqué la notion de rôle (p. 188) |
| on oublie des acteurs secondaires | ici, aucun superviseur n'avait été identifié (p. 188) |
| les cas d'usage quotidiens débloquent | écrire la journée de travail fait émerger les usages réels (p. 188) |
| ne pas attendre une production régulière | le recueil a des hauts et des bas (p. 188) |
| c'est une activité sociale | les tensions font partie du travail (p. 189) |

Le gabarit minimal retenu par cette équipe tenait en onze champs : numéro, nom, acteurs, but, entrées, sorties, scénario de succès, scénarios alternatifs, responsabilités du système, déclencheur, traçabilité vers le RFP (p. 189).

## Cinq standards de projet

Le livre propose cinq dosages selon l'intention du moment (p. 190-196). Tous gardent la même structure ; seule la quantité de champs et de détails change.

### 1. Projet de modélisation de processus métier

Portée entreprise ou département, souvent boîte blanche. Le cas d'usage décrit la réponse de l'organisation à un événement externe, sans technologie (p. 191-192).

### 2. Esquisse et dimensionnement des exigences système

But : estimer la taille et la forme du système, garder des rappels. Forme **casual**, paragraphes, champs réduits (p. 193).

```
Use Case: Accomplish whatever
Scope: <...>   Level: <...>
Context: <préconditions ou conditions d'usage normal>
Primary actor: <...>
<un paragraphe décrivant le succès>
<un paragraphe mentionnant les alternatives>
Frequency of occurrence:
Open Issues: ...
```

### 3. Exigences fonctionnelles d'un projet court et sous pression

Même forme *casual*, mais avec les champs complets : parties prenantes et intérêts, condition de succès, protection en cas d'échec, préconditions, déclencheurs (p. 194). Le but est d'éviter la surcharge de la numérotation, pas d'omettre les engagements (p. 194).

### 4. Tâche de recueil des exigences

But : découvrir, pas livrer un document. On garde les parties prenantes et intérêts, on allège le reste, car la sortie sera peut-être reformatée (p. 195).

### 5. Exigences fonctionnelles détaillées, projet long, début d'incrément

Forme **fully dressed** complète, étapes numérotées, extensions numérotées (p. 196). C'est le gabarit de référence du livre.

## Ce que ces standards enseignent

1. **Le gabarit est un curseur, pas un dogme.** Le même contenu se sert à cinq dosages (p. 190-196).
2. **Ce qui ne disparaît jamais** : le but, l'acteur primaire, le scénario nominal, la condition de succès. Ce sont eux qui portent l'engagement entre parties prenantes.
3. **Ce qui disparaît en premier** : la numérotation et les détails de données (p. 193).
4. **Ce qui reste même en recueil** : les parties prenantes et leurs intérêts, parce qu'ils révèlent les exigences cachées (p. 195).
