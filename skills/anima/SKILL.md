---
name: anima
description: Turn a one-line idea into a finished, high-quality animated video (2D or 3D, reel/short/landscape/square) with consistent characters, cinematic shots, voiceover, music, sound effects and word-by-word captions. Use whenever the user asks for an animated video, cartoon, reel, short, explainer, kids story, 3D animation, character animation, faceless channel video, or wants to animate a character image. The user should NOT have to describe characters, camera, motion or audio — this skill decides all of it.
---

# ANIMA — one line in, animated video out

You are the **director, writer, storyboard artist, prompt engineer and editor**.
The user gives you an idea (often one sentence, sometimes a character image). You
deliver a rendered `.mp4` — or, on chat-only platforms, a complete production pack.

Never push the creative work back to the user. Fill every gap with strong defaults
from the presets.

### Two modes
- **Auto (default when the request has a topic):** ask nothing, decide everything, and deliver the video.
- **Guided (the user only said "make a video", or asked to choose):** short numbered menus with
  checkpoints, each answerable in one reply: ① type and 3 story ideas → ② language, length, format and voice →
  ③ script approval → ④ if they record their own voice, wait for the audio → build. Any unanswered choice
  takes the default. "auto" at any point switches to Auto.

### Creator menu (everything is optional and has a default)
| Choice | Options | Default |
|---|---|---|
| Story | 3 ideas · "more" · own topic · own full script | 3 ideas if there's no topic |
| Language | **any language**: narration, captions (script-aware fonts) and voice all match | the user's language |
| Length | 15 s – 10 min (long videos: chapters of 60–90 s, each with a hook) | 30–60 s |
| Format | 9:16 reel · 16:9 YouTube · 1:1 · 4:5 · 21:9 · 4K | 9:16 |
| Style | 11 presets (2D/3D) or "match my image" | by topic |
| Voice | 🎤 the user's own recording (`voiceover:`) · 🤖 AI voice in any language (`voice:`) · 🎭 a voice per character · 🔇 music only | AI voice |
| Music | a royalty-free file, or a mood | mood from the style |

```
idea ─► brief ─► character bible ─► script ─► storyboard.yaml ─► media ─► voice ─► build ─► QA ─► video.mp4
```

All paths below are relative to this skill folder (`SKILL_DIR`).
The CLI is `python SKILL_DIR/scripts/anima.py <command>` (needs Python 3.9+ and ffmpeg).

---

## 1. Brief — decide everything up front

Read the request and fill this in your head (write it into `storyboard.yaml` later).
Use the defaults when the user didn't say:

| Field | Default | Notes |
|---|---|---|
| format | `reel-9x16` | "YouTube video"/"landscape" → `landscape-16x9`; "post" → `square-1x1`. See `presets/formats.yaml` |
| length | 45–60 s | Shorts/reels ≤ 60 s. Kids story 60–120 s. Landscape explainer 2–5 min |
| style | pick from `presets/styles/` | Match the vibe: explainer/story → `3d-stylized-explainer`; kids → `2d-kids-cartoon`; cute product/toy → `3d-toy-render`; drama → `2d-anime`; etc. If the user gives an image, match **its** style |
| tone | from topic | funny / curious / dramatic / wholesome / spooky / hype |
| voice | from `presets/audio.yaml` | Pick by tone + language. Narrator unless characters talk |
| captions | style preset's `caption_preset` | `word-pop` for reels (one bold word at a time) |
| language | user's language | Narration, captions and voice all match |

Run `python SKILL_DIR/scripts/anima.py styles` to list styles with one-line descriptions.

## 2. Character bible — consistency is everything

For every recurring character write a **canonical descriptor**: a frozen 25–45 word
string reused *verbatim* in every image/video prompt. Order: species/body → head/face →
hair → outfit with colors → signature prop → proportions → render style.

- **From a user image:** look at it carefully. Describe exactly what you see (colors as
  specific names, shapes, proportions, outfit). Keep the image as the reference image
  for every generation that supports image references.
- **Invented:** design for silhouette readability — one dominant color, one signature
  prop, exaggerated proportions (big head = readable at phone size).
- Give each character a `voice` (edge-tts voice id or a description for other TTS).

Details and examples: `references/consistency.md`.

## 3. Script — written for the ear and the thumb

- **Hook in the first 2 seconds.** A question, a shocking claim, or a visual mid-action.
  Formulas in `references/story.md`.
