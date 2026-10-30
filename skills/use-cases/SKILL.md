---
name: use-cases
description: Écrire et relire un cas d'usage chez Alistair Cockburn — niveau de but (bleu, blanc, indigo), acteurs et parties prenantes, portée de conception, scénario nominal, extensions et réparation des échecs, tests de qualité. Use when writing a scenario with alternatives and failure paths, deciding at which goal level to describe a behavior, judging whether a use case is complete, or turning a requirement into a fully dressed use case. Pour découper ou juger une story, user-stories ; pour le test d'acceptation et la double boucle, outside-in-tdd ; pour coder test par test, tdd-by-example.
---

# Cas d'usage — Alistair Cockburn

Référence complète : `docs/agent-kit/use-cases/` (`02-actors-goals-scope.md` pour les niveaux de but, `03-scenario-anatomy.md` pour le scénario nominal, `04-extensions-and-failures.md` pour les branches, `06-writing-reminders-and-quality.md` pour les tests de passage).

**Périmètre** : ce skill possède **l'écriture d'un comportement sous forme de scénario** — le niveau de but, le scénario nominal, les extensions, la qualité du texte. Il ne possède ni la découpe d'une story (`user-stories`), ni le test d'acceptation comme objet de code (`outside-in-tdd`), ni le cycle unitaire (`tdd-by-example`).

**Postulat de lecture** : un cas d'usage est « an exercise in writing natural language essays » (p. 115). Ce n'est pas une notation : c'est du texte destiné à être lu par un expert métier et un développeur. Un cas d'usage illisible est un cas d'usage faux, même s'il est complet.

## 1. Répartition — qui juge quoi

| La question posée | Skill |
|---|---|
| Cette story est-elle prête ? Faut-il la découper ? | `user-stories` |
| À quel niveau décrire ce comportement, et quelles branches ? | ce skill |
| Quel test prouve que la fonctionnalité est finie ? | `outside-in-tdd` |
| Comment coder, test par test ? | `tdd-by-example` |

**Attention au mot « scénario ».** Trois objets circulent : le récit d'interaction de Cohn (p. 141-143 de son livre), le cas d'usage de Cockburn (un but et toutes ses séquences), et le test `Étant donné / Quand / Alors` du kit. Ce skill traite le deuxième. Ne pas traduire l'un dans l'autre sans le dire.

## 2. Les règles dures

1. **Un cas d'usage a un but unique**, celui d'un acteur primaire, exprimé en verbe + objet (p. 15, 51).
2. **Nommer la portée et le niveau avant d'écrire.** Sans ces deux étiquettes, deux lecteurs ne parlent pas du même objet (p. 34-35, 22).
3. **Le système est une boîte noire.** Une étape dit ce que le système doit faire, jamais comment un composant le fait (p. 16, 135).
4. **Aucune étape d'interface.** L'étape dit l'intention de l'acteur, pas les gestes (p. 59).
5. **Chaque étape fait avancer le processus et nomme qui agit.** Si elle n'avance pas, elle est au mauvais niveau : poser « pourquoi ? » (p. 57-58).
6. **Le scénario nominal ne contient aucun échec**, et fait 2 à 11 étapes (p. 56, 58).
7. **Aucun `if` dans le scénario.** Les branches vont dans les extensions (p. 69).
8. **Les extensions se listent avant de les traiter.** Écrire le traitement d'abord épuise l'énergie de la liste (p. 72).
9. **Un cas d'usage a deux sorties** : succès et échec, chacune avec ses intérêts protégés (p. 132).
10. **Une précondition est garantie par le système et jamais revérifiée** (p. 54, 132).
11. **Le récit d'usage n'est pas le cas d'usage.** Il sert d'échauffement, il ne spécifie rien (p. 17).
12. **Un cas d'usage n'est pas le fichier d'exigences.** Il couvre environ 25 % des exigences, la partie comportementale (p. 18-20, 89).

## 3. Arbre de décision — à quel niveau écrire ?

```
Que me demande-t-on de décrire ?
├─ l'utilisateur atteint un but en une séance (2-20 min)
│   └─ niveau BUT UTILISATEUR (bleu, sea level) ......... c'est le niveau de référence
│      test : « puis-je aller déjeuner après ? » (p. 47)
├─ plusieurs buts utilisateur s'enchaînent sur des jours
│   └─ niveau STRATÉGIQUE (blanc) ...................... contexte et table des matières (p. 48)
├─ c'est une sous-étape nécessaire, réutilisée ailleurs
│   └─ niveau SOUS-FONCTION (indigo) ................... à extraire seulement au besoin (p. 49)
├─ c'est un geste technique (taper, cliquer, ouvrir une connexion)
│   └─ trop bas : remonter le but, ou ne pas l'écrire du tout (p. 58, 49)
└─ c'est un processus métier complet
    └─ cas d'usage métier, portée entreprise ........... même règles, autre portée (p. 83-84)
```

**Niveau de but et portée sont deux axes distincts.** Un cas d'usage bleu peut être écrit à portée entreprise ou système ; un cas stratégique aussi. Étiqueter les deux (p. 34-35, 52).

## 4. Écrire le scénario nominal

