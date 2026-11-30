"""Build upload-ready Claude plugin zips from this repo.

Each zip has .claude-plugin/plugin.json at its root and skills/<name>/SKILL.md
beneath it, which is what the Claude plugin uploader requires.
Run from the repo root:  python skillzor-artifacts/build_plugins.py
"""
import json
import pathlib
import zipfile

AUTHOR = {"name": "JadedLegend"}
REPO = "https://github.com/JadedLegend/Skillzor"
PACKS = {
    # plugin name: (version, description, [source folders])
    "skillzor-core": ("0.1.0",
        "Skillzor core: the model-agnostic skills in one plugin. Eleven kernel practices (deep engagement, witnessing, paradox, memory, clean-and-pivot) and nine lenses (council, multi-lens, constraint design, subagent orchestration), plus skillzor-map, a router that says which skill fits which moment.",
        ["kernel", "lenses", "hub"]),
    "skillzor-conductor": ("0.1.0",
        "Conductor: Opus plans and checks every task while Sonnet or Haiku helpers build, with a mode you choose: stop at big decisions, or run to the finish.",
        ["engines/claude"]),
}
SKIP = {"_archive", "__pycache__"}

out = pathlib.Path("skillzor-artifacts")
for name, (version, desc, sources) in PACKS.items():
    manifest = {"name": name, "version": version, "description": desc,
                "author": AUTHOR, "repository": REPO}
    target = out / f"{name}-{version}.zip"
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.writestr(".claude-plugin/plugin.json", json.dumps(manifest, indent=2))
        for src in sources:
            for f in sorted(pathlib.Path(src).rglob("*")):
                rel = f.relative_to(src)
                if f.is_file() and not SKIP & set(rel.parts) and rel.name != "README.md":
                    zf.write(f, f"skills/{rel.as_posix()}")
    print(target)
