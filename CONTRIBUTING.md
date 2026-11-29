# Contributing to ANIMA

Thanks for helping make AI animation easier for everyone! 🎬

## Good first contributions
- **A new style**: copy `skills/anima/presets/styles/3d-toy-render.yaml`, rename it, and tune
  `look`, `motion`, `negative`, `palette`. Include a 10–20 s demo video or GIF in the PR.
- **A camera move**: add it to `presets/cameras.yaml`, with a `prompt` phrase and a `still` motion.
- **Voices**: add good voices for your language to `presets/audio.yaml`.
- **An example**: a storyboard in `examples/<name>/storyboard.yaml` with a short README and demo.
- **Docs and translations** of the README.

## Rules for styles
- Describe a **look**, not a brand: no studio, artist or franchise names in prompts.
- Keep `look` under ~70 words. Put the most important words first.
- Test it with at least 2 image models, and show the results in the PR.

## Development
```bash
pip install -r requirements.txt
python skills/anima/scripts/anima.py build examples/elevator-mirrors/storyboard.yaml --draft
python skills/anima/scripts/anima.py check examples/elevator-mirrors/storyboard.yaml
```
- Python 3.9+, standard library + pyyaml/edge-tts only. Optional extras must degrade gracefully.
- Everything must work with zero API keys (placeholders and stills).
- Don't commit generated media (`build/`, `out/`, `media/` are git-ignored in examples).

## Pull requests
1. Fork, then make a branch: `feat/style-ukiyo-e`, `fix/caption-timing`…
2. Keep PRs focused. Describe what changed and attach a demo for visual changes.
3. Be kind. See the [Code of Conduct](CODE_OF_CONDUCT.md).

## Content policy
Only original characters and stories in examples. No copyrighted characters, logos or
music. No content that sexualizes minors, promotes hate, or impersonates real people.