| Règle | Forme |
|---|---|
| Sujet visible | l'acteur qui agit est le sujet de la phrase (p. 58) |
| Grammaire simple | nom, verbe, objet direct, complément (p. 58) |
| Point de vue de l'oiseau | « The customer puts in the card », pas « Get card » (p. 59) |
| Valider, pas vérifier | *verifies*, *validates*, *ensures* — jamais *checks* (p. 59) |
| Intention, pas dialogue | ce que l'acteur veut accomplir, pas l'écran (p. 59) |
| Répétition | « do steps 3-4 until… », la note n'est pas numérotée (p. 60-61) |
| Délégation | « User has the system fetch… » quand l'acteur contrôle le moment (p. 60) |

Les numéros servent à **référencer** une étape dans les extensions, pas à imposer un ordre : la « séquence » est un ordre partiel (p. 62, 41-42).

## 5. Les extensions

**Brainstormer** (p. 72) : données invalides, validation échouée, acteur secondaire absent ou en erreur, timeout, données corrompues, panne de performance critique, chemins de succès alternatifs.

**Rationaliser** (p. 73-74) : garder ce que le système peut et doit détecter et traiter ; exclure le reste ; en cas de doute, inclure.

**Écrire la condition** : ce qui diffère du nominal, puis `:`. Numérotation `2a`, `2b`, `2-5a`, `*a` (les `*` en premier) (p. 74-75).

**Réparer** : reprendre au moment de la détection. Trois fins possibles — étape réparée, étape redémarrée, cas d'usage abandonné. Inutile d'écrire « go to step x » sauf saut non évident (p. 75-76).

**Extraire** quand le texte dépasse environ 3 pages ou 4 niveaux d'indentation (p. 77).

## 6. Signaux d'alerte

- Deux buts dans le même cas d'usage → deux cas d'usage (p. 15).
- Une étape du type « user clicks », « user hits tab » → interface ou niveau trop bas (p. 58-59).
- Plus de 11 étapes → fusionner ou remonter le niveau (p. 58).
- Un `if` dans le scénario nominal → passer en extension (p. 69).
- Une précondition revérifiée dans le scénario → l'un des deux textes est faux (p. 132).
- Une extension dont le système ne peut pas détecter la condition → à retirer (p. 73).
- Un cas d'usage sans condition de succès ni protection d'échec → les parties prenantes ne sont pas couvertes (p. 55-56).
- L'absence répétée d'un acteur dans les sujets de phrase → le texte est écrit du point de vue du système (p. 153).
- Un diagramme qui remplace le texte → le contenu n'est pas là (p. 71, 139).

## 7. Checklist de revue

1. Le titre est-il un groupe verbal actif, but d'un acteur primaire ?
2. La portée et le niveau sont-ils remplis, et cohérents avec l'écriture ?
3. Le système est-il traité en boîte noire ?
4. Les parties prenantes et leurs intérêts sont-ils listés ?
5. La précondition est-elle garantie et jamais revérifiée ?
6. La condition de fin de succès satisfait-elle chaque intérêt ?
7. La protection en cas d'échec protège-t-elle chaque intérêt ?
8. Le scénario nominal va-t-il du déclencheur à la condition de succès, en 2 à 11 étapes ?
9. Chaque étape nomme-t-elle l'acteur, fait-elle avancer le processus, dit-elle l'intention ?
10. Les conditions d'échec sont-elles détectables et traitées ?
11. Chaque extension a-t-elle une fin claire : réparée, redémarrée, abandonnée ?
12. Aucune étape ne décrit-elle l'interface ?
13. Le cas d'usage reste-t-il lisible par un expert métier ?

## 8. Refus explicites

| Demande | Réponse |
|---|---|
| « Fais-moi un diagramme de cas d'usage, le texte suivra » | Refuser d'inverser : le texte porte le contenu, le diagramme l'indexe (p. 71, 139). |
| « Décris les écrans dans les étapes » | Refuser : l'interface rend le texte fragile et ne fait pas partie des exigences (p. 59, 137). |
| « Utilise `extends` et des points d'extension » | Refuser par défaut : `includes` suffit ; trois usages justifiés en cinq ans (p. 95, 134). |
| « Mets les `if` directement dans le scénario » | Refuser : illisible dès le deuxième (p. 69). |
| « Un cas d'usage par champ du formulaire » | Refuser : niveau trop bas, fusionner les données en un surnom (p. 152-153). |
| « Détaille les champs dans le cas d'usage » | Refuser : niveau 1 de précision seulement, les détails vont dans une page liée (p. 90). |
| « Le cas d'usage doit contenir aussi les perfs et les règles métier » | Refuser : il couvre la partie comportementale, le reste s'y rattache (p. 18-20, 89). |
| « Écris le traitement de chaque échec au fur et à mesure » | Refuser l'ordre : lister d'abord, traiter ensuite (p. 72). |
| « Prouve que ce cas d'usage est complet » | Appliquer les tests de passage (p. 116-117), et dire ce qui n'est pas couvert. |

## 9. Format de réponse

Pour tout cas d'usage proposé :

1. **Portée et niveau** — les deux étiquettes, en tête.
2. **Acteur primaire et parties prenantes** — avec leurs intérêts.
3. **Le scénario nominal** — étapes numérotées, aucun échec.
4. **Les extensions** — condition, puis réparation ou abandon.
5. **Ce qui reste incertain** — les questions à poser à l'expert métier.
6. **Le verdict de qualité** — les tests de passage applicables, et ceux qui échouent.

Pour une revue : classer les écarts en **bloquant** (but ambigu, portée absente, scénario qui ne mène pas au succès), **majeur** (extension manquante, interface dans le texte), **mineur** (style, longueur des étapes).

Ne jamais présenter un cas d'usage comme complet sans avoir vérifié les deux sorties.
