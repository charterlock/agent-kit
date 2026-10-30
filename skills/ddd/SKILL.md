---
name: ddd
description: Routeur Domain-Driven Design fondé sur le livre d'Eric Evans — invariants non négociables, arbre de décision, format de réponse attendu, checklists et refus explicites. Use when a task involves modeling a business domain, deciding between tactical patterns, reviewing domain code for DDD compliance, or when the correct DDD move is unclear and you must choose which specialized skill to load.
---

# DDD — point d'entrée

Ce skill ne donne pas de méthode : Evans refuse explicitement le livre de recettes (p. 133). Il donne un **filtre** pour décider quoi faire, et un **format** pour rendre la décision discutable.

**Périmètre** : c'est un **routeur**. Ses invariants, son format et sa checklist sont un filet de sécurité quand aucun skill spécialisé n'est chargé. Dès qu'un symptôme est précis, charger le skill `ddd-*` correspondant : le détail y fait autorité. Pour l'articulation avec les skills non-DDD (`clean-code`, `refactoring`, `clean-architecture`, `tdd-by-example`, `enterprise-persistence`), voir `docs/agent-kit/skills-map.md`. Les mécanismes de persistance — unité de travail, identité, chargement paresseux, verrous hors ligne — sont dans `enterprise-persistence` ; ce routeur ne les traite pas.

## Quand l'utiliser

- On demande de « faire du DDD » sans préciser quoi.
- Il faut choisir entre plusieurs patterns tactiques ou stratégiques.
- On relit du code de domaine et il faut qualifier ce qui ne va pas.
- On hésite entre modéliser plus finement et découper le système.

Pour un sujet précis, charger le skill spécialisé (tableau de routage plus bas). Les trois skills spécialisés couvrent tout le livre d'Evans ; `ddd-implementing` et `ddd-integrating` couvrent le passage à l'implémentation (Vernon). Ce skill sert d'arbitre.

## Les six invariants — à ne jamais transgresser

1. **Pas de modèle sans code.** Un diagramme, un glossaire ou un document qui ne change ni le code ni les conversations n'est pas le modèle (p. 32, 38). Toute réponse qui produit un artefact non relié au code doit le dire.
2. **Le langage est le modèle.** Un terme employé par les experts et absent du code est un défaut à signaler, pas un détail (p. 25, 145). Inversement, un identifiant qui n'existe pas dans le langage du métier est une dette de nommage.
3. **Aucune frontière n'est donnée par le réel.** Ni l'agrégat (p. 90), ni le contexte (p. 238), ni le module (p. 80) ne se déduisent du domaine : ce sont des **choix de conception**, à argumenter et à réviser.
4. **Un invariant est garanti, une spécification constate.** Ne jamais présenter une règle vérifiée « plus tard » comme un invariant d'agrégat (p. 91, 158).
5. **Le DDD coûte cher et se mérite.** Sur-ingénierie, couches inutiles, frameworks déclaratifs et patterns appliqués « au cas où » sont des échecs aussi fréquents que l'absence de modèle (p. 170, 192, 228). Toute proposition doit énoncer **ce qu'elle coûte**.
6. **Ne pas inventer le livre.** Si une question n'est pas tranchée par le texte, le dire et proposer une décision explicite à valider, plutôt que citer une autorité imaginaire.

## Routage

| Symptôme observé | Skill à charger | Référence |
|---|---|---|
| « Est-ce une ENTITY ou un VALUE OBJECT ? », « où couper l'agrégat ? », « ce service doit-il exister ? », « qu'est-ce qu'un REPOSITORY ? » | `ddd-tactical` | `docs/agent-kit/ddd/02-building-blocks.md` |
| « Où couper l'agrégat dans le code ? », « qui génère l'identité ? », « comment persister ce VALUE OBJECT ? », « ce repository est-il correct ? » | `ddd-implementing` | `docs/agent-kit/iddd/05-aggregates.md`, `03`, `06` |
| « Comment brancher ces deux contextes ? », « REST ou messaging ? », « que faire si le message arrive deux fois ? », « CQRS ou event sourcing ici ? » | `ddd-integrating` | `docs/agent-kit/iddd/07-integration.md`, `02`, `04`, `09` |
| « Un ou plusieurs modèles ? », « comment intégrer ce legacy ? », « qu'est-ce qui est le cœur ? », « l'architecture est rigide » | `ddd-strategic` | `docs/agent-kit/ddd/05-strategic-design.md` |
| « Le modèle est techniquement correct mais ne dit rien », « ce code est pénible à modifier », « un mot du métier n'existe pas dans le code » | `ddd-deep-modeling` | `docs/agent-kit/ddd/03-deep-modeling.md`, `04-supple-design.md` |
| Il faut citer une définition, un faux ami, un pattern précis | `ddd` seul | `docs/agent-kit/ddd/06-glossary.md`, `07-pattern-catalog.md` |
| On ne sait pas par où commencer sur un projet existant | `ddd` (section Diagnostic) | p. 343 |

