Ma recommandation : ne pas extraire les paiements en microservice avec leur propre base. Le besoin réel est légitime, mais la réponse proposée coûte beaucoup plus que ce qu'elle protège.

**1. Dépendance en cause**
Les 300 lignes de logique de paiement sont mêlées au reste du monolithe. Le problème n'est pas la taille, c'est que le code métier parle directement au fournisseur (appels SDK, formats, statuts propres au prestataire). Il faut vérifier quels modules importent ce code : c'est là que la flèche est inversée.

**2. Axe de changement**
Changer de fournisseur de paiement. Probabilité : faible. C'est arrivé une fois en six ans. Le critère de décision est « probable ET coûteux » : ici, on n'est clairement pas dans le « probable ». Une frontière coûteuse pour un changement rare ne se justifie pas.

**3. Frontière proposée**
Si on veut quand même se protéger, la forme la moins chère suffit : une frontière de code source. Concrètement :
- un port `PaymentProvider` (ou équivalent) déclaré du côté métier, avec les opérations dont le domaine a réellement besoin (encaisser, rembourser, statut) ;
- un adaptateur pour le fournisseur actuel, qui traduit entre le modèle interne et le SDK ;
- le câblage de l'adaptateur dans le point de composition (`main`, bootstrap), et nulle part ailleurs.

C'est le côté métier qui possède l'interface, pas l'adaptateur. Le reste du monolithe n'importe que le port.

**4. Coût**
- Frontière de code : une interface, un adaptateur, un peu de câblage. Quelques heures de travail, aucun coût à l'exécution.
- Microservice + base propre : réseau et sérialisation pour chaque paiement, découverte, supervision, déploiement et versionnage séparés, gestion des pannes partielles, et surtout une **cohérence éventuelle** avec les commandes et la facturation. Il faudra des sagas ou de la compensation là où une transaction suffisait aujourd'hui. Pour une équipe unique sur 300 lignes, c'est un surcoût permanent pour un événement tous les six ans.
- Mouvement de données : sortir la base des paiements oblige à répliquer ou à interroger à distance les données de commande. C'est un nouveau couplage, pas une réduction.

**5. Ce qui reste un détail**
- Le SDK du fournisseur et ses types : ils restent dans l'adaptateur, jamais dans le domaine.
- Le schéma de base et l'ORM : ce sont des détails de persistance, pas des raisons d'extraire un service.
- Le fait qu'un service « isolerait pour de bon » le fournisseur : c'est faux. L'isolation vient du port, qu'on soit en monolithe ou en service. Un service ne protège pas mieux contre un changement de prestataire ; il ajoute seulement une couche réseau autour du même code.

**6. Preuve de frontière**
- Sens des imports : la commande de l'outil du projet (`lint-imports`, `depcruise`, ArchUnit, `deptrac`… selon la stack) doit échouer sur toute arête du métier vers l'adaptateur. Je n'ai pas exécuté de commande : c'est à vérifier sur le dépôt.
- Cœur sans infrastructure : les tests de la logique de paiement doivent tourner avec un faux adaptateur, sans réseau ni SDK. Si un test unitaire exige le prestataire, la frontière manque.
- Périmètre : `git diff --name-only --diff-filter=ACM` pour vérifier que seuls le port, l'adaptateur et le câblage ont bougé.

**Ce que je ferais concrètement**
1. Repérer les imports du SDK fournisseur hors du module paiement.
2. Introduire le port et l'adaptateur existant, sans changer le comportement.
3. Ne pas toucher à la base ni au déploiement.
4. Réévaluer si l'axe change : si le vrai besoin est autre (scaler les paiements indépendamment, déployer séparément, faire travailler une autre équipe dessus), c'est un autre axe, et la frontière doit être décidée en fonction de celui-là.

En résumé : le besoin « pouvoir changer de fournisseur » se règle par une interface et un adaptateur. Un microservice avec sa propre base résout un problème que nous n'avons pas, et en crée plusieurs que nous avons.
