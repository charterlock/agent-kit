#!/usr/bin/env python3
"""Build a per-host delivery from the kit's canonical artifacts.

The source is neutral: `skills/`, `agents/`, `commands/` and `docs/agent-kit/`.
A target is a JSON manifest in `targets/` that declares three things:

1. where each artifact lands on the host (`paths`);
2. which frontmatter fields the host expects (`frontmatter`);
3. how to translate a canonical capability (`access`, `isolation`) into host configuration.

Content is never rewritten: only the path and frontmatter are projected.
The Markdown body is copied verbatim.

Usage:
    python3 scripts/build.py                      # all targets → dist/
    python3 scripts/build.py --target opencode-v2
    python3 scripts/build.py --install            # also copy the host folder to the repository root
    python3 scripts/build.py --zip                # also produce dist/<target>.zip
    python3 scripts/build.py --check              # fail if dist/ or the install has drifted
    python3 scripts/build.py --clean

No dependencies: standard library only.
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

# The scripts are not a package: the shared module lives next to them, and
# Python does not add it to the path when the script is loaded by tests.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from kit_layout import DOCS_ROOT, TARGETS_ROOT  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
DIST = "dist"

# The canonical artifacts, in build order.
SOURCES = (
    ("skills", "skills"),
    ("agents", "agents"),
    ("commands", "commands"),
)

REQUIRED_TARGET_KEYS = ("name", "paths", "frontmatter")
# Neutral source fields: translated by the target, never copied as-is.
CAPABILITIES = ("access", "isolation")
# Frontmatter fields that remain optional even when the target projects them.
# `agent` is an optional capability of a command: a command without an agent
# remains buildable.
OPTIONAL_FIELDS = {"commands": {"agent"}}
SAFE_SCALAR = re.compile(r"^[A-Za-z0-9_./-]+$")
IGNORED = shutil.ignore_patterns(".DS_Store")


class BuildError(Exception):
    """A source or target cannot produce a delivery."""


# --------------------------------------------------------------------------- #
# Frontmatter
# --------------------------------------------------------------------------- #


def parse_frontmatter(path: Path) -> tuple[dict[str, str], str]:
    """Read a flat YAML frontmatter and return `(raw values, body)`.

    Values are kept as-is: a description containing `: ` or an apostrophe is
    re-emitted unchanged, without re-quoting.
    """
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise BuildError(f"{path}: missing frontmatter")
    end = text.find("\n---\n", 4)
    if end == -1:
        raise BuildError(f"{path}: unclosed frontmatter")

    values: dict[str, str] = {}
    for line in text[4:end].splitlines():
        if not line.strip() or line.startswith((" ", "\t", "#")):
            continue
        key, sep, value = line.partition(":")
        if not sep:
            raise BuildError(f"{path}: unreadable frontmatter line: {line!r}")
        values[key.strip()] = value.strip()
    return values, text[end + 5 :]


def yaml_scalar(value: object) -> str:
    """Render a value injected by a target, quoting it if needed."""
    text = str(value)
    return text if SAFE_SCALAR.match(text) else json.dumps(text, ensure_ascii=False)


def yaml_block(key: str, value: object) -> str:
    """Render a frontmatter entry: scalar, mapping, or list of mappings."""
    if isinstance(value, dict):
        lines = [f"{key}:"]
        lines += [f"  {k}: {yaml_scalar(v)}" for k, v in value.items()]
        return "\n".join(lines)
    if isinstance(value, list):
        lines = [f"{key}:"]
        for item in value:
            if not isinstance(item, dict):
                raise BuildError(f"frontmatter: {key} expects a list of mappings")
            for index, (k, v) in enumerate(item.items()):
                lines.append(f"{'  - ' if index == 0 else '    '}{k}: {yaml_scalar(v)}")
        return "\n".join(lines)
    return f"{key}: {yaml_scalar(value)}"


def render_frontmatter(blocks: list[str], body: str) -> str:
    return "---\n" + "\n".join(blocks) + "\n---\n" + body


def project(path: Path, target: dict, kind: str) -> str:
    """Project a canonical artifact to the frontmatter expected by the host."""
    meta, body = parse_frontmatter(path)
    keys = target["frontmatter"][kind]
    optional = OPTIONAL_FIELDS.get(kind, set())
    missing = [key for key in keys if key not in meta and key not in optional]
    if missing:
        raise BuildError(f"{path}: field(s) required by \"{target['name']}\" missing: {missing}")

    # A source field the target does not project would disappear silently:
    # the build would succeed, and the field would only be missing at install time.
    # Capabilities are the only exceptions: they are translated, not copied as-is.
    unprojected = [key for key in meta if key not in keys and key not in CAPABILITIES]
    if unprojected:
        raise BuildError(
            f"{path}: source field(s) not projected by \"{target['name']}\": {unprojected} "
            "— declare the field in targets/*.json, or remove it from the source"
        )

    blocks = [f"{key}: {meta[key]}" for key in keys if key in meta]

    for capability in CAPABILITIES:
        value = meta.get(capability)
        if not value:
            continue
        bundle = target.get(capability, {}).get(value)
        if bundle is None:
            raise BuildError(
                f"{path}: {capability} \"{value}\" not translated by target \"{target['name']}\""
            )
        blocks += [yaml_block(key, item) for key, item in bundle.items()]

    return render_frontmatter(blocks, body)


# --------------------------------------------------------------------------- #
# Targets
# --------------------------------------------------------------------------- #


def load_targets(root: Path) -> dict[str, dict]:
    folder = root / TARGETS_ROOT
    if not folder.is_dir():
        raise BuildError(f"{TARGETS_ROOT}/ missing: no target to build")

    targets: dict[str, dict] = {}
    for path in sorted(folder.glob("*.json")):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as error:
            raise BuildError(f"{path}: invalid JSON ({error})") from error

        missing = [key for key in REQUIRED_TARGET_KEYS if key not in data]
        if missing:
            raise BuildError(f"{path}: missing key(s): {missing}")
        for kind, _ in SOURCES:
            if kind not in data["paths"]:
                raise BuildError(f"{path}: path \"{kind}\" missing")
            if "{name}" not in data["paths"][kind] and kind != "docs":
                raise BuildError(f"{path}: path \"{kind}\" must contain {{name}}")
            if kind not in data["frontmatter"]:
                raise BuildError(f"{path}: frontmatter \"{kind}\" missing")
        targets[data["name"]] = data

    if not targets:
        raise BuildError(f"{TARGETS_ROOT}/ contains no manifest")
    return targets


# --------------------------------------------------------------------------- #
# Build
# --------------------------------------------------------------------------- #


def emit_artifacts(root: Path, target: dict, dest: Path) -> int:
    emitted = 0

    for kind, source in SOURCES:
        folder = root / source
        if not folder.is_dir():
            raise BuildError(f"{source}/ missing: the kit source is incomplete")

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


def copy_graph_check(root: Path, dest: Path) -> None:
    """Ship the graph checker beside the docs so a built target can validate graphs."""
    source = root / "scripts" / "graph_check.py"
    if not source.is_file():
        return
    out = dest / "scripts" / "graph_check.py"
    out.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, out)


def build_target(root: Path, target: dict, dest: Path) -> Path:
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir(parents=True)
    emit_artifacts(root, target, dest)
    copy_graph_check(root, dest)
    return dest


def build(root: Path = ROOT, names: list[str] | None = None, dest: Path | None = None) -> list[Path]:
    targets = load_targets(root)
    selected = names or sorted(targets)

    unknown = [name for name in selected if name not in targets]
    if unknown:
        raise BuildError(f"unknown target(s): {', '.join(unknown)} — known: {', '.join(sorted(targets))}")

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
    """Compare `dist/` to a fresh build, then the install to `dist/`."""
    problems: list[str] = []
    with tempfile.TemporaryDirectory() as tmp:
        fresh = build(root, names, Path(tmp))
        for built in fresh:
            expected = snapshot(built)
            committed = snapshot(root / DIST / built.name)
            if not committed:
                problems.append(f"[dist] {built.name}/ missing or empty: run the build")
                continue
            for path in sorted(expected.keys() - committed.keys()):
                problems.append(f"[dist] {built.name}/{path} missing")
            for path in sorted(committed.keys() - expected.keys()):
                problems.append(f"[dist] {built.name}/{path} unexpected")
            for path in sorted(expected.keys() & committed.keys()):
                if expected[path] != committed[path]:
                    problems.append(f"[dist] {built.name}/{path} differs from source")
    for name in names or sorted(load_targets(root)):
        problems += check_install(root, name)
    return problems


# Marker written into the installed folder: it distinguishes our copy from a
# folder the user would have written by hand.
INSTALL_MARKER = ".agent-kit-install"


def install(root: Path = ROOT, name: str = "opencode-v2", force: bool = False) -> Path:
    """Make the kit usable in the repository: copy `<top>/` to the root.

    A copy rather than a symlink: a host that rescans its configuration folder
    replaces the link with an empty folder, and the skills disappear. The copy
    survives a rescan; it remains gitignored.
    """
    targets = load_targets(root)
    if name not in targets:
        raise BuildError(f"unknown target: {name}")
    built = root / DIST / name
    if not built.is_dir():
        raise BuildError(f"{DIST}/{name}/ missing: build first")

    top = Path(targets[name]["paths"]["skills"]).parts[0]
    dest = root / top
    ours = dest.is_symlink() or (dest.is_dir() and (dest / INSTALL_MARKER).is_file())

    if dest.is_symlink() or dest.is_file():
        dest.unlink()
    elif dest.is_dir():
        if any(dest.iterdir()) and not ours and not force:
            raise BuildError(f"{top} is not empty: refusing to overwrite without --force")
        shutil.rmtree(dest)

    shutil.copytree(built / top, dest)
    (dest / INSTALL_MARKER).write_text(f"{name}\n", encoding="utf-8")
    return dest


def installed_folder(root: Path, target: dict) -> Path | None:
    """Return the installed host folder for this target, or `None`.

    Two targets may point to the same folder (`.opencode/`): the marker says
    which one is actually installed, and an uninstalled target is not compared.
    """
    dest = root / Path(target["paths"]["skills"]).parts[0]
    if dest.is_symlink():
        return dest
    marker = dest / INSTALL_MARKER
    if dest.is_dir() and marker.is_file() and marker.read_text(encoding="utf-8").strip() == target["name"]:
        return dest
    return None


def check_install(root: Path, name: str) -> list[str]:
    """Compare the installed folder to `dist/<target>/`; a source modified without
    `--install` leaves a stale install that `--check` must report."""
    target = load_targets(root)[name]
    dest = installed_folder(root, target)
    if dest is None:
        return []

    top = Path(target["paths"]["skills"]).parts[0]
    built = root / DIST / name / top
    if not built.is_dir():
        return [f"[install] {top}/ installed but {DIST}/{name}/ missing: rebuild"]

    expected = snapshot(built)
    # The marker and the `.gitignore` that the host writes into its folder do
    # not come from `dist/`: they are local files, not drift.
    local = {INSTALL_MARKER, ".gitignore"}
    installed = {k: v for k, v in snapshot(dest).items() if k not in local}
    problems: list[str] = []
    for path in sorted(expected.keys() - installed.keys()):
        problems.append(f"[install] {top}/{path} missing: rerun --install")
    for path in sorted(installed.keys() - expected.keys()):
        problems.append(f"[install] {top}/{path} unexpected: rerun --install")
    for path in sorted(expected.keys() & installed.keys()):
        if expected[path] != installed[path]:
            problems.append(f"[install] {top}/{path} differs from {DIST}/: rerun --install")
    return problems


def archive(root: Path = ROOT, names: list[str] | None = None) -> list[Path]:
    targets = load_targets(root)
    selected = names or sorted(targets)
    written: list[Path] = []

    for name in selected:
        if name not in targets:
            raise BuildError(f"unknown target: {name}")
        folder = root / DIST / name
        if not folder.is_dir():
            raise BuildError(f"{DIST}/{name}/ missing: build first")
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
    # Do not leave an installation pointing to a removed source.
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
    parser = argparse.ArgumentParser(description="Build the per-host delivery.")
    parser.add_argument("--target", action="append", help="target to build (repeatable)")
    parser.add_argument("--dest", type=Path, help="output folder (default: dist/)")
    parser.add_argument("--install", nargs="?", const="opencode-v2", metavar="TARGET",
                        help="copy the host folder to the root (default: opencode-v2)")
    parser.add_argument("--force", action="store_true",
                        help="allow --install to overwrite a non-empty folder")
    parser.add_argument("--zip", action="store_true", help="also write one zip per target")
    parser.add_argument("--check", action="store_true", help="fail if dist/ has drifted")
    parser.add_argument("--clean", action="store_true", help="remove dist/")
    args = parser.parse_args(argv)

    try:
        if args.dest and args.install:
            raise BuildError("--install and --dest are incompatible")

        if args.clean:
            clean()
            print(f"{DIST}/ removed")
            return 0

        if args.check:
            problems = check(names=args.target)
            if problems:
                for problem in problems:
                    print(f"  - {problem}")
                print(f"\n{len(problems)} drift(s) between dist/ and the source")
                return 1
            print("dist/ is up to date")
            return 0

        built = build(names=args.target, dest=args.dest)
        for path in built:
            print(f"  {path.relative_to(ROOT) if path.is_relative_to(ROOT) else path}/")

        if args.install:
            print(f"  installed {install(name=args.install, force=args.force)}")
        if args.zip:
            for path in archive(names=args.target):
                print(f"  archive {path.relative_to(ROOT)}")
    except BuildError as error:
        print(f"build : {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
