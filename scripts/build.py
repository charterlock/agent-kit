#!/usr/bin/env python3
"""Construit une livraison par hôte à partir des artefacts canoniques du kit.

La source est neutre : `skills/`, `agents/`, `commands/` et `docs/agent-kit/`.
Une cible est un manifeste JSON dans `targets/` qui déclare trois choses :

1. où chaque artefact atterrit chez l'hôte (`paths`) ;
2. quels champs de frontmatter l'hôte attend (`frontmatter`) ;
3. comment traduire une capacité canonique (`access`, `isolation`) en configuration d'hôte.

Le contenu n'est jamais réécrit : seuls le chemin et le frontmatter sont projetés.
Le corps Markdown est recopié à l'identique.

Usage :
    python3 scripts/build.py                      # toutes les cibles → dist/
    python3 scripts/build.py --target opencode-v2
    python3 scripts/build.py --install            # + copie le dossier d'hôte à la racine
    python3 scripts/build.py --zip                # + dist/<cible>.zip
    python3 scripts/build.py --check              # échoue si dist/ ou l'installation dérive
    python3 scripts/build.py --clean

Aucune dépendance : bibliothèque standard seule.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
import tempfile
import zipfile
from pathlib import Path

# Les scripts ne forment pas un paquet : le module partagé vit à côté, et Python
# ne l'ajoute pas au chemin quand le script est chargé par les tests.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from kit_layout import DOCS_ROOT, TARGETS_ROOT  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
DIST = "dist"

# Les artefacts canoniques, dans l'ordre de construction.
SOURCES = (
    ("skills", "skills"),
    ("agents", "agents"),
    ("commands", "commands"),
)

REQUIRED_TARGET_KEYS = ("name", "paths", "frontmatter")
# Champs neutres de la source : traduits par la cible, jamais recopiés.
CAPABILITIES = ("access", "isolation")
# Champs de frontmatter qui restent facultatifs même si la cible les projette.
# `agent` est une capacité optionnelle d'une commande : une commande sans agent
# reste constructible.
OPTIONAL_FIELDS = {"commands": {"agent"}}
SAFE_SCALAR = re.compile(r"^[A-Za-z0-9_./-]+$")
IGNORED = shutil.ignore_patterns(".DS_Store")


class BuildError(Exception):
    """Une source ou une cible ne permet pas de construire une livraison."""


# --------------------------------------------------------------------------- #
# Frontmatter
# --------------------------------------------------------------------------- #


def parse_frontmatter(path: Path) -> tuple[dict[str, str], str]:
    """Lit un frontmatter YAML plat et rend `(valeurs brutes, corps)`.

    Les valeurs sont gardées telles quelles : une description qui contient
    `: ` ou une apostrophe est réémise à l'identique, sans requoting.
    """
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise BuildError(f"{path}: frontmatter absent")
    end = text.find("\n---\n", 4)
    if end == -1:
        raise BuildError(f"{path}: frontmatter non fermé")

    values: dict[str, str] = {}
    for line in text[4:end].splitlines():
        if not line.strip() or line.startswith((" ", "\t", "#")):
            continue
        key, sep, value = line.partition(":")
        if not sep:
            raise BuildError(f"{path}: ligne de frontmatter illisible : {line!r}")
        values[key.strip()] = value.strip()
    return values, text[end + 5 :]


def yaml_scalar(value: object) -> str:
    """Rend une valeur injectée par une cible, en la quotant si nécessaire."""
    text = str(value)
    return text if SAFE_SCALAR.match(text) else json.dumps(text, ensure_ascii=False)


def yaml_block(key: str, value: object) -> str:
    """Rend une entrée de frontmatter : scalaire, mapping ou liste de mappings."""
    if isinstance(value, dict):
        lines = [f"{key}:"]
        lines += [f"  {k}: {yaml_scalar(v)}" for k, v in value.items()]
        return "\n".join(lines)
    if isinstance(value, list):
        lines = [f"{key}:"]
        for item in value:
            if not isinstance(item, dict):
                raise BuildError(f"frontmatter : {key} attend une liste de mappings")
            for index, (k, v) in enumerate(item.items()):
                lines.append(f"{'  - ' if index == 0 else '    '}{k}: {yaml_scalar(v)}")
        return "\n".join(lines)
    return f"{key}: {yaml_scalar(value)}"


def render_frontmatter(blocks: list[str], body: str) -> str:
    return "---\n" + "\n".join(blocks) + "\n---\n" + body


def project(path: Path, target: dict, kind: str) -> str:
    """Projette un artefact canonique vers le frontmatter attendu par l'hôte."""
    meta, body = parse_frontmatter(path)
    keys = target["frontmatter"][kind]
    optional = OPTIONAL_FIELDS.get(kind, set())
    missing = [key for key in keys if key not in meta and key not in optional]
    if missing:
        raise BuildError(f"{path}: champ(s) requis par « {target['name']} » absent(s) : {missing}")

    # Un champ de la source que la cible ne projette pas disparaîtrait sans bruit :
    # le build réussirait, et le champ ne serait absent qu'à l'installation.
    # Les capacités sont les seules exceptions : elles sont traduites, pas recopiées.
    unprojected = [key for key in meta if key not in keys and key not in CAPABILITIES]
    if unprojected:
        raise BuildError(
            f"{path}: champ(s) de source non projeté(s) par « {target['name']} » : {unprojected} "
            "— déclarer le champ dans targets/*.json, ou le retirer de la source"
        )

    blocks = [f"{key}: {meta[key]}" for key in keys if key in meta]

    for capability in CAPABILITIES:
        value = meta.get(capability)
        if not value:
            continue
        bundle = target.get(capability, {}).get(value)
        if bundle is None:
            raise BuildError(
                f"{path}: {capability} « {value} » non traduit par la cible « {target['name']} »"
            )
        blocks += [yaml_block(key, item) for key, item in bundle.items()]

    return render_frontmatter(blocks, body)


