"""Arborescence partagée par `build.py` et `verify-kit.py`.

Les deux scripts lisent la même source au même endroit. Deux définitions
indépendantes finiraient par diverger, et le garde-fou validerait alors une
arborescence que le build ne produit plus.

Aucune dépendance : des constantes, rien d'autre.
"""

SKILLS_ROOT = "skills"
AGENTS_ROOT = "agents"
COMMANDS_ROOT = "commands"
TARGETS_ROOT = "targets"

# Chemin identique dans le kit et chez l'hôte : les skills citent `docs/agent-kit/…`
# relativement à la racine du projet, donc aucune référence ne change à l'installation.
DOCS_ROOT = "docs/agent-kit"
