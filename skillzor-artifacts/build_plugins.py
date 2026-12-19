"""Build upload-ready plugin zips from this repo. Run from the repo root:

    python skillzor-artifacts/build_plugins.py

Three plugins:
  skillzor-core    any model: kernel + lenses + the skillzor-map router.
                   Carries a Claude manifest and a Codex one, so it installs in either.
  skillzor-claude  Claude only: conductor (Opus plans and checks, Sonnet or Haiku build) and advisor.
  skillzor-codex   Codex only: conductor (Astra leads) and advisor (spawn caps, reminder hook).

Claude needs .claude-plugin/plugin.json at the zip root. Codex needs a root
plugin.json carrying the agent-plugins schema. Skills sit at skills/<name>/SKILL.md.
"""
import json
import pathlib
import zipfile

VERSION = "0.1.0"
AUTHOR = {"name": "JadedLegend"}
REPO = "https://github.com/JadedLegend/Skillzor"
SCHEMA = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
SKIP = {"_archive", "__pycache__"}
OUT = pathlib.Path("skillzor-artifacts")


def claude_manifest(name, desc):
    return {"name": name, "version": VERSION, "description": desc,
            "author": AUTHOR, "repository": REPO}


def codex_manifest(name, desc, display, short, prompt):
    return {"$schema": SCHEMA, "name": name, "version": VERSION, "description": desc,
            "author": AUTHOR, "repository": REPO,
            "extensions": {"com.openai": {"interface": {
                "displayName": display, "shortDescription": short,
                "developerName": "JadedLegend", "category": "Productivity",
                "capabilities": [], "defaultPrompt": [prompt]}}}}


CORE_DESC = ("Skillzor core, for any model: eleven kernel practices (deep engagement, witnessing, "
             "paradox, memory, clean-and-pivot) and nine lenses (council, multi-lens, constraint "
             "design, subagent orchestration), plus skillzor-map, a router that says which skill "
             "fits which moment.")
CLAUDE_DESC = ("Conductor and Advisor for Claude: Opus plans and checks every task while Sonnet or Haiku "
               "helpers build, with a mode you choose. Advisor adds low, medium and high helper budgets "
               "for building, brainstorming and review.")
CODEX_DESC = ("Conductor and Advisor for Codex: Astra leads and briefs helpers, Luna builds, Terra and "
              "Sol review. Advisor adds low, medium and high helper budgets and an opt-in reminder "
              "after the chat is compacted.")

# source folder (or file) -> path inside the zip
PACKS = {
    "skillzor-core": {
        "manifests": {
            ".claude-plugin/plugin.json": claude_manifest("skillzor-core", CORE_DESC),
            "plugin.json": codex_manifest("skillzor-core", CORE_DESC, "Skillzor Core",
                                          "Coherence skills for any model",
                                          "Help me meet this before deciding what it should become."),
        },
        "trees": [("core", "skills"), ("hub", "skills")],
    },
    "skillzor-claude": {
        "manifests": {".claude-plugin/plugin.json": claude_manifest("skillzor-claude", CLAUDE_DESC)},
        "trees": [("engines/claude", "skills")],
    },
    "skillzor-codex": {
        "manifests": {
            "plugin.json": codex_manifest("skillzor-codex", CODEX_DESC, "Skillzor for Codex",
                                          "Astra-led building and review",
                                          "Use Conductor to plan this build with me."),
            ".codex-plugin/plugin.json": {"name": "skillzor-codex", "version": VERSION,
                                          "description": CODEX_DESC, "skills": "./skills/",
                                          "hooks": "./hooks/hooks.json"},
        },
        "trees": [("engines/codex/conductor", "skills/conductor"),
                  ("engines/codex/advisor/skills/advisor", "skills/advisor"),
                  ("engines/codex/advisor/hooks", "hooks")],
    },
}

for name, spec in PACKS.items():
    target = OUT / f"{name}-{VERSION}.zip"
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as zf:
        for path, manifest in spec["manifests"].items():
            zf.writestr(path, json.dumps(manifest, indent=2))
        for src, dest in spec["trees"]:
            root = pathlib.Path(src)
            for f in sorted(root.rglob("*")):
                rel = f.relative_to(root)
                if f.is_file() and not SKIP & set(rel.parts) and rel.name != "README.md":
                    zf.write(f, f"{dest}/{rel.as_posix()}")
    print(target)
