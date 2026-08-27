# Fidelity calibration from the v17 archive

Use this reference when selecting image-model references, validating a still, or diagnosing why a model output does not resemble the local v17 generator.

## Measured archive bands

The following values were measured from all 50 exhibition-1 PNG outputs at 1280 × 800. The interquartile range is the normal target; the wider acceptance band allows real variation without permitting a different visual system.

| Measure | Archive median | Normal target | Wider acceptance |
|---|---:|---:|---:|
| distributed near-white gaps | 13.9% | 12.4–15.1% | 10–18% |
| occupied field | 86.1% | 84.9–87.6% | 82–90% |
| near-black pixels | 15.7% | 13.9–18.2% | 11–21% |
| saturated colour pixels | 46.2% | 36.6–54.5% | 30–62% |
| hard edge transitions | 14.8% | 13.4–16.5% | 11.5–18.5% |

These are diagnostic targets, not independent sliders. A render can match coverage yet still fail if its blocks are too large, too orderly, or globally tinted.

## Archive base palette

Every theme keeps a common multicolour substrate. Approximate recurring roles extracted across the 50 images:

- mineral yellow `#D2B442`;
- archive green `#417A52`;
- deep signal green `#2B7452`;
- sage `#829578`;
- muted brick `#AA6F51`;
- oxide red `#8D5144`;
- warm grey `#746E5F`;
- charcoal `#1F2821` and near-black ink.

Keep this base palette on 65–75% of colour-bearing modules. A poem theme changes proportions and introduces local accents; it does not recolour the entire work. Use theme colours on 25–35% of modules, with no single chromatic family above roughly 38% of colour-bearing area.

## Spatial grammar at 1280 × 800

- 35–45% micro fragments: 3–10 px hatches, barcode strokes, short rails, interruptions.
- 35–45% small fragments: 10–28 px stepped blocks and clipped rectangles.
- 12–20% medium fragments: 28–64 px colour masses, frames, and masks.
- at most 8% large fragments: 64–120 px partial anchors, always crossed or occluded by smaller layers.
- retain a narrow, irregular near-white outer edge; inside it, gaps are small and distributed rather than one central void.
- vertical transitions are normally more frequent than horizontal transitions because short horizontal hatch lines stack into tall irregular fields.

## Reference-conditioned generation

Use three or four individual archive frames. Select one density match, one palette match, one contrasting frame that carries the same multicolour substrate, and optionally one hatch/outline match. If no images can be attached, state that the result is a prompt-only interpretation and reject claims of close reconstruction.

## Common failure signatures

- **Textile or circuit-board look:** modules share one grid and similar cell sizes. Break the grid, vary fragment scale, and increase partial occlusion.
- **Theme monochrome:** blue, green-yellow, or earth-red replaces the archive palette. Restore the 65–75% base substrate and apply theme colour only locally.
- **Physical paper illustration:** beige fibres, grain, print wear, or watercolor edges appear. Return to a flat near-white digital field and hard raster edges.
- **Large clean icon:** moon, flower, boat, gate, or person becomes the composition. Split it into separated fragments, reduce it below 3%, and obscure it with later layers.
- **Low information field:** hard edge transition density falls below 11.5% or one empty region dominates. Add micro hatches and offset masks before increasing motif count.
- **Black slab:** near-black rises through large continuous masses. Keep black as short hatches and partial frames even when the overall ink proportion is correct.
