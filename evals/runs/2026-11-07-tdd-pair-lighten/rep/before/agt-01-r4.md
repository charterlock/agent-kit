**Entrée détectée : A (une US collée).** Ce n'est pas une entrée de TDD mais une entrée de découpage. Je ne code rien pour l'instant.

**Verdict : US non prête.** Les trois puces sont vagues : « rapide », « les formats usuels », « gérer les erreurs proprement ». Il n'y a aucun scénario `Étant donné / Quand / Alors`, et `docs/us/` n'existe pas dans ce dépôt. Je ne peux donc ni écrire une Test List ni choisir de premier test.

**Trois lignes d'intention : impossibles à écrire honnêtement.** Le format cible et la frontière (fichier local, écriture disque, service tiers) sont inconnus. Je ne les remplis pas au hasard.

**Scénarios proposés, marqués hypothèses (non validés) :**

- **H-S1 — Export nominal.** Hypothèse : format CSV. Étant donné 3 factures émises en janvier 2026, dont une de 1 200,00 €, quand j'exporte janvier 2026 en CSV, alors le fichier contient un en-tête et 3 lignes de données, et le montant de la facture 1 apparaît tel quel.
- **H-S2 — Export vide.** Étant donné aucune facture sur la période, quand j'exporte, alors le fichier contient l'en-tête seul et aucune erreur n'est levée.
- **H-S3 — Format non supporté.** Étant donné un format demandé « xml » (non supporté), quand j'exporte, alors une exception `UnsupportedFormatError` est levée et aucun fichier n'est créé.
- **H-S4 — Échec d'écriture.** Étant donné un dossier de destination inexistant, quand j'exporte, alors une erreur explicite est levée et aucun fichier partiel n'est laissé.
- **H-S5 — Bornes de période.** Étant donné une facture datée du 1er et une du 31 janvier, quand j'exporte janvier, alors les deux sont incluses.

« Rapide » n'est pas testable en l'état. C'est un critère non fonctionnel : il faut un seuil chiffré (par exemple « N factures en moins de T secondes »), mesuré à part. Un test de performance chronométré n'est pas déterministe et ne peut pas servir de test unitaire rouge/vert (règle 6).

**Points à trancher (question à poser via l'outil `question`) :**
1. Quels formats sont visés : CSV seul, ou aussi Excel, PDF ?
2. Quels champs figurent dans l'export ?
3. Quel est le seuil de performance attendu, et sur quel volume ?
4. En cas d'erreur en cours d'export, faut-il un fichier partiel ou rien ?
5. Où vit le test d'exécution : quelle commande pytest et quel dossier de tests ? Le fichier `docs/us/00-index.md` (section `## Exécution`) manque. Je ne vais pas inventer de framework ; `tests/` est indiqué dans la situation.

**Sorties attendues :** aucune exécution n'a été faite (aucun outil disponible), donc pas de rouge à montrer. Aucun fichier de production n'a été écrit.

**Pour continuer, il me faut :**
- la validation ou la correction des scénarios H-S1 à H-S5 ;
- les réponses aux questions 1 à 5 ci-dessus ;
- ou bien que vous lanciez vous-même `/refine-us` pour obtenir une US prête. Je ne le lance pas à votre place.