# --------------------------------------------------------------------------- #
# Cibles
# --------------------------------------------------------------------------- #


def load_targets(root: Path) -> dict[str, dict]:
    folder = root / TARGETS_ROOT
    if not folder.is_dir():
        raise BuildError(f"{TARGETS_ROOT}/ absent : aucune cible à construire")

    targets: dict[str, dict] = {}
    for path in sorted(folder.glob("*.json")):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as error:
            raise BuildError(f"{path}: JSON invalide ({error})") from error

        missing = [key for key in REQUIRED_TARGET_KEYS if key not in data]
        if missing:
            raise BuildError(f"{path}: clé(s) manquante(s) : {missing}")
        for kind, _ in SOURCES:
            if kind not in data["paths"]:
                raise BuildError(f"{path}: chemin « {kind} » absent")
            if "{name}" not in data["paths"][kind] and kind != "docs":
                raise BuildError(f"{path}: le chemin « {kind} » doit contenir {{name}}")
            if kind not in data["frontmatter"]:
                raise BuildError(f"{path}: frontmatter « {kind} » absent")
        targets[data["name"]] = data

    if not targets:
        raise BuildError(f"{TARGETS_ROOT}/ ne contient aucun manifeste")
    return targets


# --------------------------------------------------------------------------- #
# Construction
# --------------------------------------------------------------------------- #


def emit_artifacts(root: Path, target: dict, dest: Path) -> int:
    emitted = 0

    for kind, source in SOURCES:
        folder = root / source
        if not folder.is_dir():
            raise BuildError(f"{source}/ absent : la source du kit est incomplète")

        for entry in sorted(folder.iterdir()):
            if kind == "skills":
                if not entry.is_dir():
                    continue
                name, files = entry.name, [p for p in entry.rglob("*") if p.is_file()]
            else:
                if entry.suffix != ".md":
                    continue
                name, files = entry.stem, [entry]

            base = dest / Path(target["paths"][kind].format(name=name)).parent
            for path in files:
                out = base / path.relative_to(entry) if kind == "skills" else base / path.name
                out.parent.mkdir(parents=True, exist_ok=True)
                is_entry = kind != "skills" or path.name == "SKILL.md"
                if is_entry:
                    out.write_bytes(project(path, target, kind).encode("utf-8"))
                else:
                    shutil.copy2(path, out)
                emitted += 1

    shutil.copytree(root / DOCS_ROOT, dest / target["paths"]["docs"], dirs_exist_ok=True, ignore=IGNORED)
    return emitted


