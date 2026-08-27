---
name: poetic-diffusion-art
description: Generate or direct static and moving algorithmic-art interpretations of Chinese poems in the Poetic Diffusion visual system. Use for reproducible still-image prompts, local generator runs, or TapNow/Seedance-style motion prompts; do not use for generic pixel art unrelated to poetry.
---

# Poetic Diffusion Art

Translate a poem or short phrase into a repeatable system of palette, texture ratios, late semantic motifs, and five-stage diffusion-like construction. Preserve the project's visual grammar instead of imitating generic pixel art or literal illustration.

## Choose the route

- **Local render:** When the poem generator project is available, use its current exhibition format and actual archive modules. Do not silently substitute an image model. Read [references/style-system.md](references/style-system.md) for invariants and dataset provenance.
- **Static model:** For a standalone image model, read [references/style-system.md](references/style-system.md), run `scripts/build_prompt.py`, and use 2–4 images in `assets/` only as style references. Do not copy their poem-specific composition.
- **Motion model:** For TapNow, Seedance, or another video model, read both [references/style-system.md](references/style-system.md) and [references/motion-seedance.md](references/motion-seedance.md), then run the prompt builder in motion mode.

## Required input and defaults

Require the source poem or phrase. Unless the user specifies otherwise, use:

- format: 16:10 landscape;
- static canvas: 1280 × 800 or a higher-resolution exact multiple;
- motion duration: 15 seconds;
- camera: fixed and orthographic;
- deterministic seed: derived from poem text plus variant number.

Ask for a missing format or duration only when it materially changes the intended installation. Otherwise use the defaults and state them.

## Non-negotiable visual invariants

- Fill the whole field with interleaved solid and sparse archive-like modules: right-angled pixel blocks, stepped rectangles, broken rails, dense hatching, frames, grids, barcodes, and small paper gaps.
- Keep hard nearest-neighbour pixel edges. No anti-aliased vector curves, glossy 3D, painterly blur, or soft diffusion fog.
- Make the construction feel multi-pass and causally generated. Retain traces of earlier passes under later ones; do not reveal the image through one clean wipe.
- Keep background marks non-symbolic. Add only 1–3 readable poem motifs late in the process, as block-built fragments rather than clip-art. Keep all semantic anchors below 12% of the frame in total and each anchor below 5%; never create one dominant focal symbol.
- Maintain an all-over, non-perspectival field. No skyline, buildings, rooms, horizon, coherent landscape, foreground/background split, or cinematic scene.
- Keep warm paper visible as 8–18% distributed local gaps. Do not replace it with a full-frame blue, yellow, or other coloured ground.
- Never use smiley faces, cartoon people, emoji, decorative circles, or repeated arcs as filler.
- Preserve local source colours. Never apply one global colour filter or uniform tint over the finished frame.
- Keep the later 500-character and modern-poetry SVG atlases disabled unless the user explicitly asks to restore them.
- For exhibition outputs, omit design annotations and the orange scan line.

## Reproducible prompt generation

Run:

```bash
python scripts/build_prompt.py "<poem>" --mode both --format 16:10 --duration 15 --variant 0
```

Use the returned `seed`, themes, palette roles, solid/sparse ratio, static prompt, motion prompt, and negative prompt together. Keep all parameters fixed when testing model stability; change only `variant` when requesting a new composition.

## Validation

Reject or iterate when any of these occur:

- the canvas remains largely empty;
- motifs appear before the middle of a motion sequence;
- one recognizable symbol is repeated as filler;
- diagonal/vector shapes are smooth rather than pixel-built;
- a global cast makes every colour drift in the same direction;
- motion is a camera zoom, liquid morph, particle explosion, or crossfade rather than layered construction;
- the final image lacks visible remnants of at least three construction passes.

For static generations, compare against the reference assets at thumbnail scale: match density, edge character, module vocabulary, and colour distribution—not exact object placement.
