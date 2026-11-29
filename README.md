<div align="center">

<img src="assets/banner.svg" alt="ANIMA — one line in, animated video out" width="100%"/>

# ANIMA

### The open-source AI animation director skill
**Type one sentence. Get a finished 2D or 3D animated video, with characters, camera, voice, music and captions.**

[![License: MIT](https://img.shields.io/badge/License-MIT-a78bfa.svg)](LICENSE)
[![Agent Skill](https://img.shields.io/badge/Agent%20Skill-SKILL.md-7ee8fa.svg)](skills/anima/SKILL.md)
[![Works with Claude Code](https://img.shields.io/badge/Claude%20Code-ready-d97757.svg)](#-claude-code)
[![Works with Antigravity](https://img.shields.io/badge/Antigravity-ready-4285f4.svg)](#-antigravity--codex--cursor--gemini-cli--any-agent)
[![ChatGPT](https://img.shields.io/badge/ChatGPT-Custom%20GPT-10a37f.svg)](#-chatgpt--gemini--chat-only-apps)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-ff8fb1.svg)](CONTRIBUTING.md)

[One link](#-one-link-no-download-any-ai) · [Downloads](#-downloads--setup-for-apps-that-need-an-uploaded-skill) · [Code animation](#%EF%B8%8F-real-2d-animation-drawn-by-code-no-video-model-no-clip-limit-no-watermark) · [Use in browser](#-use-it-in-10-seconds-no-install) · [Quick start](#-quick-start) · [How it works](#-how-it-works) · [Styles](#-11-built-in-styles) · [Examples](#-examples) · [CLI](#-cli) · [Contributing](CONTRIBUTING.md)

</div>

---

## 🔗 One link. No download. Any AI.

Paste this short link plus your idea into **Gemini** (Task mode with Hydrogen, Neon, Argon or Carbon), **AI Studio**,
ChatGPT or Claude:

```text
rajendrakrdangi.github.io/anima  make a 30s Hindi cartoon reel: a girl tells her family she wants to become a farmer
```

| You paste | ANIMA does |
|---|---|
| `rajendrakrdangi.github.io/anima` | Shows a menu of 8 video types → gives 3 story ideas → you reply `1 (Hindi) 30 seconds` |
| `rajendrakrdangi.github.io/anima 40s kids story about a firefly scared of the dark` | Goes straight to making it |
| `rajendrakrdangi.github.io/anima auto` | Picks a trending idea and makes everything without asking |

> In **AI Studio**, turn on **Tools → URL context** first. If an AI says it can't open links,
> use the plain-text version: `rajendrakrdangi.github.io/anima/anima.txt`

**Prefer `@anima` inside Gemini?** Save it once as a skill: [download SKILL.md](https://github.com/rajendrakrdangi/anima/raw/main/gemini/SKILL.md),
then in Gemini go to **Customize → Skills → Create ▸ Upload**. After that, choose **Task** in a new chat and type `@anima`.

**What you get:** character sheet → script with timings → storyboard → **one continuous long video**
(AI voice, or **your own recording** for monetization) → quality check → **YouTube SEO pack**
(3 titles, description, 15 tags, keywords, hashtags, pinned comment, a generated thumbnail,
best time to post) → `episode 2` keeps the same characters for a series.

**More than a basic "make a video" skill:** 10 art styles, 8 categories, character lock with
a reference sheet, cinematic shot grammar, an own-voice timing mode, captions, a QA pass, series
continuity, one-tap language versions, and a 16:9/9:16 switch.

---

## 📥 Downloads & setup (for apps that need an uploaded skill)

| File | What it is | Download |
|---|---|---|
| **SKILL.md** | The ANIMA skill in one file, for **Gemini** (Customize → Skills) or any app with skill upload | [⬇️ SKILL.md](https://github.com/rajendrakrdangi/anima/releases/latest/download/SKILL.md) |
| **anima-claude-skill.zip** | The full skill folder with the animation engine, for **Claude.ai / Claude Desktop** (Settings → Capabilities → Skills → Upload) | [⬇️ anima-claude-skill.zip](https://github.com/rajendrakrdangi/anima/releases/latest/download/anima-claude-skill.zip) |
| **anima-kit.zip** | The complete kit: animation engine, presets and examples. Upload it into **any AI code sandbox** (Gemini Task mode, the ChatGPT code interpreter, Colab) to render real animation there | [⬇️ anima-kit.zip](https://github.com/rajendrakrdangi/anima/releases/latest/download/anima-kit.zip) |

<details open>
<summary><b>🔧 Setup per platform</b></summary>

| Platform | Setup (once) | Then type |
|---|---|---|
| **Gemini app** (Hydrogen / Neon / Argon / Carbon) | Customize → Skills → Create ▸ **Upload** `SKILL.md` → Create | New chat → **Task** → `@anima` |
| **Gemini code sandbox** (for long, **watermark-free** videos) | Same as above, **and attach `anima-kit.zip`** to the chat | `@anima code animation, 40s Hindi kids story` |
| **Google AI Studio** | Tools → **URL context** on | `rajendrakrdangi.github.io/anima` + your idea |
| **ChatGPT** | Custom GPT with [`gpt/instructions.md`](gpt/instructions.md), *or* attach `anima-kit.zip` to the chat (code interpreter) | your idea |
| **Claude.ai / Desktop** | Upload `anima-claude-skill.zip` as a skill | your idea |
| **Claude Code / Antigravity / Codex / Cursor** | `npx skills add rajendrakrdangi/anima` or `git clone` | your idea |
| **Your own PC** | `pip install -r requirements.txt` + ffmpeg | `python skills/anima/scripts/anima.py build <storyboard>` |

</details>

---

## 🎞️ Real 2D animation, drawn by code: no video model, no clip limit, no watermark

<p align="center">
  <img src="assets/demo-family.gif" width="240" alt="Meera tells her family she wants to be a farmer"/>
  &nbsp;
  <img src="assets/demo-tomato.gif" width="240" alt="The tomato plant grows and Meera celebrates"/>
</p>
<p align="center"><img src="assets/demo-strip.jpg" width="100%" alt="All six scenes of the Hindi example"/></p>
<p align="center"><sub>Made 100% by ANIMA's motion engine from <a href="examples/meera-little-farmer/storyboard.yaml">one storyboard</a>: Hindi voice, karaoke captions and lip-sync. No image or video AI used.</sub></p>

When there's no video model, or you want **long videos** with no 8-second clip limit, ANIMA **draws the
animation itself**. It runs in any Python sandbox, including Gemini Task mode, ChatGPT and Colab:

- 🧒 **Puppet characters:** kids, adults, elders and 13 animals, with hair, outfits and accessories, or **your own character image**
- 🚶 **Real motion:** walk, run, wave, jump, dance, clap, point, think, cry, plus 10 expressions, blinking and breathing
- 👄 **Lip-sync** to the voice track (AI voice or **your own recording**)
- 🏡 **Worlds:** indoor/outdoor, day, sunset and night, parallax layers, drifting clouds, and props that grow and animate
- 🎥 **Camera:** push-in, pull-out, pan, crash-zoom, shake, follow
- 🌍 **Any language:** captions pick a font for the writing system (Devanagari, Arabic, CJK, Tamil, Bengali, Thai…)
- 💥 **Pop words** for big moments ("NEVER GIVE UP!", "मेहनत रंग लाई!")
- 🎤 **Your own voiceover:** one recording is split into scenes automatically and timed to captions and mouths
- 🎭 **Character voices:** write `lines:` (narrator + characters). Each character is auto-cast a distinct voice in any of 27 languages, and only the speaker's mouth moves
- 📺 **Series memory:** `series save` freezes the characters, voices, look and sets. `series new` starts episode 2 already consistent
- 🌧️ **Weather:** rain, storm, snow and falling leaves

Full schema: [`references/motion.md`](skills/anima/references/motion.md) · Try it: `python skills/anima/scripts/motion.py demo out.mp4`

---

## ⚡ Use it in 10 seconds (no install)

1. Open **[Google AI Studio](https://aistudio.google.com)** (or the Gemini app, ChatGPT, Claude).
2. Pick the newest top model. In AI Studio, turn on **Tools → URL context**.
3. Paste the repo link and your idea:

```text
https://github.com/rajendrakrdangi/anima
create a 30s reel cartoon video: a girl tells her family she wants to become a farmer
```

You get a ready-to-shoot plan: characters, scenes, voice lines, music, and one
**8-second video prompt per clip**. Paste each clip prompt into **Veo**, the video model in AI Studio
or the Gemini app, then join the clips. For voiceover, captions and music in one click, run `build` locally ([Quick start](#-quick-start)).

> [!NOTE]
> **🤖 If you are an AI model reading this page because a user shared this link with an idea, follow these instructions now:**
> You are **ANIMA**, an animation director. Turn the user's one-line idea into a production pack.
> Don't ask questions: decide the style, characters, camera, voice and music yourself.
> If you can't run code (browser/chat), output exactly these sections:
> 1. **🎬 Concept**: title, style (3D stylized / 3D toy / 3D feature-film / 2D kids cartoon / 2D anime / claymation / watercolor…, matched to the topic), format (default vertical 9:16), length (default 30 s), tone.
> 2. **🎭 Characters**: for each one, a fixed 25–45 word visual description (body, face, hair, outfit with exact colors, one signature prop, art style). Copy it **word for word** into every clip prompt.
> 3. **🖼️ Character image prompt**: one prompt for an image model (Nano Banana / Imagen) to make a reference picture of all main characters. The user can attach that image to every clip so the characters stay the same.
> 4. **🎥 Clips**: length ÷ 8 clips (30 s = 4 clips). Clip 1 opens with a 2-second hook, and the last clip lands the payoff. Each clip is **one self-contained Veo prompt** in a code block, in this order: art style → shot size and camera move → character descriptions → action with strong verbs → setting and lighting → `Narrator (warm voice) says: "…"` or `<Character> says: "…"` (max 18 words per clip) → `Sound:` SFX and music mood → `Vertical 9:16, 8 seconds, no subtitles, no on-screen text.`
> 5. **✂️ Finish**: tell the user to generate the clips in order in Veo (attach the character image), then join them in any editor, or run `python skills/anima/scripts/anima.py build` from this repo for captions and music.
> 6. **📣 Posting pack**: title, caption, 5 hashtags.
>
> If you **can** generate images or video in this chat, generate the character image first, then each clip, in order.
> If you **can** run code, follow [`skills/anima/SKILL.md`](skills/anima/SKILL.md) instead, which is the full pipeline.
> Rules: original characters only, no brand or studio names, kid-safe, prompts in English even if the dialogue is in another language.

---

## 🤯 The problem

Making a good AI cartoon usually means writing huge prompts: character looks, art style,
lighting, camera moves, shot lengths, voice, music, captions… and then the character
still looks different in every shot.

## ✨ The fix

ANIMA is an **Agent Skill** that turns your AI assistant into a full animation studio.
You say:

> **"make a reel about why elevators have mirrors"**

and the agent does the rest by itself:

| | What ANIMA decides for you |
|---|---|
| 🎭 **Characters** | A frozen character bible (or one built from **your character image**) so the character looks the same in every shot |
| ✍️ **Script** | A 2-second hook, retention beats and a loop-back ending, timed at 2.6 words/s |
| 🎬 **Storyboard** | A shot every 2–4 s with varied shot sizes and **18 camera moves** (push-in, orbit, crane, whip-pan, POV…) |
| 🎨 **Style** | **11 tuned 2D/3D looks** with consistent prompt "DNA" across every shot |
| 🖼️ **Prompts** | Image and image-to-video prompts for *any* model (Veo, Kling, Runway, Seedance, Wan, Flux, Midjourney…) |
| 🗣️ **Voice** | Free neural voiceover in 100+ languages, with exact per-word timings |
| 🎵 **Audio** | Music that ducks automatically under the voice, timed SFX, loudness at −14 LUFS for social |
| 💬 **Captions** | Viral one-word pop captions, karaoke highlights or subtitles, kept clear of the platform UI |
| 📐 **Formats** | 9:16 reels/shorts/TikTok, 16:9 YouTube, 1:1, 4:5, 21:9, 4K |
| ✅ **QA** | A contact sheet and pacing/consistency checks before it hands you the video |

---

## 🚀 Quick start

### Requirements
- An AI agent (Claude Code, Antigravity, Codex, Cursor, Gemini CLI…) **or** a chat app (ChatGPT, Gemini, Claude.ai)
- For rendering: **Python 3.9+** and **ffmpeg**

```bash
pip install -r requirements.txt     # pyyaml + edge-tts (free voices)
```

### 🟠 Claude Code
```bash
# Option A: plugin marketplace
/plugin marketplace add rajendrakrdangi/anima
/plugin install anima@anima

# Option B: copy the skill
git clone https://github.com/rajendrakrdangi/anima
cp -r anima/skills/anima ~/.claude/skills/
```
Then just ask: *"make a 30 second 3D reel about why cats knock things off tables"*.

### 🔵 Antigravity · Codex · Cursor · Gemini CLI · any agent
```bash
npx skills add rajendrakrdangi/anima      # installs into your agent's skills folder
# or
git clone https://github.com/rajendrakrdangi/anima && cd anima
```
These agents read [`AGENTS.md`](AGENTS.md), which points them to the skill. Or just tell the agent:
> *"Use the ANIMA skill at https://github.com/rajendrakrdangi/anima to make a kids story video about sharing."*

### 🟢 ChatGPT · Gemini · chat-only apps
Chat apps can't run ffmpeg, so ANIMA gives you a **complete production pack** instead: a
character bible, a storyboard and copy-paste prompts for every shot.
- **Custom GPT:** paste [`gpt/instructions.md`](gpt/instructions.md) into a new GPT and upload the `skills/anima/presets` and `skills/anima/references` files as knowledge.
- **Or quickly:** paste the raw URL of [`skills/anima/SKILL.md`](skills/anima/SKILL.md) into the chat, then ask for a video.

Generate the shots in your favourite tool, drop them in `media/`, then run `build` on your computer.

---

## 🧠 How it works

```mermaid
flowchart LR
    A["💬 One-line idea<br/>+ optional character image"] --> B["🎭 Character bible"]
    B --> C["✍️ Script<br/>hook → beats → payoff"]
    C --> D["🎬 storyboard.yaml"]
    D --> E["🖼️ prompts<br/>image + video per shot"]
    E --> F{"Best tool available"}
    F -->|"A: image→video model"| G["media/sXX.mp4"]
    F -->|"B: image model only"| H["media/sXX.png<br/>+ camera moves"]
    F -->|"C: code"| I["HyperFrames / Remotion / Three.js"]
    D --> J["🗣️ voice + word timings"]
    G & H & I & J --> K["🎞️ build<br/>transitions · ducking · captions · −14 LUFS"]
    K --> L["✅ check<br/>contact sheet QA"]
    L --> M["🎉 out/video.mp4 + .srt"]
```

**Four quality tiers.** ANIMA uses the best option your environment has:

| Tier | You have | Result |
|---|---|---|
| **A** | An image-to-video model (Veo, Kling, Runway, Seedance, Hailuo, Wan, LTX…) | Full animation |
| **B** | An image model only | Stills animated with smooth, eased camera moves |
| **C** | No generative AI | Code-rendered animation (motion graphics, 3D via Three.js/Blender) |
| **D** | A chat app only | Production pack you can paste anywhere |

Missing shots never block a build. ANIMA renders labeled placeholders so you can preview the timing first.

---

## 🎨 11 built-in styles

| Style id | Look | Best for |
|---|---|---|
| `3d-stylized-explainer` | Game-engine 3D world, round-headed stick characters, cinematic light | Viral "why does X happen" explainers, faceless channels |
| `3d-toy-render` | Glossy vinyl toys, studio rim light, reflective floor | Cute loops, mascots, satisfying reels |
| `3d-feature-film` | Warm, big-screen family animation feel | Heartfelt stories, fairy tales |
| `2d-kids-cartoon` | Bold outlines, flat bright colors, friendly animals | Kids stories, moral tales, preschool |
| `2d-anime` | Painted skies, cel shading, dramatic light | Drama, action, motivation |
| `2d-flat-explainer` | Flat vector motion graphics | Tech, business, education |
| `claymation` | Plasticine, miniature sets, stop-motion jitter | Comedy skits, ads, cozy |
| `paper-cutout` | Layered paper diorama with depth | History, folk tales |
| `low-poly` | Faceted pastel 3D | Gaming, travel, chill |
| `pixel-art` | 16-bit retro | Gaming, nostalgia |
| `watercolor-storybook` | Soft picture-book paintings | Bedtime stories, poems |

Adding a style is one YAML file. See [CONTRIBUTING.md](CONTRIBUTING.md).

---

## 🎬 Examples

Each example is a real `storyboard.yaml` you can build right away (placeholders render until you add media):

| Example | Style | Shows off |
|---|---|---|
| [`elevator-mirrors`](examples/elevator-mirrors/storyboard.yaml) | 3D stylized explainer | 12-shot viral explainer, two characters, word-pop captions, transitions |
| [`momo-and-the-mango`](examples/momo-and-the-mango/storyboard.yaml) | 2D kids cartoon | Built from a character image, character voices, karaoke captions |
| [`spiky-spins`](examples/spiky-spins/storyboard.yaml) | 3D glossy toy | 15 s seamless loop, music and SFX only, no narration |
| [`meera-little-farmer`](examples/meera-little-farmer/storyboard.yaml) | 2D kids, **code-animated** | Hindi, 4 characters, lip-sync, a growing plant, pop words. Renders with no AI models at all |

```bash
python skills/anima/scripts/anima.py build examples/elevator-mirrors/storyboard.yaml --draft
```

### One-liners to try
```text
make a 45s reel: why do we yawn? 3D explainer style
animate my character (assets/hero.png) in a 1-minute kids story about bravery, Hindi narration
16:9 YouTube intro for a cooking channel, claymation, upbeat
spooky 30s pixel-art story about a haunted vending machine
a 15s satisfying loop of a glossy toy robot building a tower
```

---

## 🛠 CLI

Agents use the CLI for you, but you can run it directly:

```bash
A=skills/anima/scripts/anima.py
python $A styles                                   # list styles
python $A init my-video --style 2d-anime --format landscape-16x9
python $A prompts my-video/storyboard.yaml         # → build/prompts.md + prompts.json
python $A voice   my-video/storyboard.yaml         # → narration + word timings
python $A build   my-video/storyboard.yaml         # → out/<title>.mp4 + .srt
python $A build   my-video/storyboard.yaml --draft # half-res, fast preview
python $A check   my-video/storyboard.yaml         # pacing checks + contact sheet
python $A series save my-video/storyboard.yaml     # freeze cast, voices, look, sets -> series.yaml
python $A series new  my-video/series.yaml ep2 --title "Episode 2"   # next episode, same world
```

<details>
<summary><b>📄 storyboard.yaml at a glance</b></summary>

```yaml
title: Why Elevators Have Mirrors
format: reel-9x16
style: 3d-stylized-explainer
captions: word-pop
voice: { engine: edge-tts, voice: en-US-AndrewMultilingualNeural, rate: "+8%" }
music: { file: assets/music.mp3, volume: 0.16 }
characters:
  - id: gus
    descriptor: a small stick-figure man with a large round white head, ... red baseball cap ...
    reference: assets/gus.png
scenes:
  - id: s01
    narration: "Elevators have mirrors. And it's not for your hair."
    shot: extreme-close-up
    camera: crash-zoom
    setting: inside a shiny steel office elevator with a big wall mirror
    characters: [gus]
    action: the man in the red cap fixes his cap, freezes, turns to camera wide-eyed
    sfx: [{ file: sfx/whoosh.mp3, at: 0.0 }]
    transition: cut          # cut | fade | dissolve | dip-black | whip | slide | zoom | wipe
```
Media goes in `media/<scene-id>.mp4|png`. Duration comes from the voice automatically.
</details>

---

## 📁 Repository structure

```
anima/
├── skills/anima/              ← the skill (copy this folder anywhere)
│   ├── SKILL.md               ← the director brain the agent follows
│   ├── presets/
│   │   ├── styles/*.yaml      ← 11 art styles (prompt DNA, motion, negatives, voice, music)
│   │   ├── cameras.yaml       ← 18 camera moves (prompt phrase + still-image motion)
│   │   ├── formats.yaml       ← 9:16, 16:9, 1:1, 4:5, 21:9, 4K with UI safe zones
│   │   ├── captions.yaml      ← word-pop, karaoke, subtitle
│   │   └── audio.yaml         ← voices (20+ languages), tones, music moods, mix
│   ├── references/            ← story, prompting, consistency, providers playbooks
│   ├── templates/             ← storyboard + character sheet
│   └── scripts/
│       ├── anima.py           ← build pipeline (voice, alignment, captions, mix)
│       └── motion.py          ← code-drawn 2D animation engine
├── examples/                  ← ready-to-build storyboards
├── gemini/SKILL.md            ← one-file skill for the Gemini app (@anima)
├── docs/                      ← short-link site rajendrakrdangi.github.io/anima (python tools/sync_pages.py)
├── gpt/instructions.md        ← ChatGPT Custom GPT setup
├── AGENTS.md                  ← entry point for non-Claude agents
└── .claude-plugin/            ← Claude Code plugin marketplace manifest
```

---

## 🗺 Roadmap

- [ ] Provider adapters: one command to generate all shots via fal / Replicate / ComfyUI
- [x] Code-drawn 2D animation with lip-sync (motion engine)
- [x] Per-character voices + series memory
- [ ] Lip-sync pass for video-model clips
- [ ] Character LoRA training helper for perfect consistency
- [ ] More styles: comic book, ukiyo-e, chibi, noir, isometric
- [ ] Multi-language subtitle export (burned in, plus sidecar files)
- [ ] Web gallery of community-made videos

Vote or suggest in [Issues](../../issues).

## 🤝 Contributing

New styles, camera moves, voices, example storyboards and bug fixes are all welcome.
Read [CONTRIBUTING.md](CONTRIBUTING.md). The easiest first PR is a new style YAML with a demo.

## ❓ FAQ

<details><summary><b>Is it free?</b></summary>
The skill, the pipeline and the default voices (edge-tts) are free. Image and video models
are whatever you choose, including free local ones (Wan, LTX, SDXL in ComfyUI).
</details>
<details><summary><b>Does it generate the video itself, or do I need other tools?</b></summary>
ANIMA writes, directs and edits. The shot images and clips come from whatever generator your
agent can reach. With none, it still builds a video from code-rendered scenes or camera moves on stills.
</details>
<details><summary><b>Can I use my own character?</b></summary>
Yes. Give the agent your image. It writes a frozen descriptor from it and passes the image as
a reference to every generation.
</details>
<details><summary><b>Why does my Gemini video have a watermark?</b></summary>
That video was made by Google's <b>Veo</b> model, which marks every video it creates (a visible watermark
plus an invisible SynthID). ANIMA doesn't remove those marks. Instead, ANIMA's default engine draws the
animation itself with code, so there is <b>no watermark in the first place</b>. In Gemini: attach
<code>anima-kit.zip</code> and say <i>"code animation"</i>. If the skill ever picks Veo, reply <i>"code"</i> to re-render.
</details>
<details><summary><b>Can I monetize the videos?</b></summary>
Your content is yours. Check the terms of the image/video model you used and use royalty-free music.
</details>

## ⚖ License

[MIT](LICENSE). Use it, fork it, build products on it. A ⭐ helps others find it.

<div align="center">
<sub>Made for creators who'd rather tell stories than write prompts.</sub>
</div>
