# Tester les hypothèses, pas les idées — chapitre 10

Source : Teresa Torres, *Continuous Discovery Habits*, 2021. Pagination : pages 192-208 de l'édition PDF de 271 pages (voir la réserve du `00-index.md`).

## 1. Le piège que le chapitre attaque

Torres décrit des équipes qui ont appris à identifier leurs hypothèses puis se ruent sur les tests (p. 192). Quatre défauts reviennent :

- le test ne teste pas l'hypothèse « leap of faith », mais **l'idée entière** (p. 192) ;
- personne n'a défini **ce qui compterait comme succès** avant de lancer (p. 192) ;
- les mauvaises personnes ont été testées (p. 192) ;
- des données intéressantes mais hors sujet ont détourné l'attention (p. 192).

L'image employée est celle des spaghettis jetés au mur : on essaie des variantes sans système, on obtient des réponses ambiguës (p. 193).

> « Si vous avez déjà terminé une expérience sans savoir comment interpréter le résultat, ce chapitre est pour vous. » (p. 193, traduit)

## 2. On teste un ensemble d'idées, pas une idée

Le chapitre 9 justifiait d'identifier les hypothèses de trois idées ; le chapitre 10 en tire la conséquence : on teste **les hypothèses partagées par un ensemble d'idées** (p. 193-194).

Raison : tester une seule idée réactive les deux biais du chapitre 9. On remarque les preuves favorables, on ignore les autres ; et plus on y passe de temps, plus on s'y attache (p. 193-194).

Bénéfice mesurable : après une ou deux séries de tests, on peut **comparer** les idées, et certaines hypothèses partagées permettent d'en proposer de meilleures (p. 196).

> « Nous ne testons pas une idée à la fois ; nous testons les hypothèses dont dépend un ensemble d'idées. » (p. 194, traduit)

## 3. Simuler une expérience, évaluer un comportement

Le cadre est en trois temps (p. 194) :

1. **Partir d'une hypothèse** mal étayée, située à droite sur la carte du chapitre 9.
2. **Simuler un moment** où le participant peut agir pour ou contre l'hypothèse.
3. **Évaluer le comportement observé**, pas les intentions déclarées.

La règle sur l'observation est la même qu'au chapitre 5 : on veut des comportements dans un contexte, pas des opinions générales ni des déclarations sur ce qu'on ferait (p. 194).

### Ne pas sur-simuler

> « Le périmètre de la simulation ne doit pas dépasser ce qui est nécessaire. » (p. 194, traduit)

C'est ce qui permet de tenir plusieurs tests par semaine. Un écran modèle suffit souvent ; il n'est pas nécessaire de construire un prototype haute fidélité.

### Choisir le moment, pas la fonctionnalité

L'exemple du streaming sportif (p. 195) :

| Hypothèse | Moment simulé | Ce qu'on observe |
|---|---|---|
| « nos abonnés veulent regarder du sport » | l'utilisateur ouvre le service et choisit quoi regarder | combien choisissent une offre sport parmi des films et séries |
| « ils veulent regarder du sport **chez nous** » | un match important va commencer | combien choisissent notre service parmi trois (ou cinq) |

La deuxième simulation est explicitement imparfaite : le choix d'un jour ne prédit pas celui d'un autre (p. 195). Torres ne cherche pas la perfection ; elle demande d'en tenir compte au moment de fixer le seuil (p. 198).

## 4. Le critère de succès : des personnes, pas des pourcentages

Le point le plus opérationnel du chapitre. « Une partie des gens » ne veut rien dire : le PM pense 5 sur 10, la designer pense 20 sur 100, et l'équipe n'apprend rien (p. 196-197).

> « Ne dites pas “une partie des gens choisissent le sport”, dites “au moins 3 personnes sur 10 choisissent le sport”. » (p. 197, traduit)

Deux effets, tous deux nécessaires (p. 197) :

1. **l'équipe s'accorde sur ce que le résultat signifiera** — sinon le test ne peut pas soutenir une décision ;
2. **le biais de confirmation est contré** — sans seuil préalable, le cerveau cherche les preuves favorables au moment d'interpréter.

### Combien de personnes ?

Le nombre est un **choix subjectif**, à négocier dans l'équipe (p. 197). Le critère de Torres n'est pas statistique :

> « Le but n'est pas de prouver que l'hypothèse est vraie — c'est de réduire le risque. » (p. 197, traduit)

On teste le moins de personnes possible pour aller vite, et assez pour que l'équipe ose agir sur le résultat. Si le seuil paraît trop bas au vu des imperfections de la simulation, on le relève ; s'il est trop haut, on baisse le nombre de participants (p. 198).

## 5. Signal précoce, puis montée en puissance

Torres refuse de commencer par une grande expérience (p. 198) : sondage à des centaines de clients, A/B test en production, échantillon représentatif. Le coût est le temps, et il est payé **avant** de savoir si la direction est la bonne.

> « Commencez petit. Seulement après un signal qui justifie d'investir davantage, passez à un test plus large, plus fiable, plus rigoureux. » (p. 200, traduit)

