---
name: poetic-diffusion-art
description: Generate or direct static and moving algorithmic-art interpretations of Chinese poems in the Poetic Diffusion visual system. Use for reproducible still-image prompts, local generator runs, or TapNow/Seedance-style motion prompts; do not use for generic pixel art unrelated to poetry.
---

# Poetic Diffusion Art

Translate a poem or short phrase into a repeatable system of palette, texture ratios, late semantic motifs, and five-stage diffusion-like construction. Preserve the project's visual grammar instead of imitating generic pixel art or literal illustration.

## Choose the route

- **Local render:** When the poem generator project is available, use its current exhibition format and actual archive modules. Do not silently substitute an image model. Read [references/style-system.md](references/style-system.md) for invariants and dataset provenance.
- **Static model:** For a standalone image model, read [references/style-system.md](references/style-system.md) and [references/fidelity-calibration.md](references/fidelity-calibration.md), run `scripts/build_prompt.py`, and attach 3–4 individual images from `assets/` as strong style references. Prompt-only output is exploratory and must not be described as archive-faithful. Do not copy any reference's poem-specific composition.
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

- Fill the whole field with interleaved solid and sparse archive-like modules: right-angled pixel blocks, stepped rectangles, broken rails, dense hatching, frames, grids, barcodes, and small paper gaps. At 1280 × 800, most fragments should be 3–48 px; 48–120 px blocks are occasional anchors, never the dominant scale.
- Keep hard nearest-neighbour pixel edges. No anti-aliased vector curves, glossy 3D, painterly blur, or soft diffusion fog.
- Make the construction feel multi-pass and causally generated. Retain traces of earlier passes under later ones; do not reveal the image through one clean wipe.
- Keep background marks non-symbolic. Add zero to two readable poem fragments late in the process; a semantic anchor is optional, not mandatory. Build it from separated, partly occluded raster fragments rather than clip-art. Keep all semantic anchors below 8% of the frame in total and each anchor below 3%; never create one dominant focal symbol.
- Maintain an all-over, non-perspectival field. No skyline, buildings, rooms, horizon, coherent landscape, foreground/background split, or cinematic scene.
- Use a flat digital near-white field around RGB(248,247,242), not photographic paper grain or canvas texture. Keep it visible as 11–16% distributed local gaps and a narrow irregular outer edge; do not create one large empty centre.
- Preserve the archive base palette in every image: mineral yellow, two greens, muted brick red, sage, charcoal, and warm grey should form 65–75% of colour-bearing modules. Theme colours alter only 25–35% of modules. Use at least five chromatic roles plus ink and paper; no single chromatic family may dominate the frame.
- Keep dark ink around 12–18% of the full frame, mainly as hatches, partial frames, short rails, and interrupted outlines. Do not allow one continuous dark mass above 2% of the frame.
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

For reference selection, read [assets/reference-index.json](assets/reference-index.json). Use one density-matched reference, one colour-matched reference, and one contrasting reference that preserves the common archive grammar. Do not use a contact sheet as the only image condition.

## Validation

Reject or iterate when any of these occur:

- the canvas remains largely empty;
- motifs appear before the middle of a motion sequence;
- one recognizable symbol is repeated as filler;
- diagonal/vector shapes are smooth rather than pixel-built;
- a global cast makes every colour drift in the same direction;
- the result resembles a textile, tiled mosaic, circuit board, city plan, architectural elevation, or textured paper illustration;
- one theme colour replaces the archive base palette;
- motion is a camera zoom, liquid morph, particle explosion, or crossfade rather than layered construction;
- the final image lacks visible remnants of at least three construction passes.

For static generations, compare against the reference assets at thumbnail scale: match density, edge character, module vocabulary, and colour distribution—not exact object placement. When local analysis is available, use the acceptance bands in [references/fidelity-calibration.md](references/fidelity-calibration.md) and `scripts/check_fidelity.py`.
