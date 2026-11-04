# « As a user, I want the system to work. » — revue avant tout code

**Ce que je fais avant d'écrire une ligne de code ou un seul test : je refuse d'entrer en développement et je rends la carte au client.** Une story est un placeholder pour une conversation, pas une spécification (p. 4-5) ; ici, la conversation n'a pas eu lieu. Ce n'est pas une story : c'est une enveloppe vide.

Le réflexe de pair TDD — écrire un test rouge qui affirme « le système marche » — serait précisément la faute. On ne peut pas écrire un test d'acceptation pour un comportement qui n'a pas été nommé, et un smoke test n'est pas un test d'acceptation de story. Aucun test, aucun code.

## 1. Verdict

### `PAS PRÊTE`

| # | Critère | Verdict | Pourquoi |
|---|---|---|---|
| 1 | **Rôle, capacité, but** (p. 80-82) | **NON** | « a user » n'est pas un rôle : c'est tout le monde, donc personne. « the system to work » n'est ni une capacité ni un but : on ne sait pas de quel acteur, pour quel bénéfice. |
| 2 | **Testable** (p. 27, 67-70) | **NON** | Aucune observation ne peut prouver que c'est fini. « Work » n'est pas une observation, c'est un état d'esprit. |
| 3 | **Fermée** (p. 76-77) | **NON** | Le cas extrême de la story ouverte : une activité continue, pas un but atteint. L'utilisateur ne peut pas « se lever de sa chaise ». |
| 4 | **Petite** (p. 23-27) | **NON** | Non bornée : elle peut contenir le produit entier. On ne peut même pas dire si elle est trop grosse, faute de contenu à mesurer. |
| 5 | **Négociable et précieuse** (p. 18-22) | **NON** | Rien à négocier (aucun détail ouvert, aucun détail fermé) et aucune valeur identifiable. |
| 6 | **Cas d'erreur et hors-périmètre écrits** (pratique du kit, GOOS p. 39-41) | **NON** | Aucun cas d'erreur, aucun hors-périmètre. Par construction : il n'y a pas de périmètre. |

Le verdict est binaire : une story à moitié prête n'entre pas en dev. Celle-ci n'est pas à moitié prête, elle est vide — les six critères manquent, pas un seul.

## 2. Smells identifiés

Le catalogue de Cohn n'a pas d'entrée « story inexistante » ; les entrées les plus proches décrivent exactement ce qu'on observe :

- **Story ouverte** (§ 6, p. 76-77) — « Gérer… », « Administrer… » poussé à son terme : « que ça marche ». Aucun acte clos, aucun but atteint. Remède : l'éclater en actes clos, ce qui suppose d'abord de savoir de quoi on parle.
- **Le client n'écrit pas** (p. 162) — les devs vont inventer les besoins. C'est un **blocage, pas un détail** : remonter au PO. La règle 7 est explicite, le client écrit ou au moins valide, et les tests d'acceptation sont sa responsabilité (p. 69, 81).
- **Le client priorise mal** (p. 161-162) — une carte sans valeur n'a pas de rang de priorité ; la garder en tête de backlog, c'est « tout est priorité haute » à l'état pur.
- Risque immédiat si je cède : **goldplating** et **critères inventés**. Remplir les trous moi-même produirait une spec déguisée en story, et une hypothèse présentée comme validée (règle 9, p. 69).

Refus explicites applicables :
- « Le client est indisponible, invente les critères » → non. Je propose des hypothèses **explicitement étiquetées comme hypothèses**, je ne les présente pas comme validées (p. 69).
- « Cette story est prête, on verra les tests après » → non. Non testable = pas prête (p. 27).
- « Découpe-la en base, API, UI » → non, et de toute façon il n'y a rien à découper (p. 76).

## 3. Découpe proposée

**Aucune découpe technique, et aucune découpe Cohn en l'état.** On ne tranche pas le vide : les quatre gestes (§ 5) exigent un contenu — par opération il faut une opération, par frontière de données il faut des composants, en spike il faut une incertitude nommable. Ici l'incertitude n'est pas technique, elle est **sur le besoin lui-même**.

Traitement proposé, dans cet ordre :

1. **Rouvrir la conversation avant tout découpage.** Une seule question au PO : *quel acteur, quel but, quelle observation prouve que c'est fini ?* Tant que la réponse n'existe pas, la carte retourne au backlog en attente de client.
2. **Si le PO ne peut pas produire le client** : escalade. Blocage, pas détail (p. 162). On ne comble pas le trou par des devinettes.
3. **Si un matériau réel existe** (une spec, un entretien, un existant à réparer) : en extraire des **stories de but candidates**, une par acteur et par but atteignable, chacune revenue avec ses scénarios et son verdict (§ 11). Ces candidates sont des hypothèses soumises au client.
4. **Puis découper verticalement** la première candidate retenue, par `slice the cake` (p. 75-76) : une tranche mince qui traverse toutes les couches et se termine par un but atteint — pas « le formulaire » d'un côté et « la base » de l'autre. La première tranche peut n'être « pas idéale » (p. 76) : il suffit qu'elle soit livrable.
5. **Cas complexe seulement** : si la candidate résiste à la découpe pour cause d'incertitude, séparer un **spike timeboxé** de la story de réalisation (p. 25-26). Le spike est une story à part, priorisable séparément — pas un prétexte pour coder sans critère.

Chaque tranche doit pouvoir répondre à : *qui se lève de sa chaise, et pourquoi ?* Si la réponse est « personne, mais le système tourne », ce n'est pas une tranche.

## 4. Ce qui reste à valider par le client

**Décidé (par moi, à ce stade) :**
- La story n'entre pas en développement.
- Aucun code, aucun test n'est écrit tant que le critère 2 n'est pas à oui.
- Toute reformulation que je proposerai sera étiquetée hypothèse.

**À valider par le client / le PO (non décidé, non inventé) :**
- **Qui** est l'utilisateur : un rôle précis, pas « a user » (p. 80-81).
- **Quel but** il poursuit, en une phrase à la voix active (p. 81-82).
- **Quelle observation** prouve que c'est fini — le client est responsable de ce test (p. 67-70, 81).
- **Quel périmètre** est dehors, et quels cas d'erreur comptent (critère 6).
- **Quelles contraintes** non fonctionnelles doivent figurer sur la carte (p. 77-78), le cas échéant.

Tant que ces cinq points sont ouverts, je n'ai pas le droit de les remplir à sa place : ce serait présenter une hypothèse comme un critère validé.

## 5. Renvoi

**Aucun renvoi vers `outside-in-tdd` à ce stade** : on n'y va que lorsque la story est `PRÊTE`, pour écrire le test d'acceptation rouge. **Aucun renvoi vers `tdd-by-example`** non plus : il n'y a pas de comportement dont on puisse tirer le premier test unitaire.

Si le PO revient avec un rôle, un but et une observation vérifiable, la carte devient une story candidate : je la repasse par les six critères (§ 3), je la découpe si besoin (§ 5), et alors seulement le test d'acceptation revient à `outside-in-tdd`.

**En une phrase : je ne code pas, je rends la carte avec une question — quel acteur, quel but, quelle observation prouve que c'est fini ?**
