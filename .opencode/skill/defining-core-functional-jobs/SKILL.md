---
name: defining-core-functional-jobs
description: Formuler le job fonctionnel central qu'un client cherche à accomplir — trois exécutants (utilisateur, support cycle de vie, acheteur), six types de besoins, refus du job trop étroit ou trop large, exclusion de l'émotion et des outcomes, distinction job/situation, format verbe + objet + contexte. Use when a feature is described as a need, when a job is defined from the product's point of view, when emotion or metrics are mixed into the job statement, or when the executor is vaguely "the user".
---

# Le job fonctionnel central — Tony Ulwick

Référence complète : `docs/agent-kit/jtbd/00-index.md` pour la carte, `docs/agent-kit/jtbd/01-needs-framework.md` pour les chapitres 1-2, `docs/agent-kit/jtbd/02-job-statement.md` pour le chapitre 4 et le vocabulaire.

**Périmètre** : ce skill possède **l'identification du job et sa formulation en un énoncé**. Il ne possède ni la job map et les énoncés d'outcome (`mapping-jobs`), ni le cadrage du résultat produit (`framing-outcomes`), ni les entretiens (`conducting-weekly-customer-interviews`), ni la segmentation ou l'algorithme d'opportunité (non digérés).

**Postulat de lecture** : les gens achètent des produits pour faire un job (p. 47). Le job est ce que le client cherche à accomplir — pas ce que le produit fait, pas la situation dans laquelle il se trouve.

## 1. Règles dures

1. **Trois exécutants à distinguer** : l'utilisateur (job fonctionnel), le support du cycle de vie (installation, maintenance, élimination), l'acheteur (métriques financières) (p. 84-86).
2. **Le job est ce que le client fait**, pas ce que le produit permet. « Faire bouillir de l'eau » est une étape ; « préparer une boisson chaude » est le job (p. 87).
3. **Pas trop étroit.** Un job défini au niveau du produit laisse un concurrent prendre le marché avec une solution qui fait tout le job (p. 87).
4. **Pas trop large.** Le test : l'entreprise peut-elle et veut-elle adresser ce job de bout en bout ? Sinon, il est trop large en pratique (p. 88).
5. **Point de vue du client.** « Tuer les mauvaises herbes » est le job vu par le fournisseur ; « empêcher les mauvaises herbes d'impacter le rendement » est celui de l'agriculteur (p. 88).
6. **Unidimensionnel et mutuellement exclusif.** Un énoncé, un job. Pas de « job story » qui entasse tout : elle rend l'insatisfaction inquantifiable (p. 88-89).
7. **Aucune émotion, aucun social** dans le job fonctionnel : ils se définissent séparément (p. 89).
8. **Aucun outcome** dans l'énoncé : « avec précision, sécurité et rapidité » sont des métriques, pas le job (p. 89).
9. **Un job n'est pas une situation.** « Avoir un trajet ennuyeux » est une situation ; « prendre le petit-déjeuner en allant au travail » est le job (p. 89-90).
10. **Format imposé** : verbe + objet du verbe + clarificateur de contexte (p. 90-91).

## 2. Les six types de besoins

| Type | Ce qu'il décrit | Skill |
|---|---|---|
| **Core functional job** | Le travail central, un seul énoncé | ce skill |
| **Desired outcomes** | Les métriques de succès, étape par étape | `mapping-jobs` |
| **Related jobs** | Les autres jobs fonctionnels faits en même temps | ce skill (identification) |
| **Emotional / social jobs** | Se sentir, être perçu | ce skill (identification) |
| **Consumption chain jobs** | Achat, installation, maintenance, élimination | ce skill (identification) |
| **Financial outcomes** | Les métriques de l'acheteur | ce skill (identification) |

Le job fonctionnel est l'ancre : tous les autres se définissent par rapport à lui (p. 53-54).

## 3. Arbre de décision

```
La phrase décrit-elle un produit, un écran ou une technologie ?
├─ oui ..................................... ce n'est pas un job : demander ce que le client accomplit
└─ non
   Décrit-elle une situation (« avoir un trajet long ») ?
   ├─ oui .................................. demander ce que le client choisit de faire (p. 89-90)
   └─ non
      Est-ce une étape du job (« faire bouillir de l'eau ») ?
      ├─ oui ............................... remonter au job entier (p. 87)
      └─ non
         L'entreprise peut-elle le traiter de bout en bout ?
         ├─ non ............................ trop large : resserrer (p. 88)
         └─ oui
            Contient-il une émotion, un adjectif de qualité ou un chiffre ?
            ├─ oui ......................... les sortir dans des énoncés séparés (p. 89)
            └─ non ......................... job valide : verbe + objet + contexte
```

## 4. Refus explicites

| Demande | Réponse |
|---|---|
| « Quel job avez-vous confié à ce produit ? » | Refus : question centrée produit, qui donne une étape. Demander plutôt « qu'essayez-vous d'accomplir, et comment ce produit s'y insère ? » (p. 87). |
| « Notre job, c'est faire bouillir de l'eau » | Refus : c'est une étape. Le job est « préparer une boisson chaude » (p. 87). |
| « Notre job, c'est tuer les mauvaises herbes » | Refus : point de vue du fournisseur. Le client veut « empêcher les mauvaises herbes d'impacter le rendement » (p. 88). |
| « Le job, c'est vaincre l'ennui » | Refus : c'est une situation. Quel job le client choisit-il de faire ? (p. 90) |
| « Reste éveillé et occupé pendant ton trajet » | Refus : le job est « rester éveillé pendant mon trajet » ; « occupé » est une solution (p. 89). |
| « Couper une planche en ligne droite, précisément et rapidement » | Refus : « précisément » et « rapidement » sont des outcomes, à formuler séparément (p. 89). |
| « Le job inclut aussi le sentiment d'être un bon parent » | Refus : c'est un job social, énoncé séparément (p. 89). |
| « L'exécutant, c'est l'utilisateur » | Refus : trois exécutants possibles. Nommer lequel, et en quoi il diffère de l'acheteur (p. 84-86). |
| « On couvre tout : de la recherche d'idée à l'élimination » | Refus : trop large. Vérifier que l'entreprise peut réellement le traiter de bout en bout (p. 88). |

## 5. Format de réponse

```text
Job statement : <verbe + objet + clarificateur de contexte>
Exécutant     : <utilisateur | support cycle de vie | acheteur>
Type          : fonctionnel | lié | émotionnel | social | consommation | financier
Jobs liés     : <ce qui est fait en même temps, séparément>
Hors job      : <émotions, outcomes, situations exclus, et où ils vont>
Preuves       : <ce qui, chez les clients, soutient cette formulation>
Statut        : hypothèse | validé par <n> clients
```

## 6. Signaux d'alerte

- L'énoncé commence par un nom : ce n'est probablement pas un job (p. 90).
- L'énoncé contient un adjectif de qualité : c'est un outcome (p. 89).
- L'énoncé décrit ce que fait le produit : c'est une étape ou une solution (p. 87).
- L'énoncé décrit une situation : demander ce que le client choisit de faire (p. 90).
- Plusieurs exécutants sont mélangés : deux jobs, deux énoncés (p. 84-86).
- Le job est si large que l'entreprise ne peut pas le traiter : il ne sert à rien (p. 88).
