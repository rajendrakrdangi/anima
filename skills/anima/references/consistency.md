# Keeping characters and world consistent

Inconsistency is the #1 thing that makes AI animation look cheap. Use all of these.

## 1. Frozen descriptor
Write the descriptor once, then **copy it verbatim**. Don't paraphrase between shots
("tan hat" in one prompt and "brown hat" in the next makes two characters).

Good (31 words):
> a small stick-figure man with a large round white head, black dot eyes, thick dark eyebrows,
> bushy brown mustache, tan cowboy hat with gold aviator sunglasses on the brim, khaki sheriff shirt with gold star badge

Bad: "a funny sheriff" (the model invents a new one every time).

### Describing a user's image
Look at it and name: body type, head shape, eye style, mouth, color of every part (use
specific color names: *indigo*, *lime green*, *hot pink*, not "colorful"), outfit,
proportions (head-to-body ratio), the render style (flat 2D with outlines / glossy 3D toy /
clay…). Example from a 2D cartoon monkey image:
> a cartoon monkey with indigo-blue fur, a lighter lavender belly, a large round head with
> beige face and ears, big brown eyes, wide happy open-mouth smile, long thin arms and a long
> curly tail, beige hands and feet, bold black outlines, flat 2D kids cartoon style

Example from a 3D toy image:
> a glossy lime-green vinyl toy creature with a spiky crown of five pointed spikes on top of a
> round head, huge white googly eyes, small smirking mouth, a smooth bell-shaped body and two
> tiny stubby hands, soft plastic material

## 2. Reference images beat words
- Make a **turnaround sheet** first (`templates/character-sheet.md`) and keep it.
- Pass the reference to every image generation that supports it (image-to-image,
  "character reference", "subject reference", IP-Adapter, Ingredients, Elements…).
- For video, prefer **image-to-video from a keyframe** over text-to-video. The keyframe
  locks design and composition; the video model only adds motion.

## 3. Lock the world
- Write a one-line **world descriptor** too (location, time of day, weather) and reuse it
  per location.
- Keep the **style `look`** string identical for every shot (the `prompts` command does this).
- Same lens language: don't mix fisheye and telephoto unless intentional.

## 4. Fix drift instead of accepting it
When a shot comes out off-model: regenerate with the same seed + stronger reference
weight, or regenerate the keyframe and re-animate. One off-model shot breaks the illusion
for the whole video.

## 5. Motion prompts
Describe **what moves and how**, not what things look like (the keyframe already shows
that): "he slams the brakes, the car skids sideways, dust sprays toward camera".
Add "no morphing, character keeps exact design" (style presets include this).
