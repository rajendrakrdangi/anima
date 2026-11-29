# AGENTS.md

This repository is **ANIMA**, an agent skill that turns a one-line idea into a finished
animated video (2D/3D, any aspect ratio) with characters, camera work, voice, music and captions.

## When the user asks for any animated video, cartoon, reel, short or explainer

1. Read and follow [`skills/anima/SKILL.md`](skills/anima/SKILL.md) completely. It is the workflow.
2. Presets live in `skills/anima/presets/`, playbooks in `skills/anima/references/`.
3. Run the pipeline with `python skills/anima/scripts/anima.py <command>`
   (`styles`, `init`, `prompts`, `voice`, `build`, `check`). Needs Python 3.9+, ffmpeg,
   `pip install -r requirements.txt`.
4. Create projects in a new folder (for example `projects/<slug>/`), not inside `skills/`.

Don't ask the user to describe characters, camera, motion or audio. Decide them yourself
using the presets. Ask at most one question, and only if there is no topic.

## Developing this repo
- Style presets: one YAML per style in `skills/anima/presets/styles/` (copy an existing one).
- Keep `scripts/anima.py` dependency-light (pyyaml, edge-tts; optional faster-whisper).
- Test changes: `python skills/anima/scripts/anima.py build examples/elevator-mirrors/storyboard.yaml --draft`