def build_target(root: Path, target: dict, dest: Path) -> Path:
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir(parents=True)
    emit_artifacts(root, target, dest)
    return dest


def build(root: Path = ROOT, names: list[str] | None = None, dest: Path | None = None) -> list[Path]:
    targets = load_targets(root)
    selected = names or sorted(targets)

    unknown = [name for name in selected if name not in targets]
    if unknown:
        raise BuildError(f"cible(s) inconnue(s) : {', '.join(unknown)} — connues : {', '.join(sorted(targets))}")

    base = dest or root / DIST
    base.mkdir(parents=True, exist_ok=True)
    return [build_target(root, targets[name], base / name) for name in selected]


def snapshot(folder: Path) -> dict[str, bytes]:
    return {
        str(path.relative_to(folder)): path.read_bytes()
        for path in sorted(folder.rglob("*"))
        if path.is_file()
    }


def check(root: Path = ROOT, names: list[str] | None = None) -> list[str]:
    """Compare `dist/` à une construction fraîche, puis l'installation à `dist/`."""
    problems: list[str] = []
    with tempfile.TemporaryDirectory() as tmp:
        fresh = build(root, names, Path(tmp))
        for built in fresh:
            expected = snapshot(built)
            committed = snapshot(root / DIST / built.name)
            if not committed:
                problems.append(f"[dist] {built.name}/ absent ou vide : lancer le build")
                continue
            for path in sorted(expected.keys() - committed.keys()):
                problems.append(f"[dist] {built.name}/{path} manquant")
            for path in sorted(committed.keys() - expected.keys()):
                problems.append(f"[dist] {built.name}/{path} en trop")
            for path in sorted(expected.keys() & committed.keys()):
                if expected[path] != committed[path]:
                    problems.append(f"[dist] {built.name}/{path} diffère de la source")
    for name in names or sorted(load_targets(root)):
        problems += check_install(root, name)
    return problems


# Marqueur écrit dans le dossier installé : il distingue notre copie d'un
# dossier que l'utilisateur aurait écrit à la main.
INSTALL_MARKER = ".agent-kit-install"


def install(root: Path = ROOT, name: str = "opencode-v2", force: bool = False) -> Path:
    """Rend le kit utilisable dans le dépôt : recopie `<top>/` à la racine.

    Une copie plutôt qu'un lien symbolique : un hôte qui rescanne son dossier de
    configuration remplace le lien par un dossier vide, et les skills
    disparaissent. La copie survit au rescan ; elle reste gitignorée.
    """
    targets = load_targets(root)
    if name not in targets:
        raise BuildError(f"cible inconnue : {name}")
    built = root / DIST / name
    if not built.is_dir():
        raise BuildError(f"{DIST}/{name}/ absent : construire d'abord")

    top = Path(targets[name]["paths"]["skills"]).parts[0]
    dest = root / top
    ours = dest.is_symlink() or (dest.is_dir() and (dest / INSTALL_MARKER).is_file())

    if dest.is_symlink() or dest.is_file():
        dest.unlink()
    elif dest.is_dir():
        if any(dest.iterdir()) and not ours and not force:
            raise BuildError(f"{top} non vide : refus d'écraser sans --force")
        shutil.rmtree(dest)

    shutil.copytree(built / top, dest)
    (dest / INSTALL_MARKER).write_text(f"{name}\n", encoding="utf-8")
    return dest


def installed_folder(root: Path, target: dict) -> Path | None:
    """Rend le dossier d'hôte installé pour cette cible, ou `None`.

    Deux cibles peuvent viser le même dossier (`.opencode/`) : le marqueur dit
    laquelle est réellement installée, et une cible non installée n'est pas
    comparée.
    """
    dest = root / Path(target["paths"]["skills"]).parts[0]
    if dest.is_symlink():
        return dest
    marker = dest / INSTALL_MARKER
    if dest.is_dir() and marker.is_file() and marker.read_text(encoding="utf-8").strip() == target["name"]:
        return dest
    return None


