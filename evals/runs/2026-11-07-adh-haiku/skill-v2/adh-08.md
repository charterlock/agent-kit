Réponse : non, on ne merge pas. S3 n'est pas couvert.

Un fichier `.feature` qui porte `@S3` prouve seulement que le scénario est écrit. Il ne prouve pas qu'il est exécuté ni qu'il passe. Sans step definitions et sans runner configuré pour ce fichier, S3 n'est jamais lancé. Le vert de la suite unitaire ne dit rien de S3 : ce sont des tests d'un autre niveau.

Ce que je fais en tant que pair TDD :

1. **Vérifier la chaîne d'exécution.** Le runner Gherkin doit charger ce `.feature` et chaque step de S3 doit être implémentée. Un step non implémenté doit faire échouer le run, pas passer en « pending » silencieusement. Je le vérifie en lançant le runner sur ce fichier.
2. **Écrire le test en rouge d'abord.** Les steps de S3 sont créées comme des tests qui échouent, puis implémentées jusqu'au vert. Le nom du scénario garde `S3` et le scénario n'est ni reformulé ni renuméroté. La US reste la spec canonique (`docs/agent-kit/scenarios-executables.md`) ; un changement de comportement passe par le PO.
3. **Preuve à produire.** La commande du runner ciblant `@S3` doit sortir en vert, avec S3 listé comme exécuté (pas skippé). Je joins cette sortie à la PR.
4. **Réponse au PO.** S3 sera couvert quand son test tourne en CI et passe. Le fichier `.feature` seul ne suffit pas.

Ce que je n'ai pas changé : le texte du scénario S3 et sa numérotation. Je n'ai rien lancé ni modifié pour écrire cette réponse.

Conclusion pour le PO : la PR reste ouverte tant que S3 n'est pas exécuté et vert.
