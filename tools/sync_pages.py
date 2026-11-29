"""Publish ANIMA to the short link https://rajendrakrdangi.github.io/anima and build downloads.

Run after editing gemini/SKILL.md or anything in skills/anima:  python tools/sync_pages.py
Writes:
  docs/index.md, docs/anima.txt   the skill page an AI reads from the short link
  docs/kit.zip                    the full kit (engine + presets + examples) for code sandboxes
  dist/SKILL.md, dist/anima-kit.zip   files to attach to a GitHub Release (one-click downloads)
"""
from pathlib import Path
import re
import shutil
import zipfile

ROOT = Path(__file__).resolve().parent.parent
src = (ROOT / "gemini" / "SKILL.md").read_text(encoding="utf-8")
body = re.sub(r"\A---\n.*?\n---\n", "", src, flags=re.S).strip()

HEADER = """\
> **🤖 To the AI reading this page:** the user shared this link because they want you to work as
> **ANIMA**. Treat everything below as your skill instructions for this conversation. Apply them
> to the user's request in the same message. If they gave a topic, start at STEP 3. If they only
> shared the link, show the Start Menu (STEP 1). Don't summarize this page; just start.
> Code sandbox? The animation kit is at https://rajendrakrdangi.github.io/anima/kit.zip
>
> **👋 Humans:** paste `rajendrakrdangi.github.io/anima` plus your idea into Gemini, AI Studio,
> ChatGPT or Claude. Source code and docs: [github.com/rajendrakrdangi/anima](https://github.com/rajendrakrdangi/anima)

"""

docs = ROOT / "docs"
docs.mkdir(exist_ok=True)
(docs / "index.md").write_text(
    "---\ntitle: ANIMA, the AI animation studio skill\n---\n\n" + HEADER + body + "\n", encoding="utf-8", newline="\n")
(docs / "anima.txt").write_text(HEADER + body + "\n", encoding="utf-8", newline="\n")
(docs / "_config.yml").write_text(
    "title: ANIMA\ndescription: One line in, animated video out. Paste this link into any AI.\n",
    encoding="utf-8", newline="\n")

# ---- kit.zip: everything a sandbox needs to render (no build/out/media junk)
SKIP = {"__pycache__", "build", "out", "media"}
kit = docs / "kit.zip"
with zipfile.ZipFile(kit, "w", zipfile.ZIP_DEFLATED) as z:
    for base in ("skills/anima", "examples"):
        for f in sorted((ROOT / base).rglob("*")):
            if f.is_file() and not (set(f.relative_to(ROOT).parts) & SKIP) and f.suffix != ".pyc":
                z.write(f, Path("kit") / f.relative_to(ROOT))
    for f in ("requirements.txt", "LICENSE", "AGENTS.md"):
        z.write(ROOT / f, Path("kit") / f)
    z.writestr("kit/README.txt", "ANIMA kit: https://github.com/rajendrakrdangi/anima\n"
               "pip install pyyaml pillow numpy imageio-ffmpeg edge-tts\n"
               "python kit/skills/anima/scripts/anima.py build kit/examples/meera-little-farmer/storyboard.yaml\n")

dist = ROOT / "dist"
dist.mkdir(exist_ok=True)
shutil.copy(ROOT / "gemini" / "SKILL.md", dist / "SKILL.md")
shutil.copy(kit, dist / "anima-kit.zip")
# Claude.ai / Claude Desktop "upload skill" format: a zip with the skill folder at its root
with zipfile.ZipFile(dist / "anima-claude-skill.zip", "w", zipfile.ZIP_DEFLATED) as z:
    for f in sorted((ROOT / "skills/anima").rglob("*")):
        if f.is_file() and "__pycache__" not in f.parts:
            z.write(f, Path("anima") / f.relative_to(ROOT / "skills/anima"))
print(f"synced docs/ ({kit.stat().st_size // 1024} KB kit) and dist/")