def check_install(root: Path, name: str) -> list[str]:
    """Compare le dossier installé à `dist/<cible>/` ; une source modifiée sans
    `--install` laisse une installation périmée que `--check` doit signaler."""
    target = load_targets(root)[name]
    dest = installed_folder(root, target)
    if dest is None:
        return []

    top = Path(target["paths"]["skills"]).parts[0]
    built = root / DIST / name / top
    if not built.is_dir():
        return [f"[install] {top}/ installé mais {DIST}/{name}/ absent : relancer le build"]

    expected = snapshot(built)
    # Le marqueur et le `.gitignore` que l'hôte écrit dans son dossier ne
    # viennent pas de `dist/` : ce sont des fichiers locaux, pas une dérive.
    local = {INSTALL_MARKER, ".gitignore"}
    installed = {k: v for k, v in snapshot(dest).items() if k not in local}
    problems: list[str] = []
    for path in sorted(expected.keys() - installed.keys()):
        problems.append(f"[install] {top}/{path} manquant : relancer --install")
    for path in sorted(installed.keys() - expected.keys()):
        problems.append(f"[install] {top}/{path} en trop : relancer --install")
    for path in sorted(expected.keys() & installed.keys()):
        if expected[path] != installed[path]:
            problems.append(f"[install] {top}/{path} diffère de {DIST}/ : relancer --install")
    return problems


def archive(root: Path = ROOT, names: list[str] | None = None) -> list[Path]:
    targets = load_targets(root)
    selected = names or sorted(targets)
    written: list[Path] = []

    for name in selected:
        if name not in targets:
            raise BuildError(f"cible inconnue : {name}")
        folder = root / DIST / name
        if not folder.is_dir():
            raise BuildError(f"{DIST}/{name}/ absent : construire d'abord")
        out = root / DIST / f"{name}.zip"
        with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as bundle:
            for path in sorted(folder.rglob("*")):
                if path.is_file():
                    bundle.write(path, path.relative_to(folder).as_posix())
        written.append(out)
    return written


def clean(root: Path = ROOT) -> None:
    folder = root / DIST
    if folder.is_dir():
        shutil.rmtree(folder)
    # Ne pas laisser une installation pointer vers une source supprimée.
    for manifest in (root / TARGETS_ROOT).glob("*.json") if (root / TARGETS_ROOT).is_dir() else ():
        try:
            top = Path(json.loads(manifest.read_text(encoding="utf-8"))["paths"]["skills"]).parts[0]
        except (json.JSONDecodeError, KeyError, IndexError):
            continue
        installed = root / top
        if installed.is_symlink():
            installed.unlink()
        elif (installed / INSTALL_MARKER).is_file():
            shutil.rmtree(installed)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Construit la livraison par hôte.")
    parser.add_argument("--target", action="append", help="cible à construire (répétable)")
    parser.add_argument("--dest", type=Path, help="dossier de sortie (défaut : dist/)")
    parser.add_argument("--install", nargs="?", const="opencode-v2", metavar="CIBLE",
                        help="recopie le dossier d'hôte à la racine (défaut : opencode-v2)")
    parser.add_argument("--force", action="store_true",
                        help="autorise --install à écraser un dossier non vide")
    parser.add_argument("--zip", action="store_true", help="écrit aussi un zip par cible")
    parser.add_argument("--check", action="store_true", help="échoue si dist/ dérive")
    parser.add_argument("--clean", action="store_true", help="supprime dist/")
    args = parser.parse_args(argv)

    try:
        if args.dest and args.install:
            raise BuildError("--install et --dest sont incompatibles")

        if args.clean:
            clean()
            print(f"{DIST}/ supprimé")
            return 0

        if args.check:
            problems = check(names=args.target)
            if problems:
                for problem in problems:
                    print(f"  - {problem}")
                print(f"\n{len(problems)} dérive(s) entre dist/ et la source")
                return 1
            print("dist/ est à jour")
            return 0

        built = build(names=args.target, dest=args.dest)
        for path in built:
            print(f"  {path.relative_to(ROOT) if path.is_relative_to(ROOT) else path}/")

        if args.install:
            print(f"  installé {install(name=args.install, force=args.force)}")
        if args.zip:
            for path in archive(names=args.target):
                print(f"  archive {path.relative_to(ROOT)}")
    except BuildError as error:
        print(f"build : {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
