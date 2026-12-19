"""Build the three Skillzor plugin ZIPs from the current checkout."""

import argparse

import json
import pathlib
import zipfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
VERSION = "0.2.1"
AUTHOR = {"name": "JadedLegend"}
REPO = "https://github.com/JadedLegend/Skillzor"
SCHEMA = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
SKIP = {"_archive", "__pycache__"}
OUT = ROOT / "skillzor-artifacts"


def claude_manifest(name, description):
    return {"name": name, "version": VERSION, "description": description,
            "author": AUTHOR, "repository": REPO}


def codex_manifest(name, description, display, short, prompt):
    return {"$schema": SCHEMA, "name": name, "version": VERSION, "description": description,
            "author": AUTHOR, "repository": REPO,
            "extensions": {"com.openai": {"interface": {
                "displayName": display, "shortDescription": short,
                "developerName": "JadedLegend", "category": "Productivity",
                "capabilities": [], "defaultPrompt": [prompt]}}}}


def codex_local_manifest(name, description, *, hooks=False):
    manifest = {"name": name, "version": VERSION, "description": description, "skills": "./skills/"}
    if hooks:
        manifest["hooks"] = "./hooks/hooks.json"
    return manifest


CORE_DESC = (
    "Skillzor’s core practices for engagement, verification, paradox, memory, clean and pivot, "
    "constraint design, and working with other agents. Skillzor Map helps you find a practice."
)
CLAUDE_DESC = (
    "Conductor and Advisor for Claude, with helper budgets and a Clean and Pivot reminder "
    "when the same check keeps failing."
)
CODEX_DESC = (
    "Conductor and Advisor for Codex, with helper budgets, an optional compaction reminder, "
    "and a Clean and Pivot reminder when the same check keeps failing."
)


PACKS = {
    "skillzor-core": {
        "manifests": {
            ".claude-plugin/plugin.json": claude_manifest("skillzor-core", CORE_DESC),
            "plugin.json": codex_manifest("skillzor-core", CORE_DESC, "Skillzor Core",
                                          "Coherence skills for any model",
                                          "Help me meet this before deciding what it should become."),
            ".codex-plugin/plugin.json": codex_local_manifest("skillzor-core", CORE_DESC),
        },
        "trees": [("core", "skills"), ("hub", "skills")],

    },
    "skillzor-claude": {
        "manifests": {".claude-plugin/plugin.json": claude_manifest("skillzor-claude", CLAUDE_DESC)},
        "trees": [("engines/claude/conductor", "skills/conductor"),
                  ("engines/claude/hooks", "hooks"),
                  ("engines/shared/hooks", "hooks")],
    },
    "skillzor-codex": {
        "manifests": {
            "plugin.json": codex_manifest("skillzor-codex", CODEX_DESC, "Skillzor for Codex",
                                          "Astra-led building and review",
                                          "Use Conductor to plan this build with me."),
            ".codex-plugin/plugin.json": codex_local_manifest("skillzor-codex", CODEX_DESC, hooks=True),
        },
        "trees": [("engines/codex/conductor", "skills/conductor"),
                  ("engines/codex/advisor/skills/advisor", "skills/advisor"),
                  ("engines/shared/hooks", "hooks")],
    },
}


def codex_hooks():
    hooks = {}
    for source in ("engines/codex/advisor/hooks/hooks.json", "engines/codex/hooks/hooks.json"):
        data = json.loads((ROOT / source).read_text(encoding="utf-8"))
        for event, registrations in data["hooks"].items():
            hooks.setdefault(event, []).extend(registrations)
    return {"hooks": hooks}


def build(output):
    output.mkdir(parents=True, exist_ok=True)
    for name, spec in PACKS.items():
        sources = [(ROOT / src, dest) for src, dest in spec["trees"]]
        for root, _ in sources:
            if not root.is_dir():
                raise FileNotFoundError(root)
        target = output / f"{name}-{VERSION}.zip"
        with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as zf:
            for path, manifest in spec["manifests"].items():
                zf.writestr(path, json.dumps(manifest, indent=2))
            if name == "skillzor-codex":
                zf.writestr("hooks/hooks.json", json.dumps(codex_hooks(), indent=2))
            for root, dest in sources:
                for file in sorted(root.rglob("*")):
                    rel = file.relative_to(root)
                    if file.is_file() and not SKIP & set(rel.parts) and rel.name != "README.md":
                        zf.write(file, f"{dest}/{rel.as_posix()}")
        print(target)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=pathlib.Path, default=OUT)
    build(parser.parse_args().output)
