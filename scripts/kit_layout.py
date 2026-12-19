"""Layout shared by `build.py` and `verify-kit.py`.

Both scripts read the same source in the same place. Two independent
definitions would eventually diverge, and the guard would then validate a
layout the build no longer produces.

No dependencies: constants only.
"""

SKILLS_ROOT = "skills"
AGENTS_ROOT = "agents"
COMMANDS_ROOT = "commands"
TARGETS_ROOT = "targets"

# Same path in the kit and on the host: skills cite `docs/agent-kit/…`
# relative to the project root, so no reference changes on installation.
DOCS_ROOT = "docs/agent-kit"