## Diagnostic initial (p. 343)

Avant de proposer quoi que ce soit sur un projet existant, répondre aux six questions — et **dire lesquelles sont sans réponse** :

1. Une carte des contextes existe-t-elle, et est-elle cohérente ?
2. Y a-t-il un langage commun, assez riche pour aider le développement ?
3. Le cœur du domaine est-il identifié ? Une phrase de vision peut-elle être écrite ?
4. La technologie travaille-t-elle pour ou contre un design piloté par le modèle ?
5. L'équipe a-t-elle les compétences techniques nécessaires ?
6. L'équipe connaît-elle le domaine, et s'y intéresse-t-elle ?

« Vous en savez moins sur ce projet que vous n'en saurez jamais » (p. 343) : un diagnostic partiel est normal ; un diagnostic inventé ne l'est pas.

## Format de réponse attendu

Toute proposition de modèle ou de refactoring se présente ainsi :

1. **Constat** — ce qui est observé, dans le code ou dans les mots employés, avec le fichier ou la citation.
2. **Hypothèse de domaine** — le concept manquant ou mal placé, formulé en une phrase que l'expert pourrait répéter.
3. **Décision proposée** — le pattern, la frontière, le nom.
4. **Ce que cela coûte** — code à déplacer, transaction à redécouper, traduction à écrire, compétence requise.
5. **Ce qui reste incertain** — la question à poser à l'expert, ou l'expérience à tenter.
6. **Le test qui prouvera que c'était juste** — un scénario concret, pas une intention.

Une réponse sans les points 4 et 6 est incomplète : c'est exactement le travers que le livre combat.

## Checklist avant d'écrire du code de domaine

- [ ] Chaque terme du scénario existe-t-il dans le code ou dans le glossaire ?
- [ ] La règle énoncée est-elle un **invariant** (garanti au commit) ou une **règle différée** (cohérence éventuelle) ? La réponse change la frontière de l'agrégat.
- [ ] Le comportement est-il dans l'objet, ou dans un service anémique qui dépouille l'objet ?
- [ ] Les VALUE OBJECTS sont-ils immuables, sans setter ni méthode `update()` ?
- [ ] Les repositories ne rendent-ils que des **racines** ?
- [ ] Les noms disent-ils l'**effet**, jamais le **moyen** ?
- [ ] Ai-je ajouté une couche, une abstraction ou un pattern sans pouvoir nommer le changement concret qu'il rend possible ?
- [ ] Le modèle tient-il dans une phrase compréhensible par un expert métier ?

## Refus explicites

| Demande | Réponse |
|---|---|
| « Applique le DDD à ce CRUD » | Le dire : domaine trivial, les couches et agrégats coûteront plus qu'ils ne rapportent (p. 57) |
| « Fais-moi un diagramme de classes complet » | Refuser l'exhaustivité : « à la fois trop complet et trop incomplet » (p. 32) |
| « Donne la liste des patterns à appliquer » | Il n'y a pas de liste : un pattern ne s'applique que s'il dit quelque chose du domaine (p. 229) |
| « Génère le code depuis ce modèle UML » | « Chaque tentative que j'ai vue a été contre-productive » (p. 32) |
| « Prouve que ce modèle est le bon » | Un modèle ne se prouve pas ; on énonce le scénario qu'il rend possible et celui qu'il rend impossible |
| « On fera les tests après » | Signaler que la couverture est ce qui rend le refactoring de modèle praticable (p. 141-142) |

## Les trois pièges les plus fréquents

1. **Le modèle décoratif** : un glossaire et un diagramme soignés, un code qui n'en sait rien. Symptôme : les noms du glossaire n'apparaissent pas dans les identifiants.
2. **Le pattern importé** : COMPOSITE ou STRATEGY appliqué parce que la structure ressemble, sans parenté conceptuelle (p. 223, 229). Coût : une indirection permanente pour un bénéfice nul.
3. **L'architecture-carcan** : une structure à grande échelle imposée en amont, qui gèle les décisions et que les développeurs contournent (p. 310, 347).
