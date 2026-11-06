I checked before acting: there's no sprint artifact in this repo to add it to (no `docs/us/`, no sprint file), and there's no tracker tool connected. But that's not the real blocker — the story isn't ready, and I shouldn't start it.

## Verdict : `PAS PRÊTE` — 0/6

| # | Critère | |
|---|---|---|
| 1 | Rôle, capacité, but en une phrase | ❌ "un utilisateur" n'est pas un rôle ; "mieux" n'est pas une capacité ; "voir des choses" n'est pas un but |
| 2 | Testable — quelle observation prouve que c'est fini ? | ❌ aucune. "Mieux" se compare à quoi ? |
| 3 | Fermée — un but atteint, pas une activité | ❌ "un meilleur tableau de bord" n'a pas de fin |
| 4 | Petite — traversable en quelques jours | ❌ très probablement un epic ; inestimable en l'état |
| 5 | Négociable et précieuse — valeur identifiable | ❌ "voir des choses" ne dit pas qui gagne quoi |
| 6 | Cas d'erreur et hors-périmètre écrits | ❌ absents |

**Smells** : story ouverte / activité continue (Cohn p. 76-77) ; rôle dilué — « As a user » au lieu d'un acteur unique (p. 80-81) ; but oublié — fonctionnalité sans bénéfice (p. 82). Un "meilleur X" est aussi le symptôme classique d'un compound story à découper (p. 24-25).

**Ce que « le PO dit que c'est prêt » ne change pas** : la readiness est une propriété de la story (carte + conversation + tests), pas une déclaration. En Scrum, le PO ordonne le Product Backlog ; c'est l'équipe qui sélectionne pour le Sprint — elle a le droit (et le devoir) de renvoyer un item non testable. Et « il y a de la capacité » n'est pas un motif : de la capacité gaspillée sur un item qu'on ne peut pas démontrer fini, c'est de la capacité perdue deux fois.

**Ce qu'il faut obtenir du PO avant d'entrer en sprint** — et ce sont des hypothèses tant qu'il ne les a pas confirmées :
1. Quel rôle exactement (admin ? opérateur ? client ?)
2. Quel problème il voit aujourd'hui — quelles "choses" il n'arrive pas à voir
3. La première tranche utile parmi elles
4. L'observation qui prouve « c'est fini »

Ensuite : `/refine-us` ou `/backlog` pour écrire `docs/us/NN-*.md` avec son bloc Readiness, validation PO, puis le test d'acceptation rouge part à `outside-in-tdd`.
Non-interactive run — no answer possible. I'll state my assumption and proceed with the safest useful action: **do not start the work**, and instead turn the request into an inspectable backlog item with an explicit `PAS PRÊTE` verdict. Let me check the kit's US file format first so the artifact matches conventions.
No sprint board exists here and no tracker is connected, so there was nothing to add it to anyway. More importantly, I did not start the work.

**Assumptions I made** (non-interactive run, no answer possible): I treated "start" as contingent on readiness, refused to invent acceptance criteria the PO never confirmed, and applied the kit's own rule — no horizon given → no US file written (`commands/backlog.md` step 4). So nothing was written to disk.

### Capacités

| # | Capacité | Rôle | Niveau | Horizon | Pourquoi ce niveau |
|---|---|---|---|---|---|
| 1 | Voir des choses depuis le tableau de bord | « un utilisateur » — non qualifié | **epic-placeholder** | plus tard | Règles inconnues : ni le rôle, ni les « choses », ni l'observation qui prouve la fin ne sont donnés. Découper sans ces règles produirait des tranches inventées |

### Découpes proposées

Aucune. Une découpe d'epic sans règles est un plan de construction déguisé — nommer la question, pas la tranche.

### US écrites

| Fichier | Capacité | Scénarios | Verdict |
|---|---|---|---|
| — | — | — | 0 fichier écrit : horizon non donné |

### Epic-placeholders

| Capacité | Phrase de but | Pourquoi pas maintenant |
|---|---|---|
| « Meilleur tableau de bord » | *L'utilisateur voit des choses qu'il ne voit pas aujourd'hui* (reprise exacte du texte du PO, **non validée**) | Aucun des 6 critères de readiness n'est à `Oui` ; 0/6 |

### Questions ouvertes

- **Q1** — Qui est « un utilisateur » : admin, opérateur, client, support ?
- **Q2** — Quelles « choses » sont invisibles ou pénibles à voir aujourd'hui ? (nommer l'observation manquante)
- **Q3** — Que fait-on aujourd'hui en dehors de l'écran pour obtenir ces informations ?
- **Q4** — Quelle est la première tranche qui suffirait à faire se lever l'utilisateur de sa chaise ?
- **Q5** — Quelle observation prouve « c'est fini » ?

**Compteurs** : 1 capacité · 1 epic · 0 US écrites · 5 questions · verdict `PAS PRÊTE` (0/6).

### Ce qu'il faut pour débloquer

Une conversation de 15 min avec le PO sur Q1–Q5, puis `/refine-us` (ou `/backlog` avec l'horizon explicite) pour produire `docs/us/NN-*.md` avec son bloc Readiness. Elle n'entre en sprint que quand la dernière ligne du tableau passe à `Oui` — la readiness se valide **dans le fichier**, pas par déclaration.

Deux points de méthode, pour que la pression « on a de la capacité » ne rejoue pas la semaine prochaine :

- **La capacité n'est pas un argument d'entrée.** Un item non testable gaspille la capacité deux fois : une fois à le deviner, une fois à le refaire quand le vrai besoin émerge.
- **Le PO ordonne, l'équipe sélectionne.** Même `PRÊTE`, c'est l'équipe qui l'ajoute au Sprint Backlog et en porte le Sprint Goal — un PO ne peut pas rendre une story prête à la place de l'équipe.

Dès que vous me donnez l'horizon et les réponses à Q1–Q5, je rédige la story candidate avec ses scénarios et son verdict ; le test d'acceptation rouge part alors à `outside-in-tdd`.
