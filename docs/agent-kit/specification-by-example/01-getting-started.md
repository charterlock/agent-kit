# Partie 1 — Bien démarrer (ch. 1-4)

## 1. Les bénéfices

> Building the product right and building the right product are two different things. We need to do both in order to succeed. (p. 3)

Depuis dix ans, la communauté s'est concentrée sur **construire correctement** (pratiques techniques, TDD, CI). Mais livrer vite un produit faux ne vaut pas mieux que livrer lentement un produit juste. Pour construire le **bon** produit, il faut (p. 4) : la même compréhension partagée par tous les acteurs, des spécifications précises (pas de rework dû aux ambiguïtés), un moyen objectif de mesurer « c'est fini », et une documentation qui facilite le changement.

Quatre bénéfices ressortent des ~50 projets étudiés (p. 6) :

1. **Changer plus efficacement** — grâce à la *living documentation*, source fiable sur la fonctionnalité, aussi fiable que le code mais lisible. Iowa Student Loan a réécrit un cœur de système en un mois ; Songkick estime avoir économisé 50 % du temps de changement (p. 6-8).
2. **Meilleure qualité** — des attentes claires et une validation efficace. Sabre a livré avec un seul incident de sévérité 1 ; BNP Paribas (Sierra) tourne sans incident majeur depuis 2005 (p. 8-9).
3. **Moins de rework** — la collaboration sur les specs élimine les allers-retours. Sky Network Services : « nous livrons quand nous disons livrer » ; Trader Media a vu la qualité plonger quand l'équipe a abandonné la pratique sous pression (p. 12-14).
4. **Meilleur alignement des rôles** — fin des colonnes « done », « done-done », « done-done-done » ; analyse, dev et test convergent (p. 14-16).

Le bénéfice ne concerne pas que l'agile : une entreprise télécom en Waterfall a économisé 1,7 M£ en 2007 en détectant les défauts plus en amont (p. 12).

## 2. Les sept patterns, en survol

Les sept patterns du processus (p. 19-24), à l'ordre délibéré mais **just-in-time** (on ne les enchaîne pas d'un coup, ni avant le dev — p. 18) :

1. **Dériver le scope des objectifs.** Un scope est une solution. Confier la solution au client, c'est lui demander d'être concepteur logiciel ; or « business users aren't software designers » (p. 19).
2. **Spécifier en collaboration.** Une spec écrite seul laisse des détails se perdre ; la collaboration capte la connaissance de toute l'équipe (p. 19-20).
3. **Illustrer par des exemples.** Le langage naturel est ambigu ; les exemples concrets chassent les incompréhensions et définissent la cible (p. 20).
4. **Raffiner la spécification.** Les exemples bruts ont trop de détail ; on retire le superflu pour ne garder que *ce que* le logiciel doit faire, pas *comment* (p. 20-21).
5. **Automatiser sans changer la spécification.** L'automatisation ne traduit pas la spec, elle la garde littéralement identique → spécification exécutable, une seule source de vérité (p. 21-22).
6. **Valider fréquemment.** Une spec exécutée souvent devient aussi fiable que le code (p. 23).
7. **Faire évoluer la documentation.** Les specs bien organisées et mises à jour forment une living documentation (p. 24).

**Tests = spécifications.** Quand une spec est écrite en exemples très concrets, elle sert de test ; automatisée, elle devient un test d'acceptation exécutable. Pour ce livre, les deux mots sont interchangeables (p. 23). Les tests exploratoires ou d'utilisabilité, eux, ne sont pas des specs.

L'exemple fil rouge « free delivery » (p. 24-27) montre l'artefact de bout en bout : but business → scope (user stories) → exemples clés → specification with examples → spécification exécutable → living documentation.

## 3. Living documentation

Deux modèles coexistent (p. 29) : le modèle **centré test d'acceptation** (ATDD — cibles claires, anti-régression) et le modèle **centré spécification de comportement** (BDD — compréhension partagée par la collaboration). Aucun n'est supérieur : le premier sert à l'adoption initiale, le second à expliquer le delivery une fois en régime.

Mais le bénéfice de long terme n'est pas l'anti-régression (l'efficacité de détection de la régression n'est que de 23 %, Capers Jones, p. 29). C'est la **documentation**. Le vrai problème que résout la living documentation : le « **system archeology** » — reverse-engineer la fonctionnalité depuis le code quand personne ne sait plus ce que fait le système (Christian Hassa, p. 30).

- La documentation papier « pas tout à fait correcte » vieillit comme du mauvais vin (p. 30) ; le code non documenté force l'archéologie.
- Les **tests automatisés** souffrent du problème inverse : faciles à trouver (ils échouent), mais difficiles à maintenir s'ils ne révèlent pas leur *but* (p. 31).
- La living documentation réconcilie les deux : les specs exécutables vivent avec le code, toujours synchronisées. Tim Andersen (Iowa Student Loan) : « si je ne peux pas l'avoir de façon automatisée, je ne lui fais pas confiance » (p. 32).
- **« Si les spécifications avec exemples étaient des pages, la living documentation serait le livre »** (p. 32).

Traiter la documentation comme un artefact de livraison à part entière tranche d'emblée des questions : les specs vont en gestion de version, restent en langage métier (pas technique), leur clarté n'est plus de la dette technique, et on ne les délègue pas à un junior (p. 34-35). Le modèle vaut surtout pour les systèmes qui automatisent des processus métier complexes ; un projet centré UI en tirera moins (p. 35).

## 4. Amorcer le changement

Les idées datent (Weinberg & Gause 1989, le modèle V 1986, Ward Cunningham et WyCASH+ 1989), mais les longues phases de delivery les rendaient impraticables. L'agile, en raccourcissant les phases, les rend viables (p. 36). Adam Geras : « la qualité, c'est être préparé pour l'habituel afin d'avoir le temps d'affronter l'inhabituel » (p. 37).

Amorcer passe par le **processus** (p. 37-42 : commencer par l'automatisation des tests fonctionnels, éviter le vocabulaire « agile » face aux sceptiques, garder une personne sur les scripts legacy, obtenir le sign-off sur le scope plutôt que sur les specs) et par la **culture** (p. 43-49 : s'assurer du soutien du management, vendre la pratique comme une meilleure façon de faire du test d'acceptation, ne pas faire de l'automatisation un but, ne pas se focaliser sur un outil).

Deux points de sign-off et de traçabilité (p. 55-59) : garder les specs exécutables en version control, et adapter le sign-off (itération par itération, jalons plus longs, exigences réglementaires). Les **signaux d'alerte** (p. 59-62) : des tests qui changent sans cesse, des « boomerangs » (un changement en casse un autre), un désalignement organisationnel, du code « just in case », et la « shotgun surgery » (une modification qui éclate partout).
