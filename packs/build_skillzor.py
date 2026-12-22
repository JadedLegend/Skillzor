"""Build the three Skillzor plugins: each 0.2.0 plugin plus its own Advisor and the Skillzor icon.

    python packs/build_skillzor.py

Reads skillzor-artifacts/skillzor[-claude|-codex]-0.2.0.zip, adds
packs/advisor/<generic|claude|codex>/SKILL.md as skills/advisor, adds an
Advisor row to the guide skill and the source map, adds packs/assets/logo.png
as the plugin icon, and bumps the version.
Everything else is copied byte for byte.
"""
import json
import pathlib
import zipfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
ART = ROOT / "skillzor-artifacts"
OLD, NEW = "0.2.0", "0.3.1"
ADVISOR_SINCE = "0.3.0"
ICON = "./assets/logo.png"

ADVISOR_ROW = ("| A decision, a stuck failure, or finished work would benefit from another model's "
               "view, within a helper budget | [Advisor](../advisor/SKILL.md) |")
YAML = ('interface:\n  display_name: "Advisor"\n'
        '  short_description: "Outside views from other models, on a budget"\n'
        '  default_prompt: "Use $advisor to get a second view on this, on medium."\n')

# Every source zip must contain these, or the pack would ship half-updated.
REQUIRED = {"plugin.json", "skillzor/skills/skillzor/SKILL.md", "skillzor/SOURCE_MAP.md"}

PACKS = {
    "skillzor": ("generic", "the lead model keeps control and asks other models for a second view, a bounded build or a review"),
    "skillzor-claude": ("claude", "Opus keeps the lead and asks Sonnet, Haiku or a fresh Opus for a second view, a bounded build or a review"),
    "skillzor-codex": ("codex", "Astra keeps the lead and asks Terra, Sol or Luna for a second view, a bounded build or a review"),
}


def build(name, variant, advisor_words):
    src = ART / f"{name}-{OLD}.zip"
    dst = ART / f"{name}-{NEW}.zip"
    logo = (ROOT / "packs" / "assets" / "logo.png").read_bytes()
    advisor = (ROOT / "packs" / "advisor" / variant / "SKILL.md").read_bytes().replace(b"\r\n", b"\n")
    map_row = (f"| Advisor (added in {ADVISOR_SINCE}) | `packs/advisor/{variant}/` | New. {advisor_words[0].upper() + advisor_words[1:]}, "
               "within a budget of 1, 3 or 5 helpers. Instruction-only: the count lives in the chat, "
               "and the model may start it on its own judgment. |\n")
    # Write to a temporary file and move it into place only when the whole build
    # succeeded, so a failed build never leaves a partial zip under the real name.
    tmp = dst.with_name(dst.name + ".tmp")
    try:
        rewritten = set()
        with zipfile.ZipFile(src) as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
            for info in zin.infolist():
                data = zin.read(info)
                path = info.filename
                if path.endswith("plugin.json"):
                    manifest = json.loads(data)
                    manifest["version"] = NEW
                    desc = manifest["description"].rstrip(".")
                    manifest["description"] = desc + ", and Advisor for outside views from other models within a helper budget."
                    if path.endswith(".claude-plugin/plugin.json"):
                        manifest["icon"] = ICON
                    elif path.endswith(".codex-plugin/plugin.json"):
                        # A local Codex manifest keeps its interface block at the top level.
                        # Add the icon only to a block that already exists: an icon-only block
                        # would ship without a name or description, and when there is none the
                        # Codex service fills it in from the root manifest.
                        if isinstance(manifest.get("interface"), dict):
                            manifest["interface"]["logo"] = ICON
                            manifest["interface"]["composerIcon"] = ICON
                    else:
                        interface = (manifest.setdefault("extensions", {})
                                     .setdefault("com.openai", {})
                                     .setdefault("interface", {}))
                        interface["logo"] = ICON
                        interface["composerIcon"] = ICON
                    data = json.dumps(manifest, indent=2).encode()
                    rewritten.add("plugin.json")
                elif path == "skillzor/skills/skillzor/SKILL.md":
                    text = data.decode()
                    conductor_row = next(l for l in text.splitlines() if "[Conductor]" in l)
                    text = text.replace(conductor_row, conductor_row + "\n" + ADVISOR_ROW)
                    old = "plus Conductor for leading a build with helper models."
                    if old not in text:
                        raise ValueError(f"{src.name}: guide SKILL.md is missing the sentence: {old}")
                    text = text.replace(old, "plus Conductor for leading a build and Advisor for outside views from helper models.")
                    data = text.encode()
                    rewritten.add(path)
                elif path == "skillzor/SOURCE_MAP.md":
                    text = data.decode()
                    at = text.index("| Skillzor guide and stance |")
                    data = (text[:at] + map_row + text[at:]).encode()
                    rewritten.add(path)
                zout.writestr(info, data)
            zout.writestr("skillzor/skills/advisor/SKILL.md", advisor)
            zout.writestr("skillzor/skills/advisor/agents/openai.yaml", YAML)
            zout.writestr("skillzor/assets/logo.png", logo)
        missing = REQUIRED - rewritten
        if missing:
            raise ValueError(f"{src.name}: expected entries not found, so not rewritten: {sorted(missing)}")
    except BaseException:
        tmp.unlink(missing_ok=True)
        raise
    tmp.replace(dst)
    print(dst)


for pack_name, args in PACKS.items():
    build(pack_name, *args)
