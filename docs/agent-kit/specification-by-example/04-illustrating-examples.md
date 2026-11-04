# Pattern 3 — Illustrer par des exemples (ch. 7)

## Pourquoi des exemples

Le langage naturel est ambigu et dépendant du contexte (p. 95). Les exigences écrites en prose seule ne donnent pas un contexte complet pour dev et test ; chacun interprète les concepts délicats différemment, et les petites différences s'accumulent jusqu'au rework.

> If the system works correctly for all the key examples, then it meets the specification that everyone agreed on. (p. 20)

Les exemples clés définissent ce que le logiciel doit faire. Ils sont à la fois la **cible** du développement et le **critère objectif** pour savoir si c'est fini.

## Les règles pour de bons exemples

**Avant tout** (p. 96-99) :

- **Pas de réponses oui/non** dans les exemples — un exemple qui dit « la feature marche » ne vérifie rien.
- **Éviter les classes d'équivalence abstraites** — « un client régulier » n'est pas un exemple ; « un client qui n'est pas VIP » non plus.
- **Demander une autre façon de vérifier** la fonctionnalité.
- **Ne pas inventer ses propres données** — prendre les données réelles des clients.
- **Obtenir les exemples de base directement des clients**, pas d'un analyste qui les réécrit.
- **Obtenir des exigences de performance précises** (le modèle QUPER pour qualifier la performance).
- **Utiliser une checklist** pour la discussion.
- **Construire un exemple de référence** qui sert d'étalon.

**Précis** (p. 99-100) : quand le concept sous-jacent n'est pas défini séparément, ou quand on peut spécifier un exemple concret — précisez.

**Complets** (p. 100-101) : expérimenter avec les données ; sur des infrastructures complexes/legacy, couvrir ce qui se passe autour.

**Réalistes** (p. 102-103) : sur les projets data-driven ou avec des clients entreprise, des données de synthèse hors-sol ne valident rien.

**Faciles à comprendre** (p. 105-106) : résister à la tentation d'explorer toutes les combinaisons ; chercher les **concepts implicites** — « cinq livres ou plus » cache le concept « minimum d'achat ».

## Les exigences non fonctionnelles

- La **performance** quand c'est une feature clé (p. 108) : la spécifier par des exemples mesurables.
- **Prototypes low-fi pour l'UI** plutôt que des descriptions textuelles d'interface (p. 109).
- Les **exigences à échelle mobile** (p. 110) et les **préoccupations transverses** (p. 111) : les traiter par des exemples dédiés, pas les noyer.
- Quand une exigence est **impossible à quantifier** (p. 112) : le dire, plutôt que d'inventer un chiffre.
