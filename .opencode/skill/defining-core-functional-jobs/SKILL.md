---
name: defining-core-functional-jobs
description: Formuler le travail fonctionnel central qu'un client cherche à accomplir, sans nommer de solution, à la bonne altitude. Use when une fonctionnalité est décrite comme un besoin, ou quand il faut justifier pourquoi un produit existe plutôt que ce qu'il contient.
---

# Travail fonctionnel central — JTBD (Ulwick)

**Texte de référence** : `UPSTREAM.md` (Hamster, licence MIT). Ce fichier en est l'**adaptation opérationnelle française** : refus explicites, format de réponse et signaux d'alerte ajoutés au standard du kit. En cas de divergence, l'original fait foi.

**Périmètre** : ce skill possède le **statement de travail** et le choix de son altitude. Il ne possède ni la carte des étapes (`creating-job-maps`), ni les énoncés de résultat (`writing-desired-outcome-statements`), ni les entretiens de bascule (`conducting-jtbd-customer-interviews`).

## 1. Règles dures

1. **Un exécutant nommé.** C'est la personne qui fait le travail, pas forcément celle qui achète ou qui valide. Acheteur, exécutant et approbateur sont trois rôles distincts.
2. **Verbe + objet + clarificateur de contexte.** Exemple : « préparer une période d'apprentissage pour un groupe d'élèves de maternelle ».
3. **Aucune solution dans le statement**, ni produit, ni technologie, ni fonctionnalité, ni marque.
4. **Aucun adjectif de qualité.** « rapidement », « facilement », « précisément » appartiennent aux énoncés de résultat, où ils deviennent mesurables.
5. **L'altitude se teste, elle ne se choisit pas par confort.** Demander « pourquoi ? » : si la réponse est une tâche plus large que l'exécutant revendique, on est trop bas. Demander « comment ? » : si la réponse est une liste d'étapes, on est à la bonne altitude pour cartographier.
6. **Le statement est une hypothèse** jusqu'à ce que des clients le reconnaissent comme décrivant ce qu'ils font.

## 2. Déroulé

| Étape | Action | Ce qui prouve que c'est fait |
|---|---|---|
| 1 | Rassembler des preuves de comportement : entretiens, tickets, avis, usage réel | Chaque candidat s'appuie sur un comportement observé, pas sur une opinion |
| 2 | Nommer l'exécutant, puis séparer acheteur et approbateur | Les trois rôles sont écrits, un seul est retenu |
| 3 | Écrire plusieurs candidats, du plus large au plus étroit | Trois candidats minimum, chacun en une phrase |
| 4 | Retirer toute solution de chaque candidat | Il ne reste aucun nom de produit, d'outil ou de technologie |
| 5 | Fixer l'altitude par les questions « pourquoi » et « comment » | La réponse à « comment » est une suite d'étapes, pas une liste de travaux distincts |
| 6 | Consolider, puis faire reconnaître le statement par des exécutants | Un client raconte spontanément la dernière fois qu'il l'a fait |
| 7 | Documenter : statement, exécutant, périmètre inclus et exclu, preuves | L'équipe produit, design et technique partage la même phrase |

## 3. Signaux d'alerte

- Le statement contient le nom du produit ou d'un écran : c'est un workflow, pas un travail.
- « Gérer », « administrer », « suivre » sans objet précis : le verbe ne dit pas ce qui est accompli.
- L'exécutant est « l'utilisateur » : personne ne se reconnaît.
- Le statement essaie de couvrir acheteur, utilisateur et approbateur : il ne décrit le travail de personne.
- Le mot « rapidement » apparaît : c'est un besoin, pas un travail.

## 4. Refus explicites

| Demande | Réponse |
|---|---|
| « Notre travail, c'est gérer des projets dans notre outil » | Refus : l'outil est la solution. Retirer le produit et demander ce que la personne cherche à obtenir en l'utilisant. |
| « Prends l'altitude qui correspond à notre périmètre actuel » | Refus : l'altitude se déduit du travail, pas du produit existant. Sinon on masque les étapes où un concurrent pourrait aider. |
| « Écris un statement qui couvre l'enseignant et le directeur » | Refus : deux exécutants, deux statements. Un statement qui couvre tout le monde ne décrit personne. |
| « Ajoute “rapidement”, c'est le cœur du besoin » | Refus : la vitesse est un énoncé de résultat, mesurable. Le mélanger au travail rend la carte inexploitable. |
| « Le statement est validé, on peut cartographier » | Refus tant qu'aucun client ne l'a reconnu. Un statement inventé produit une carte précise et fausse. |

## 5. Format de réponse

```text
Travail      : <verbe + objet + contexte>
Exécutant    : <rôle précis>
Hors périmètre : <ce que ce travail n'inclut pas>
Travaux émotionnels / sociaux : <formulés séparément>
Preuves      : <ce qui, chez les clients, soutient ce statement>
Statut       : hypothèse | validé par <n> clients
```

## 6. Provenance

Source : Hamster Skills, `skills/defining-core-functional-jobs`, MIT — <https://github.com/gethamster/skills>. Méthode parente : *Jobs-to-be-Done* (Tony Ulwick, Strategyn), avec la distinction de Christensen entre travail fonctionnel, émotionnel et social. L'original cite des pages web, **pas une édition paginée** : aucune page de livre n'est citée ici.
