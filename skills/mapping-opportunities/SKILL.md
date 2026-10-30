---
name: mapping-opportunities
description: Cartographier l'espace des opportunités en arbre — opportunité formulée en besoin, relations parent/enfant/frère, branches indépendantes, inventaire en trois questions, structure juste assez fine, anti-patterns (solution déguisée, perspective d'entreprise, empilement vertical). Use when a flat opportunity backlog cannot be prioritized, when opportunities overlap, when a need is too broad to act on, or when a feature request must be reframed as a need.
---

# L'espace des opportunités — Teresa Torres

Référence complète : `docs/agent-kit/continuous-discovery/00-index.md` pour la carte, `docs/agent-kit/continuous-discovery/05-opportunity-space.md` pour le chapitre 6.

**Périmètre** : ce skill possède **la structure de l'espace des opportunités** — formuler, découper, rattacher et vérifier les opportunités. Il ne possède ni le cadrage du résultat (`framing-outcomes`), ni la collecte des récits (`conducting-weekly-customer-interviews`), ni le choix de la branche à travailler (chapitre 7, non digéré), ni la génération de solutions (chapitre 8, non digéré), ni les tests d'hypothèses (chapitres 9-10, non digérés).

**Postulat de lecture** : une opportunité est un **besoin, une douleur ou un désir**, formulé dans les mots du client. L'arbre ne sert pas à tout résoudre : il sert à choisir les opportunités qui déplacent le résultat poursuivi (p. 112-113).

## 1. Règles dures

1. **Une opportunité est un besoin, pas une solution.** Le test : existe-t-il plus d'une façon de la résoudre ? Sinon, c'est une solution déguisée (p. 136-137).
2. **On la formule avec les mots du client**, pas avec le vocabulaire de l'entreprise. « Je veux plus de contenu intéressant », jamais « je veux m'abonner à plus de streaming » (p. 133-134).
3. **Elle est spécifique.** Un thème, un principe de design ou une émotion ne sont pas des opportunités (p. 136).
4. **Une seule branche par opportunité.** Si elle appartient à deux parents, elle est trop large : la découper par moment (p. 136).
5. **Les frères sont indépendants.** On doit pouvoir résoudre l'un sans l'autre ; si ce n'est pas le cas, la structure est incomplète (p. 123-124).
6. **Un enfant est un sous-ensemble de son parent.** « J'ai fini ma série » est une cause de « je ne trouve rien à regarder », pas un frère (p. 116-120).
7. **Un parent implicite peut être ajouté.** Il n'a pas besoin d'avoir été dit mot pour mot s'il est impliqué par ses enfants (p. 132).
8. **Trois « oui » pour entrer dans l'arbre** : c'est un besoin, il est vu chez plus d'un client, le résoudre peut déplacer le résultat (p. 127).
9. **La structure est provisoire.** Elle se construit, se défait et se reconstruit à chaque entretien (p. 110, 133).
10. **Juste assez de structure.** Assez claire pour voir l'ensemble, pas assez fine pour s'y noyer (p. 132-133).

## 2. Les trois relations

| Relation | Signification | Test |
|---|---|---|
| **Parent → enfant** | L'enfant est un sous-ensemble du parent | « Est-ce une des causes de… ? » |
| **Frères** | Similaires mais indépendants | « Peut-on résoudre l'un sans l'autre ? » |
| **Racine → branches** | Les branches sont des moments distincts de l'expérience | « Ces moments se recouvrent-ils ? » |

Une branche se lit de haut en bas : *ce résultat exige que ce besoin soit mieux servi ; ce besoin se décompose en ces sous-besoins indépendants.*

## 3. Arbre de décision — où placer cette opportunité ?

```
Est-elle formulée comme une solution (« je veux un bouton », « je veux passer les pubs ») ?
├─ oui ..................................... chercher le besoin derrière (p. 136-137)
└─ non
   Existe-t-il plus d'une façon de la résoudre ?
   ├─ non .................................. SOLUTION DÉGUISÉE : reformuler (p. 136-137)
   └─ oui
      Est-elle spécifique (un moment, un geste, un obstacle précis) ?
      ├─ non ............................... la découper par moment (p. 128, 136)
      └─ oui
         Appartient-elle à plusieurs branches ?
         ├─ oui ............................ trop large : découper par moment (p. 136)
         └─ non ............................ placer, puis vérifier parent et frères
```

