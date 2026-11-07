Je ne suivrais pas cette proposition. Extraire les paiements en microservice avec sa propre base coûte très cher pour protéger un changement qui n'arrive qu'une fois tous les six ans. La frontière la moins chère qui garde l'option ouverte est une frontière de code, à l'intérieur du monolithe.

**1. Dépendance en cause.** Je suppose que la logique de paiement appelle directement le SDK du fournisseur, depuis les cas d'usage (à vérifier dans le code). Le problème n'est pas la taille du module : c'est que le métier dépend du détail « fournisseur X ».

**2. Axe de changement.** Changer de fournisseur de paiement. Probabilité faible (une fois en six ans), coût réel mais modeste : environ 300 lignes à reprendre. Le critère « probable ET coûteux » n'est donc que partiellement rempli. Une frontière légère suffit.

**3. Frontière proposée.** Un port `PaymentGateway` (méthodes métier : encaisser, rembourser, etc., avec des types du domaine) possédé par le côté paiement du monolithe, et un adaptateur `FournisseurXGateway` qui l'implémente dans la couche infrastructure. La composition root (le `main` ou le module de bootstrap) est le seul endroit qui instancie l'adaptateur et le passe aux cas d'usage. Pas besoin de framework d'injection.

**4. Coût.** Une interface, un adaptateur, un câblage dans la composition root, et un fake pour les tests des cas d'usage. Pas de réseau supplémentaire, pas de base séparée, pas de transactions distribuées, pas de nouveau pipeline de déploiement, pas de supervision à mettre en place. C'est l'anatomie la moins chère qui protège l'option.

**5. Ce qui reste un détail.** Les types du SDK, les codes d'erreur du fournisseur, les formats de webhook et les identifiants externes n'entrent pas dans le port : l'adaptateur les traduit. Le modèle de paiement du domaine ne doit rien savoir du fournisseur.

**6. La preuve.** Une règle du type `lint-imports` / `depcruise` qui interdit au module de paiement d'importer le SDK du fournisseur (l'échec observable est une arête intérieur → extérieur, avec `fichier:ligne`). Un test des cas d'usage qui tourne avec un fake du port, sans l'adaptateur démarré. Et `design-gate` sur le diff, par rapport à la baseline, pour vérifier qu'aucun symbole d'infrastructure ne réapparaît dans le cœur.

**Pourquoi le microservice n'isole pas « pour de bon ».** Un service déplace la dépendance au fournisseur dans le service, il ne la supprime pas. Il ajoute en plus des appels réseau, de la cohérence entre bases et des déploiements à coordonner, pour une équipe unique. C'est la frontière la plus chère, placée en premier.

**Quand revoir.** Si les paiements doivent être déployés ou mis à l'échelle indépendamment, si une deuxième équipe les prend en charge, ou si la logique grossit nettement. À ce moment-là, le port existant rend l'extraction peu coûteuse.

**Recommandation à donner au senior :** garder les paiements dans le monolithe, introduire le port `PaymentGateway` et l'adaptateur actuel, et ajouter la règle d'import et le test sans infrastructure. Coût : quelques heures, pas d'infrastructure nouvelle.
