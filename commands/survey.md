---
description: Analyse un code existant — dépôt, module ou service — et écrit un inventaire dans docs/architecture/survey.md : contextes candidats, sens des dépendances, points chauds, qualité d'exécution, chantiers. Ne modifie rien, n'exécute rien.
---

Périmètre : $ARGUMENTS

Si le périmètre ci-dessus est vide, demande **quoi** analyser et **pourquoi** — quel changement, quel coût, quelle reprise — puis arrête-toi. Un inventaire sans question est un dépotoir documentaire.

Tu produis un **constat situé**, pas une documentation exhaustive : ce qui coûte, pas ce qui existe.

## Skills à charger

| Question | Skill |
|---|---|
| Dans quel sens vont les dépendances, et où la frontière est violée | `clean-architecture` |
| Quels contextes candidats, et quelle relation entre eux | `ddd-strategic` |
| Que fait le système quand un appel ne répond pas | `resilience` |
| Quelles structures documenter, quels pilotes retenir | `architecture-practice` |
| Un point chaud est local : lisibilité, duplication, taille | `clean-code` |

Deux ou trois suffisent pour commencer. Ne pas charger `ddd-tactical` avant d'avoir une preuve de modèle métier dans le code.

## Étapes

1. **Délimiter.** Lister les racines lues et, explicitement, ce qui ne sera pas lu. Si le périmètre dépasse quelques modules, proposer un découpage et s'arrêter sur le premier.
2. **Lire avant de juger.** Dans cet ordre : structure des dossiers et manifestes de build ; sens des imports et des appels ; tests existants ; configuration des points d'intégration. Chaque constat porte un fichier et une ligne.
3. **Cartographier les contextes candidats.** Depuis la lecture seule, on propose — on ne confirme pas. La confirmation appartient à `domain-modeler`.
4. **Nommer les points chauds.** Pour chacun : le changement précis qui coûte cher, et la structure qui l'empêche. Un point chaud sans changement bloqué nommé est une préférence, pas un constat.
5. **Qualité d'exécution.** Points d'intégration sans timeout, absence de disjoncteur, files ou pools sans borne, travail synchrone dans le chemin critique (`resilience`).
6. **Choisir trois chantiers maximum**, ordonnés par coût d'inaction — pas par élégance.
7. **Écrire `docs/architecture/survey.md`.**
8. **Rendre le rapport** : fichiers lus, constats par sévérité, ce qui n'a pas été lu, ce qu'il faudrait mesurer, la prochaine étape.

## Gabarit du fichier

```text
# Survey — <périmètre>

**Question** : <le changement ou le coût qui motive l'analyse>
**Lu** : <N fichiers, racines>
**Non lu** : <dossiers écartés, et pourquoi>

## Contextes candidats
| Contexte candidat | Frontières observées | Preuve (fichier:ligne) | Confiance |

## Sens des dépendances
| Violation | Où | Ce que la Dependency Rule exigerait |

## Points chauds
| Point chaud | Changement bloqué | Pourquoi | Coût |

## Qualité d'exécution
| Point d'intégration | Mode de défaillance | Preuve | Manque |

## Chantiers proposés
1. <chantier> — <coût d'inaction>

## Prochaine étape
- Une frontière de contexte est en jeu → `domain-modeler` : le survey la propose, il ne la tranche pas.
- Le PO retient un chantier → `/backlog <chantier>` pour en faire des US.
- Le chantier touche du code sans tests → `tdd-pair`, mode legacy : caractérisation d'abord.
- Rien n'est retenu → s'arrêter : l'inventaire n'engage aucun travail.

## Conclusion
Une phrase : ce qui coûte, et ce que cet inventaire ne peut pas dire.

## Ce qu'il faudrait mesurer
| Mesure | Comment | Pourquoi elle manque ici |
```

## Règles

- Chaque constat porte un fichier et une ligne. Sans preuve, c'est une hypothèse, et ça s'écrit comme telle.
- Aucune frontière de contexte affirmée : le survey propose des candidats, `domain-modeler` tranche.
- Pas de diagramme complet, pas d'inventaire de tous les fichiers : un survey qui décrit tout ne dit rien.
- Ne pas conclure sur une métrique seule — taille du fichier, nombre d'imports, couverture. Nommer le symptôme et sa conséquence.
- Ne rien modifier, ne rien exécuter, ne rien installer. Tu n'as pas lancé les tests ni le système : ne prétends jamais avoir mesuré.
- Si un module est illisible au point de bloquer la lecture, le dire et s'arrêter là plutôt que deviner.
- Ne pas nommer un pattern d'architecture comme un fait : « ceci est un service », « ceci est un agrégat » sont des hypothèses tant qu'un invariant n'est pas montré.
- Termine par une conclusion d'une phrase. Sans elle, le survey est une liste de constats, pas un arbitrage.

---

**Provenance** : la Dependency Rule et les frontières de composants viennent de `clean-architecture` ; les contextes et leur relation de `ddd-strategic` ; les points d'intégration et les modes de défaillance de `resilience` ; les pilotes architecturaux et les scénarios de qualité de `architecture-practice`. Les pages sont dans ces skills, pas ici : ce fichier n'ajoute aucune règle qui ne soit déjà paginée là-bas.
