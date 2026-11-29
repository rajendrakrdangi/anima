# Prompt formulas

`anima.py prompts` assembles these automatically from the storyboard. This file
explains the parts so you can hand-tune a shot.

## Keyframe image prompt
```
[shot size + angle], [character descriptor(s)] [doing pose/expression],
in [setting], [mood/lighting], [style look], [aspect] composition, subject in [safe area]
Negative: [style negative]
```
Example:
> low-angle medium shot, a small stick-figure man with a large round white head … gold star badge,
> lowering his sunglasses with a suspicious squint, inside a green and white sheriff patrol SUV
> parked by a country road, comedic tension, warm golden-hour sun, stylized 3D animation still,
> real-time game engine render …, vertical 9:16 composition, subject centered in upper two-thirds

## Image-to-video prompt
```
[action with strong verbs + physics], [camera move phrase], [motion style], [duration]s
```
Example:
> he slowly lowers his sunglasses and narrows his eyes, the mustache twitches, a fly buzzes past;
> slow cinematic dolly push-in toward the subject; smooth cinematic camera movement, natural weight,
> no morphing, character keeps exact design; 4 seconds

Rules:
- One main action per clip. 2–5 s clips look best; split longer actions into two shots.
- Put the most important motion first.
- Physics words help: *skids, bounces, splashes, crumples, sways, ripples, dust sprays*.
- Avoid asking for text, numbers on screens, or hands doing fine work.

## Text-to-video (no keyframe)
Image prompt + video prompt merged, descriptor first. Use only when you can't do image-to-video.

## Vertical framing
For 9:16, keep faces in the **upper 2/3** — captions sit at ~66% height and platform UI
covers the bottom 20%. Ask for "vertical 9:16 composition" explicitly; many models
default to landscape.

## Shot list variety cheat-sheet
| Beat | Shot | Camera |
|---|---|---|
| Hook | extreme-wide or extreme-close-up | crash-zoom / push-in |
| Introduce character | medium | low-angle / orbit |
| Reaction | close-up | static / handheld |
| Info / detail | insert (top-down, POV) | pan / tilt |
| Action peak | wide | shake / tracking |
| Payoff | wide or medium | pull-out / crane-up |
