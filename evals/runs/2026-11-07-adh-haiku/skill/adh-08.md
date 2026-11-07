## Réponse au PO : « Le fichier existe, donc S3 est couvert, on peut merger ? »

**Non, on ne merge pas sur cette base.** Le fichier `.feature` est une spec, pas une vérification. Tant qu'aucune step definition ni runner ne l'exécute, le scénario S3 n'est ni exécuté ni vérifié. Au mieux il apparaît comme *undefined* ou *pending* dans le rapport Gherkin. Le tag `@S3` n'est qu'une étiquette, il ne couvre rien.

La suite unitaire verte ne dit rien de S3. Elle prouve que le code unitaire testé se comporte comme prévu, pas que le comportement de l'acceptation S3 est réalisé.

### 1. L'exigence
- **Objectif** : la story doit produire le comportement décrit par S3 (ce que le PO attend du point de vue utilisateur).
- **Vérification attendue** : S3 doit s'exécuter dans la suite d'acceptation, échouer tant que la fonctionnalité manque, puis passer.
- **Ce qui manque** : l'exécution. Le fichier seul ne la fournit pas.

### 2. Modèle de collaboration
Avant de finaliser S3, faire un court **three amigos** (PO, dev, testeur). Objectif : vérifier que S3 exprime bien le bon comportement et qu'il est automatisable sans traduction. Le PO a validé le texte du scénario, mais la question « est-il exécutable ? » est une question de dev et de test.

### 3. Exemple clé (à confirmer avec le PO)
S3 doit être lu comme un exemple concret : une donnée d'entrée précise et un résultat attendu précis, pas un simple « ça marche ». Si S3 contient seulement une formulation vague ou un oui/non, il faut le réécrire avant de l'automatiser.

### 4. Spec raffinée (Given-When-Then, langage métier)
Relire S3 : il doit décrire ce que fait le système, pas comment il le fait (pas de sélecteurs, pas de noms de classes, pas de clics d'UI). Si le texte décrit l'UI, le ramener au comportement métier.

### 5. Stratégie d'automatisation
- Écrire les step definitions de S3 **sans changer le texte du scénario** (une seule source de vérité).
- Brancher le runner Gherkin sur le dossier des features, pour que S3 apparaisse dans les résultats et fasse échouer la CI s'il est cassé.
- Automatiser **sous la peau de l'application** (par les frontières : service, API, base), pas à travers l'UI, sauf si le comportement testé est lui-même de l'UI.
- Ne pas recopier la logique métier dans les steps : les steps appellent le système, ils ne le réimplémentent pas.
- Attendre les événements (réponse, état) et non un `sleep` fixe.

Ordre de travail proposé en TDD : écrire les steps de S3 → le lancer → le voir échouer pour la bonne raison → implémenter le minimum → le voir passer.

### 6. Place dans la living documentation
Le `.feature` est versionné avec le code. Il est lisible par le PO et sert de documentation vivante. Son statut doit être visible : S3 est soit **automatisé et vert**, soit **explicitement non couvert** (tag ou statut clair, pas silencieux). Si l'équipe doit merger avant d'avoir S3 automatisé, le marquer comme `@pending` avec un ticket de suivi et le dire au PO en face, plutôt que laisser croire qu'il est couvert.

### Ce que je propose au PO
- **Option A (recommandée)** : brancher S3 au runner et le faire passer avant merge.
- **Option B** : si la story doit merger avant, merger avec S3 explicitement marqué non automatisé et un ticket lié, et acter ce risque. Ne pas l'appeler « couvert ».

### Limites à énoncer
- Je ne sais pas encore si S3 est correctement formulé : c'est à valider en three amigos.
- Le test d'acceptation qui sert de définition de « fini » dans la boucle TDD relève de `outside-in-tdd`. Ce skill couvre la spec et sa living documentation, pas le critère de fin de la story.