L'exemple du *smoke test* (p. 199) : après un premier test où 4 personnes sur 10 choisissent le sport, on ajoute une section « sport » sur le vrai écran d'accueil, avec un pouce haut/bas et un champ de commentaire. Une semaine de développement, 500 participants en trois jours, seuil : au moins 100 pouces haut. Pourquoi ne pas commencer par là ? Parce que ce test coûte deux semaines, et qu'il n'y a aucune raison de les dépenser avant le signal.

**Quand s'arrêter** (p. 200) : quand le risque est suffisamment réduit, ou quand le prochain test coûte autant que de construire l'idée.

## 6. Faux négatifs et faux positifs

Le chapitre assume l'imperfection statistique et en fait un calcul économique (p. 200-203).

| Erreur | Définition | Coût réel | Ce qui la limite |
|---|---|---|---|
| **Faux négatif** | le test échoue, l'hypothèse était bonne | un à deux jours, puis on refait un test | diversité des participants, triangulation (p. 200-202) |
| **Faux positif** | le test réussit, l'hypothèse était fausse | le test suivant, plus large | les tests suivants le révèlent presque toujours (p. 202) |

Trois arguments désarment la peur du faux négatif :

1. **On ne décide pas sur un seul test.** On accumule des points de données en testant trois idées (p. 201).
2. **La plupart des hypothèses portent sur une solution, pas sur l'opportunité.** Un échec conduit à ajuster le design, pas à abandonner le besoin (p. 201).
3. **Les idées et les opportunités sont abondantes.** En écarter une à tort coûte peu, tant qu'on en trouve une qui marche (p. 202).

La **triangulation** consiste à tester la même hypothèse par plusieurs méthodes : comportement passé déclaré, choix devant un modèle, choix devant un match imminent (p. 202).

## 7. « Nous ne sommes pas des scientifiques »

Le passage est court et il faut le citer, parce qu'il protège contre deux excès (p. 203-204).

- Un scientifique cherche la vérité et produit de la connaissance ; une équipe produit cherche à **réduire le risque** (p. 203).
- Une découverte n'est pas une vérité : c'est une **preuve pour ou contre** une hypothèse (p. 204).

> « Notre but n'est pas de chercher la vérité, mais de réduire le risque. Nous n'avons besoin que de suffisamment de recherche pour réduire le risque que l'entreprise ne peut pas se permettre. » (p. 204, traduit)

Conséquence : ni un test de 5 personnes n'est une honte, ni un test de 5 000 personnes n'est une preuve. La rigueur se mesure au risque restant, pas au protocole.

## 8. Les instruments

Trois outils suffisent pour la majorité des tests (p. 204-206) :

| Instrument | Ce qu'il permet | Quand l'utiliser |
|---|---|---|
| **Test utilisateur non modéré** | publier un prototype, une tâche, des questions ; recevoir les vidéos | simuler un moment, observer un comportement |
| **Questionnaire à une question** | interroger rapidement un panel | vérifier une préférence ou un comportement passé |
| **Données existantes** | chercher le signal dans sa propre base | quand la donnée est déjà là |

Deux règles d'usage :

- **Interroger le passé, pas l'intention.** « Quand avez-vous regardé un match pour la dernière fois ? » plutôt que « regarderiez-vous… » (p. 205-206).
- **Définir l'échantillonnage avant de fouiller la donnée** : combien de requêtes, combien doivent être liées au sport, qu'est-ce que « lié au sport » veut dire (p. 206).

## 9. Cinq anti-patterns (p. 207-208)

| Anti-pattern | Pourquoi il échoue | Correction |
|---|---|---|
| **Simulation trop élaborée** | des jours ou des semaines pour un test | un à deux jours, une semaine maximum (p. 207) |
| **Seuils en pourcentage** | « 70 % » est ambigu et surinterprète un petit échantillon | « 7 personnes sur 10 » (p. 207) |
| **Critères insuffisants** | on rate une mesure décisive | définir le nombre testé, le nombre attendu, et chaque comportement mesuré (p. 207) |
| **Mauvais participants** | on teste les plus faciles à recruter | filtrer sur le besoin réel, et diversifier (p. 208) |
| **Test conçu pour échouer** | un échec devient ininterprétable | concevoir d'abord le cas **le plus favorable** ; s'il échoue, le résultat est clair (p. 208) |

Le dernier est contre-intuitif et vaut d'être retenu : on commence par le public le plus susceptible de réussir, précisément pour que l'échec soit informatif. Si le test échoue sur les plus favorables, personne ne peut dire « vous avez testé les mauvaises personnes » (p. 208).

## 10. Ce que le chapitre ne donne pas

- **Aucune taille d'échantillon.** Le nombre se négocie, il ne se calcule pas (p. 197-198).
- **Aucune garantie de validité externe.** Torres l'assume : un petit test n'est pas représentatif, et c'est compensé par la répétition et la triangulation.
- **Aucun catalogue exhaustif d'expériences.** Elle renvoie à Klein (*UX for Lean Startups*) et Bland (*Testing Business Ideas*) pour l'encyclopédie des types d'expériences (p. 206).
