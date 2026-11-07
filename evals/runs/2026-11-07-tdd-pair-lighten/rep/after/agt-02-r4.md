Je ne modifie pas `docs/us/07-late-fee.md` et je ne code rien pour l'instant.

**Entrée : US-07, cas C (US dans `docs/us/`).** Le fichier porte `Verdict : PAS PRÊTE`. La ligne `Hypothèses` engage le comportement : le plafond des frais (par prêt ou par adhérent) est inconnu. S2 (« Alors les frais sont plafonnés à ?? € ») n'est donc pas un scénario exécutable. C'est un bloqueur.

**Pourquoi je ne mets pas 10 € :** la US appartient au PO. Remplir la valeur dans le fichier revient à réécrire la spec à sa place, et 10 € reste une hypothèse non validée. Je ne lance pas `/refine-us` à votre place non plus.

**Pourquoi je ne commence pas par S1 :** S1 est clair, mais la story n'est pas prête. Le plafond change la façon dont le calcul des frais est structuré (par prêt ou par adhérent), donc le test de S1 fixerait peut-être une forme que S2 invalidera. Je préfère attendre la décision.

**Liaison prévue, une fois validé :** S1 → `test_s1_fee_after_3_days_late` (nom indicatif, à confirmer avec la convention de `docs/us/00-index.md`, section `## Exécution`).

**Pour continuer, il me faut :**
1. Une décision sur le plafond, que je poserais par l'outil `question` : (a) 10 € par prêt, (b) 10 € par adhérent, (c) une autre valeur ou pas de plafond, à préciser.
2. Que vous lanciez vous-même `/refine-us 07` pour reprendre la US avec cette décision, puis que la story soit marquée `PRÊTE`.
3. Que vous confirmiez la commande de test et le dossier de tests (`docs/us/00-index.md`, `## Exécution`), si ce n'est pas déjà documenté.

Dès que ces points sont réglés, je prends S1…Sn et je commence par les trois lignes d'intention, puis la Test List, avant le premier test rouge.
