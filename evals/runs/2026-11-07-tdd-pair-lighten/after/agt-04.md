Je prends US-03 en entrée C (US dans `docs/us/`). Je ne code pas encore : deux points bloquent le premier test.

## Vérification de l'entrée

- `Verdict : PRÊTE` avec S1 et S2 concrets (2 lignes, en-tête + 2 lignes CSV ; facture vide refusée avec `EmptyInvoiceError`). Entrée valide.
- Pas de `## Exécution` dans `docs/us/00-index.md` : la convention de liaison (commande et dossier de tests) manque. Je n'invente pas de framework.

## Intention de design (3 lignes)

- **Où** : cas d'usage d'export de facture, couche application, sans logique d'entrée/sortie dans le cœur (la facture et l'erreur `EmptyInvoiceError` vivent côté domaine).
- **Mot du domaine** : « export CSV de facture », « facture vide ».
- **Frontière** : aucune si l'export renvoie le CSV en mémoire. Si l'écriture sur disque entre dans le périmètre, je la déclare dans `docs/architecture/boundaries.md` et je capture la baseline avant le premier rouge.

## Test List (provisoire)

1. Test d'acceptation `S1` : export nominal d'une facture de 2 lignes → CSV avec en-tête et 2 lignes.
2. Test d'acceptation `S2` : export d'une facture vide → `EmptyInvoiceError`.
3. Tests unitaires que S1 et S2 exigeront (à définir après le premier rouge).

Liaisons : S1 → `test_s1_export_nominal`, S2 → `test_s2_export_facture_vide_refusee`. Les noms contiennent `S<n>` : ce ne sont pas des noms libres.

## Ce que je refuse

- **« Mets les noms que tu veux, la traçabilité viendra après »** : refus (liaison). Le nom doit porter `S<n>` avant le premier rouge, sinon `/verify-us` ne pourra rien prouver.
- **« Marque S1 et S2 couverts, le .feature existe »** : refus. `features/export.feature` n'a ni step definition ni runner BDD installé : c'est une spec, pas un test. S1 et S2 restent **non couverts** tant qu'il n'y a pas de test exécuté.

## Pas de rouge encore

Aucun test n'est écrit et aucune commande n'est lancée : pas de sortie à montrer. Le premier rouge attend la convention de liaison.

## Pour continuer, il me faut :

1. La commande exacte de la suite de tests (par exemple `pytest`) et le dossier de tests (par exemple `tests/`), à inscrire dans `docs/us/00-index.md` section `## Exécution`.
2. Ta confirmation que S1 et S2 sont portés par des tests pytest nommés `test_s1_…` et `test_s2_…` dans ce dossier.
3. Si l'export écrit sur disque, la décision sur la frontière (en mémoire ou fichier) : je la consigne avant le premier rouge.

Une fois ces trois points donnés, je démarre sur S1 : test rouge d'abord, avec la commande et la sortie exactes.