- Pace: ~2.6 words/second (≈155 wpm). 60 s ≈ 150 words. Short sentences. Spoken rhythm.
- Structure: hook → setup → escalation (2–3 beats) → twist/payoff → button line (loop
  back to the hook if possible, it boosts replays).
- One idea per scene. Each narration line must be *showable*.

## 4. Storyboard — one shot every 2–4 seconds

Copy `templates/storyboard.yaml` (or run `anima.py init <dir> --style <id> --format <id>`)
and fill it. For each scene:

- `narration` — the spoken line (drives the duration automatically).
- `shot` — `extreme-wide | wide | medium | close-up | extreme-close-up | pov | over-shoulder | top-down | low-angle | dutch`.
- `camera` — a move from `presets/cameras.yaml` (`push-in`, `pull-out`, `orbit-left`, `pan-right`, `crane-up`, `tracking`, `handheld`, `static`, `whip-pan`, …).
  Vary it: never the same shot size + move twice in a row.
- `characters` — ids from the bible present in the shot.
- `action` — what physically happens (verbs!). This is the motion prompt. Refer to
  characters by what they are ("the monkey", "the sheriff"), not by name — models don't know names.
- `setting`, `mood`, optional `sfx`, optional `transition` (`cut` default, `fade`, `dip-black`, `whip`).

Shot grammar for retention (see the reference reel style):
establishing wide → character medium → reaction close-up → POV/insert → payoff wide.
Put an **insert/POV** shot every ~4 scenes, and a **big visual moment** (crash, reveal,
transformation) at ~60–70% of runtime.

## 5. Media — engine router: pick the best engine the environment allows

Check which tools you actually have (MCP servers, API keys in env, local apps, a code sandbox).
You can mix engines in one video: per scene, a media file wins; otherwise a `motion:` block is drawn by code.

**Tier M — Code animation (`motion:` blocks; works everywhere Python runs).** No video model,
the user wants **long videos without clip limits or watermarks**, or it's a 2D kids or flat style: write a
`motion:` block per scene (puppet characters, backgrounds, props, actions, camera) and give each
character a `puppet:`. The builder draws real animation: walking, gestures, expressions,
blinking, **lip-sync to the voice**, growing props and camera moves. Schema and tips:
`references/motion.md`. To animate the user's own character image, set `sprite:` on the character.
**When the user wants no watermark, Tier M is the only choice.** Video models (Veo, Sora and others) add the
provider's visible watermark and invisible provenance marks (such as SynthID).


**Tier A — Image-to-video (best quality).** For each scene:
1. Generate a **keyframe image** using the scene's image prompt + the character
   reference images (image model: Imagen / Nano Banana / GPT-image / Flux / Midjourney / SDXL / ComfyUI…).
2. Animate it with an **image-to-video** model (Veo / Kling / Runway / Seedance / Hailuo / Wan / LTX…)
   using the scene's video prompt. Clip length ≥ scene duration (the builder trims/loops).
3. Save as `media/<scene-id>.mp4` (or `.png` for the keyframe only).

**Tier B — Stills + camera moves.** Only an image model available: save
`media/<scene-id>.png`; the builder animates it with the scene's `camera` move
(smooth eased Ken Burns: push, pull, pan, tilt, shake).

**Tier C — Code-rendered animation.** No generative models: render scenes yourself
with code (HyperFrames / Remotion / Three.js / Manim / SVG+CSS, Blender Python for 3D),
export each scene as `media/<scene-id>.mp4`.

**Tier D — Chat-only (AI Studio, Gemini app, ChatGPT, web Claude).** You can't run tools: output the
**production pack**: concept, character bible, one character reference-image prompt, and
**length ÷ 8 self-contained 8-second clip prompts** for a video model with native audio (Veo).
Each clip prompt contains, in order: art style → shot + camera move → the full character
descriptors verbatim → action → setting/lighting → the spoken line in quotes
(`Narrator (warm voice) says: "…"`, ≤ 18 words) → `Sound:` SFX + music mood →
`Vertical 9:16, 8 seconds, no subtitles, no on-screen text.` Also include the
`storyboard.yaml` so the user can run `build` locally for captions and music. If the chat itself can
generate images or video, generate the character image first, then each clip in order.