## 4. Inventaire — les trois questions

Pour chaque opportunité issue d'un snapshot (p. 127-128) :

| # | Question | Si non |
|---|---|---|
| 1 | Est-ce un besoin, une douleur ou un désir — pas une solution ? | Reformuler |
| 2 | Est-ce vu chez plus d'un client ? | Garder de côté, ne pas structurer |
| 3 | Le résoudre peut-il déplacer le résultat ? | Écarter ou requalifier |

Puis : **une seule branche**, la plus précise. Si plusieurs branches sont plausibles, découper.

## 5. Structurer une branche

1. **Regrouper les similaires** (p. 130).
2. **Frères ?** Chercher leur parent ; l'ajouter s'il est implicite (p. 132).
3. **Doublons ?** Fusionner en une formulation plus large (p. 132).
4. **Répéter vers le haut** jusqu'à une opportunité de premier niveau, qui correspond à un moment de l'expérience (p. 132).
5. **Passer à la branche suivante.**

Les moments se trouvent dans l'experience map (chapitre 4) ou dans les récits dessinés (chapitre 5) : ce sont les nœuds qui reviennent d'un entretien à l'autre (p. 124-126).

## 6. Refus explicites

| Demande | Réponse |
|---|---|
| « Mets “je veux un tableau de bord” dans l'arbre » | Refus : c'est une solution. Quel besoin le tableau de bord servirait-il ? (p. 136-137) |
| « “L'interface est difficile à utiliser” : c'est une opportunité » | Refus : trop large. La découper par moment : chercher, saisir un titre, reprendre où on en était (p. 128). |
| « On garde une liste plate, c'est plus simple à prioriser » | Refus : une liste mélange des tailles et des formes, et ne dit pas ce qui est indépendant (p. 114-116). |
| « Cette opportunité appartient à deux branches, mets-la dans les deux » | Refus : elle est trop large. La découper par moment (p. 136). |
| « Ajoute ce parent, même si aucun client ne l'a dit » | Accepté **si** les enfants l'impliquent ; refusé si c'est une hypothèse de l'équipe (p. 132-134). |
| « “Je suis frustré” est une opportunité » | Refus : c'est un sentiment. Chercher la cause (p. 137). |
| « On fige l'arbre pour la revue trimestrielle » | Refus : la structure se reconstruit à chaque entretien (p. 110, 133). |
| « On met toutes les opportunités entendues dans l'arbre » | Refus : trois questions, et seulement les opportunités qui peuvent déplacer le résultat (p. 127). |

## 7. Format de réponse

```text
Résultat      : <l'outcome auquel l'arbre se rattache>
Branche       : <moment de l'expérience>
Opportunité   : <besoin, mots du client>
Parent        : <sous-ensemble de quoi, ou racine>
Frères        : <les opportunités indépendantes du même parent>
Preuves       : <combien d'entretiens, quels snapshots>
Décision      : entrer dans l'arbre | reformuler | découper | écarter
Raison        : <la question des trois qui a tranché>
```

## 8. Signaux d'alerte

- L'opportunité contient un nom de fonctionnalité ou d'écran : solution déguisée (p. 136-137).
- Une branche n'a qu'un enfant, qui n'a qu'un enfant : empilement vertical, doublon ou frère manquant (p. 136).
- Une opportunité a deux parents : elle est trop large (p. 136).
- Les opportunités sont formulées en jargon interne : perspective d'entreprise (p. 133-134).
- Une émotion est notée telle quelle : la cause n'a pas été cherchée (p. 137).
- L'arbre n'a pas bougé depuis deux semaines : il n'est plus alimenté par les entretiens.
- L'arbre est parfait mais personne ne l'utilise pour choisir : trop de structure (p. 132-133).
