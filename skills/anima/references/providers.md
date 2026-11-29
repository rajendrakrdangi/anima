# Generation providers

ANIMA is provider-agnostic: the storyboard + `prompts.json` work with anything. Use what
the current environment gives you (an MCP server, an API key in env, a local app, or the
user pasting prompts into a web UI). Save outputs to `media/<scene-id>.<ext>`.

## Images (keyframes, character sheets)
| Option | Good for | Notes |
|---|---|---|
| Google Imagen / Gemini image ("Nano Banana") | consistency with reference images, edits | multi-image reference input |
| OpenAI GPT-image | instruction following, text on signs | |
| Flux (Kontext / Pro / Dev) | stylized + reference editing | open weights for Dev |
| Midjourney | most "art-directed" look | `--cref` / omni-reference for characters |
| SDXL / Flux in ComfyUI | free, local, LoRA per character | best long-run consistency (train a character LoRA) |

## Video (image-to-video preferred)
| Option | Good for |
|---|---|
| Google Veo | cinematic 3D, physics, native audio |
| Kling | character acting, image-to-video fidelity, multi-reference |
| Runway (Gen-4+) | references, camera control |
| Seedance / Hailuo (MiniMax) | fast stylized motion, good value |
| Luma | smooth camera moves |
| Wan / LTX-Video / HunyuanVideo | open-source, local via ComfyUI |
| Code (HyperFrames, Remotion, Three.js, Manim, Blender Python) | motion graphics, charts, exact control, free |

Model names and capabilities change fast; prefer whatever is newest in the environment.

## Voice
| Option | Notes |
|---|---|
| edge-tts (default) | free, 400+ voices, word timestamps, needs internet |
| ElevenLabs | most expressive, character voices, paid |
| OpenAI / Google TTS | good quality, paid |
| Kokoro / Piper / XTTS | free, local, offline |

Bring-your-own voice: put files at `media/voice/<scene-id>.mp3` and set `audio:` per scene.

## Lip-sync (talking characters)
Generate the shot, then run a lip-sync model (e.g. Sync, Hedra, LatentSync, Wav2Lip)
with the scene's voice file. Save the synced result as the scene's media.

## Music & SFX
Only royalty-free or owned tracks. See `presets/audio.yaml → music_sources`.

## Agent environments
| Platform | How ANIMA runs |
|---|---|
| Claude Code / Claude desktop | full pipeline; skill auto-loads from `skills/anima` |
| Google Antigravity, Gemini CLI | reads `AGENTS.md` → this skill; full pipeline with terminal |
| OpenAI Codex, Cursor, Windsurf, Cline, Copilot agent | `AGENTS.md` → full pipeline |
| ChatGPT / Gemini app / claude.ai chat | Tier D production pack (or Custom GPT from `/gpt`) |
