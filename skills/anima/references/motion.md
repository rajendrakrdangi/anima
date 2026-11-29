# ANIMA Motion: code-drawn 2D animation

Use this when there's **no video model**, or the user wants **long videos without clip limits or watermarks**.
`scripts/motion.py` draws every frame itself: puppet characters with real movement (walking,
waving, jumping, blinking, expressions, **lip-sync with the voice**), layered parallax
backgrounds, props that animate, drifting clouds and camera moves. It needs Python, Pillow,
numpy and ffmpeg (or `pip install imageio-ffmpeg`), so it runs locally, in Claude Code, in Gemini Task mode,
in the ChatGPT code interpreter and in Colab.

Add a `motion:` block to any storyboard scene. Scenes with media files use the media; scenes with
`motion:` are animated by code. You can mix both in one video.

## Characters: `characters[].puppet`
```yaml
characters:
  - id: meera
    puppet: {kind: kid, skin: "#e8b48a", hair: ponytail, hair_color: "#2b1b12",
             top: "#ff6f91", bottom: "#ffd54f", dress: true, accessory: [bow]}
  - id: momo
    puppet: {kind: monkey, fur: "#4b4fc4"}          # animal puppets
  - id: hero
    sprite: assets/hero.png                          # or animate YOUR OWN character image (transparent PNG)
```
| Field | Values |
|---|---|
| `kind` | `kid` `toddler` `adult` `elder`, or an animal: `monkey` `cat` `bear` `bunny` `dog` `mouse` `fox` `panda` `pig` `lion` `elephant` `owl` `chick` |
| `skin` / `fur` | hex color |
| `hair` | `short` `bob` `long` `ponytail` `pigtails` `spiky` `curly` `bun` `bald` `none` |
| `hair_color`, `top`, `bottom`, `shoes`, `eyes` | hex colors |
| `dress` | `true` for a dress or kurta silhouette |
| `accessory` | any of `glasses` `mustache` `cap` `straw_hat` `bow` `scarf` |
| `height` | scale (kid 0.62, adult 0.80) |

Characters blink, breathe and sway on their own.

## Scene block
```yaml
motion:
  background: {preset: outdoor, time: day, ground_type: grass, village: true}
  props:
    - {type: tree, x: 0.1, fruit: true}
    - {type: pot_plant, x: 0.6, grow: 0}            # index 1, animated with `grow`
    - {type: bush, x: 0.8, layer: front}            # in front of characters
  cast:
    - {id: meera, x: -0.15, expression: happy}      # x: 0 = left edge, 1 = right edge
    - {id: papa, x: 0.8, facing: left}
  actions:
    - {who: meera, do: walk, from: -0.15, to: 0.4, at: 0, dur: 2}
    - {who: meera, do: wave, at: 2, dur: 1.2}
    - {who: papa, do: expression, value: surprised, at: 2.2}
    - {do: grow, prop: 1, from: 0, to: 1, at: 2.5, dur: 3}
  camera: push-in
  speaker: meera        # lip-syncs to this scene's voice (or set scene `speaker:`)
```

**Backgrounds**
- `preset`: `outdoor` or `indoor` (also `room`, `classroom`, `kitchen`, `bedroom`)
- `time`: `day` `morning` `sunset` `evening` `night` (night adds stars and a moon)
- `ground_type`: `grass` `field` `sand` `dirt` `snow` `road`
- Options: `village: true`, `path: true`, `clouds: 4`, and for indoor scenes `wall` and `floor` colors
- `weather`: `rain` `storm` (rain plus lightning flashes) `snow` `leaves`. Rain greys out a daytime sky.
- `location: <name>`: reuse a set saved in the series bible (`anima.py series save`). Keys you add,
  like `background: {weather: rain}`, are merged on top.

**Props:** `tree` `pine` `bush` `flower` `house` `hut` `barn` `fence` `rock` `pot_plant` `crops` `table` `chalkboard`
`window` `picture` `lamp` `sofa` `sun` `moon` `star_burst`
- Options: `x`, `y` (fraction from the top; default is standing on the ground), `scale`, `layer: front`, `color`, and `grow` (0–1) for `flower`, `pot_plant` and `crops`.

**Actions** (`at` and `dur` are in seconds within the scene):
| `do` | Effect |
|---|---|
| `walk` / `run` / `enter` / `exit` | Move from `from` to `to` (x), with a leg and arm cycle, bobbing, and turning to face the direction of travel |
| `wave` `jump` `hop` `celebrate` `point` `think` `nod` `shake` `cry` `clap` `shrug` `bow` `dance` | Gestures |
| `talk` | Mouth moves (lip-syncs to the voice when audio exists) |
| `expression` | `value`: `happy` `neutral` `sad` `angry` `surprised` `scared` `worried` `thinking` `excited` `laugh` |
| `look` | `value`: `left` `right` `up` `down` `center` |
| `turn` | `value`: `left` / `right` |
| `grow` | Animates a prop's growth: `prop` (index), `from`, `to` |

**Camera:** `static` `push-in` `pull-out` `pan-left` `pan-right` `crash-zoom` `tilt-up` `shake` `close-up` `medium` `follow`

**Scene extras** (outside `motion:`)
- `pop: "NEVER GIVE UP!"`: a big bouncy word with optional `pop_at` and `pop_dur`. It's rendered in the narration's language and font.
- `transition: fade | dip-white | whip`

## Direction tips
- One clear action per 2–3 seconds; layer a gesture on top of a walk.
- Change the expression **before** the line that reveals the emotion.
- Give each scene a camera move; alternate `push-in` / `pan` / `static` / `pull-out`.
- Use the same `wall`/`floor` and props whenever you return to a location, which keeps the world consistent.
- Put props that should hide feet (bushes, a table) in `layer: front` for depth.

## Without our script
If a sandbox can't download `motion.py`, write equivalent code yourself:
1. Draw characters as **separate parts** (head, eyes, mouth, torso, arms, legs) with outlines.
2. Rotate the limbs with `sin(t)` cycles to make movement.
3. Blink every 2–5 s, and drive mouth openness from the audio's loudness.
4. Pre-render the backgrounds, move the clouds, and crop and zoom for the camera.
5. Pipe frames into ffmpeg (H.264, 30 fps).

Never present still images with zoom as "animation".
