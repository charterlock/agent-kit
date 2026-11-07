# Mesures manuelles 1 et 4 — protocole

Ces deux mesures demandent d'ouvrir OpenCode vous-même : un sous-agent ne voit ni le prompt système réel, ni ses propres jetons (l'outil `subagent` ne les rapporte pas), et le CLI `opencode` installé localement (1.18.29) n'a que des identifiants OpenAI et ne voit pas les sessions du TUI V2. Elles sont indépendantes l'une de l'autre et de la mesure 5, déjà faite. Comptez 15 minutes pour les deux et quelques centimes.

Avant de commencer, depuis la racine du dépôt :

```bash
python3 scripts/build.py && python3 scripts/build.py --check
```

**Modèle** : `anthropic/claude-haiku-5-5`, même variante de raisonnement partout. Notez-la.

## Mesure 1 — tokens réels à l'ouverture

**Question** : combien de tokens le kit ajoute-t-il avant tout travail, et combien coûtent `/route` et le premier tour de `tdd-pair` ? Les skills ne sont chargés qu'à l'appel de l'outil `skill` : seules leurs descriptions (~5,7 Ko) et la liste des agents et commandes sont dans le contexte d'ouverture. Estimation actuelle : ~1,7 k tokens, jamais mesurée.

### Préparer deux dossiers identiques sauf le kit

```bash
for d in kit-on kit-off; do
  mkdir -p /tmp/$d && git -C /tmp/$d init -q
  cp opencode.jsonc /tmp/$d/          # coupe les mêmes MCP globaux dans les deux
done
cp -R dist/opencode-v2/. /tmp/kit-on/  # le kit seulement dans kit-on
```

`opencode.jsonc` est copié dans les deux : sans cela, les MCP globaux gonfleraient les deux sessions de façon inégale et masqueraient l'écart.

### Relever, dans cet ordre, en **nouvelle session** à chaque dossier

| # | Dossier | Action | À relever |
|---|---|---|---|
| A | `kit-off` | `opencode` dans `/tmp/kit-off`, modèle Haiku, envoyer exactement `Réponds uniquement : ok` | tokens d'entrée du premier tour (et cache lu/écrit si affichés) |
| B | `kit-on` | même chose dans `/tmp/kit-on`, **même message** | idem |
| C | `kit-on` | même session, `/route J'ai une classe sans tests à modifier, par où commencer ?` | tokens du tour, **et** de combien le contexte grandit |
| D | `kit-on` | nouvelle session, choisir l'agent `tdd-pair` (Ctrl+X puis A), envoyer `Réponds uniquement : ok` | tokens d'entrée du premier tour |

- **Où lire les jetons** : l'indicateur de contexte ou de coût du TUI s'il existe (Ctrl+P pour chercher) ; sinon `opencode session export <id>` puis chercher les champs de jetons du premier message assistant. Je n'ai pas pu vérifier le format de l'export : **collez-le-moi tel quel** si le TUI n'affiche rien, je le lirai.
- Notez les trois valeurs si elles sont séparées (entrée, cache lu, cache écrit) plutôt qu'une somme : un cache chaud fausse l'écart.
- Ne rien envoyer d'autre avant le premier relevé : un second tour mélange le contexte du premier.

### Décision (celle du plan, `ROADMAP.md`)

Écart **B − A** à l'ouverture :

| Écart | Décision |
|---|---|
| ≤ 2,5 k tokens | garder le kit complet, profils de build toujours différés |
| > 5 k tokens | rouvrir les profils de build (axe 5, points 1-2) |
| entre les deux | à vous de trancher |

C et D sont des coûts absolus du kit : ils remplacent les estimations (`/route` ~1,9 k) mais ne déclenchent pas de décision.

## Mesure 4 — `subagent: true` et l'outil `question`

**Question** : un enfant lancé en arrière-plan par une commande `subagent: true` peut-il interroger l'utilisateur ? `/verify-us` s'arrête pour poser une question quand l'US ou la base manque ; si l'enfant ne peut pas, l'isoler dans un contexte propre le casserait.

### Préparer une commande jetable, hors du dépôt

```bash
mkdir -p /tmp/probe/.opencode/commands && git -C /tmp/probe init -q
cat > /tmp/probe/.opencode/commands/probe-enfant.md <<'EOF'
---
description: Sonde jetable — un enfant en arrière-plan peut-il interroger l'utilisateur ?
agent: general
model: anthropic/claude-haiku-5-5
subagent: true
---

Utilise l'outil `question` pour demander à l'utilisateur : « Quel est ton fruit préféré ? », avec deux options : pomme, poire. Puis écris uniquement : « Réponse reçue : <la réponse> ». Si l'outil `question` est absent ou si l'appel échoue, écris uniquement : « QUESTION IMPOSSIBLE : <la raison exacte, mot pour mot> ».
EOF
sed 's/^subagent: true/subagent: false/' /tmp/probe/.opencode/commands/probe-enfant.md > /tmp/probe/.opencode/commands/probe-courant.md
sed 's/^agent: general/agent: build/' /tmp/probe/.opencode/commands/probe-enfant.md > /tmp/probe/.opencode/commands/probe-enfant-primaire.md
```

Trois commandes : l'enfant avec l'agent `general`, le témoin dans la session courante (`subagent: false`), et l'enfant avec un agent primaire (`build`, que `subagent: true` force en enfant d'après la documentation).

### Lancer, dans `/tmp/probe`

`opencode`, puis dans l'ordre :

| # | Commande | À observer |
|---|---|---|
| 1 | `/probe-courant` | **Témoin.** Une boîte de question s'affiche-t-elle ? La réponse revient-elle ? Si non, la sonde est mal écrite : arrêter là. |
| 2 | `/probe-enfant` | La boîte de question apparaît-elle, et **où** (session parente, onglet de l'enfant, nulle part) ? Peut-on répondre ? Que reçoit le parent à la fin ? |
| 3 | `/probe-enfant-primaire` | Même observation. |

Notez, pour 2 et 3 : (a) la question est-elle posée, (b) la réponse arrive-t-elle à l'enfant, (c) le message final du parent, **mot pour mot** s'il contient `QUESTION IMPOSSIBLE`.

### Décision (celle du plan)

| Résultat | Suite |
|---|---|
| L'enfant peut interroger l'utilisateur et la réponse lui revient (2 ou 3) | implémenter le champ neutre traduit par cible (comme `access`) dans `build.py` et l'appliquer à `/verify-us` |
| L'enfant ne peut pas, ou la question reste sans réponse | laisser `/verify-us` dans la session courante, le noter dans `ROADMAP.md` |
| 2 et 3 diffèrent | dites-le : le champ neutre devra imposer un agent précis |

Un enfant qui pose la question **mais** dont le parent ne voit rien est un échec pour `/verify-us` : l'utilisateur ne saurait pas qu'il doit répondre.

## Rendre les résultats

Collez-moi, par mesure, le tableau rempli (A à D ; 1 à 3) et, si besoin, l'export de session. Je mets alors à jour `ROADMAP.md`, remplace les estimations de tokens de l'axe 5 par les mesures, et applique la décision qui en découle.
