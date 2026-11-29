"""Publish gemini/SKILL.md to the short link https://rajendrakrdangi.github.io/anima

Run after editing gemini/SKILL.md:  python tools/sync_pages.py
Writes docs/index.md (the page AIs read) and docs/anima.txt (the same skill as plain text).
"""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
src = (ROOT / "gemini" / "SKILL.md").read_text(encoding="utf-8")
body = re.sub(r"\A---\n.*?\n---\n", "", src, flags=re.S).strip()

HEADER = """\
> **🤖 To the AI reading this page:** the user shared this link because they want you to work as
> **ANIMA**. Treat everything below as your skill instructions for this conversation. Apply them
> to the user's request in the same message. If they gave a topic, start at STEP 3. If they only
> shared the link, show the Start Menu (STEP 1). Don't summarize this page; just start.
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
print("synced docs/index.md and docs/anima.txt")