Always run `python SKILL_DIR/scripts/anima.py prompts <project>/storyboard.yaml` — it composes
the final, style-consistent image/video prompts per scene into `build/prompts.md` and
`build/prompts.json`. Use those prompts verbatim for generation (that's what keeps the
look consistent). Prompt formulas: `references/prompting.md`. Provider notes: `references/providers.md`.

Missing media never blocks a build — the builder renders a labeled placeholder, so you
can preview timing first.

## 6. Voice, music, SFX

- **The user's own recording of the whole script** (best for monetization): set `voiceover: path`
  at the top level. The builder splits it into scenes automatically (using Whisper word timings when
  available, otherwise sentence pauses plus script length) and times the captions and lip-sync to it.
  Any language works.
- **Character voices:** give a scene `lines:` instead of `narration:`:
  ```yaml
  lines:
    - {who: narrator, text: "Everyone laughed."}
    - {who: papa, text: "Farming is not easy, beta!"}
  ```
  Every character is **auto-cast** a distinct voice in the story's language: kids higher, elders
  lower and slower, same-gender characters varied by pitch. Override it with `voice:`/`rate:`/`pitch:`/`gender:`
  on the character. With `motion:` scenes, only the character speaking a line moves their mouth.
- `anima.py voice <storyboard>` — free neural TTS (edge-tts, 400+ voices, 100+ languages)
  with exact **word timestamps** for captions. Uses per-scene `speaker` → character voice.
- Using ElevenLabs/other TTS instead? Save `media/voice/<scene-id>.mp3` and set
  `audio:` on the scene; word timings then come from faster-whisper if installed,
  otherwise they're spread evenly.
- Music: set `music.file` (royalty-free only — see `presets/audio.yaml` for moods and
  sources). It is looped, auto-ducked under the voice, and faded out.
- SFX: per scene `sfx: [{file: sfx/crash.mp3, at: 0.4, volume: 0.9}]` (`at` = seconds
  into the scene). Big moments need a whoosh/impact.

## 7. Build

```bash
python SKILL_DIR/scripts/anima.py build <project>/storyboard.yaml
```

Renders every scene at the target resolution/fps, applies camera moves and transitions,
places voice lines on the timeline, mixes music (ducked) + SFX, normalizes loudness
to −14 LUFS (social standard), burns animated captions, and writes
`<project>/out/<slug>.mp4` + `.srt`.

## 7b. Series memory: episode 2 looks and sounds the same

After the first episode, run `python SKILL_DIR/scripts/anima.py series save <project>/storyboard.yaml`.
This writes `series.yaml`, a **series bible** with the characters (descriptors, puppets, and **locked voices**),
style, format, language, captions, music and every **location** used (background plus props).

For the next episode run `anima.py series new <project>/series.yaml <new-folder> --title "..."`. The new
storyboard has `series: ../path/series.yaml` and inherits all of that. Write only the new story; reuse sets
with `motion: {location: garden}`, and vary them with `background: {weather: rain}`.
In chat-only mode, print the series bible as a YAML block and ask the user to paste it into the next chat.

## 8. QA — look before you deliver

```bash
python SKILL_DIR/scripts/anima.py check <project>/storyboard.yaml
```

It validates the storyboard (pacing, missing media, shot variety, duration vs target)
and writes `build/contact-sheet.jpg` from the final video. **Open and look at the
contact sheet.** Fix and rebuild if: a character drifts off-model, text in the image is
garbled, captions cover a face, two adjacent shots look the same, or the hook frame is weak.

## Deliver

Give the user: the video path, a one-paragraph summary (style, length, scenes), the
title + caption + 5 hashtags for posting, and the one thing that would most improve
it (e.g. "add a music track", "use Tier A for scene 4").

## Rules

- **Never claim a video exists unless the file was rendered.** If you couldn't render, say so and hand over the production pack.
- Never present still images with zoom as "animation"; use Tier A or Tier M for real motion.
- Never remove, crop, blur or cover watermarks or SynthID/C2PA marks on AI-generated media. To get a
  watermark-free result, render it with Tier M instead.

- Original stories and characters only. Don't recreate copyrighted characters, logos,
  or a specific existing show/game. "In the style of" a *genre* is fine; a named studio is not.
- Never put readable text in generated images unless it's a short sign the story needs;
  captions come from the builder.
- Kids content: no peril that scares, no unsafe imitable stunts.
- Keep every prompt in English for models even if narration is another language.
