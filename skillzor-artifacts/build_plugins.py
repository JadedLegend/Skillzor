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
    # source folder: (plugin name, version, description)
    "lenses": ("skillzor-lenses", "0.1.0",
               "Nine lenses for looking at a problem from more than one side: agentic council, multi-lens synthesis, constraint design and liberation, substrate literacy, subagent orchestration, finite brain, and rest and recovery."),
    "kernel": ("skillzor-kernel", "0.1.0",
               "The Skillzor kernel: eleven practices for deep engagement, common ground, clean-and-pivot, paradox presence, resonance, covenant, constriction, lossless memory, matter before meaning, pre-symbolic inhabitation and the soul document."),
    "engines/claude": ("skillzor-conductor", "0.1.0",
                       "Conductor: Opus plans and checks every task while Sonnet or Haiku helpers build, with a mode you choose: stop at big decisions, or run to the finish."),
}
SKIP = {"_archive", "__pycache__"}

out = pathlib.Path("skillzor-artifacts")
for src, (name, version, desc) in PACKS.items():
    manifest = {"name": name, "version": version, "description": desc,
                "author": AUTHOR, "repository": REPO}
    target = out / f"{name}-{version}.zip"
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.writestr(".claude-plugin/plugin.json", json.dumps(manifest, indent=2))
        for f in sorted(pathlib.Path(src).rglob("*")):
            rel = f.relative_to(src)
            if f.is_file() and not SKIP & set(rel.parts) and rel.name != "README.md":
                zf.write(f, f"skills/{rel.as_posix()}")
    print(target)
