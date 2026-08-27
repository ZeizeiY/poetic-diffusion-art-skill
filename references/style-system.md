# Poetic Diffusion visual system

## Provenance

This specification is derived from the local poem generator v17 and a validated collection of 50 famous Chinese poem lines. The test collection contains 50 PNG works and 50 complete process videos in exhibition format 1 (1280 × 800); all 50 pairs passed filename, byte-count, PNG/WebM header, and SHA-256 integrity checks. Average end-to-end generation time was 28.41 seconds.

The reference assets in this skill are representative final frames from that collection. They are style references, not composition templates.

## Image grammar

The work is a dense computational palimpsest on a flat, nearly white digital field. It is not a simulation of paper grain, canvas, textile, or aged print. It combines:

- solid, irregular right-angled colour blocks;
- sparse black or coloured hatch fields;
- nested rectangular frames and partial corners;
- short rails, stepped bars, grids, barcode lines, weave fragments, and small square interruptions;
- near-white gaps that remain locally visible without making the overall canvas empty;
- zero to two partly hidden block-built semantic fragments introduced late.

The final frame must preserve contradictory states at once: noise and intention, opacity and openness, archive and computation, legibility and incomplete resolution. It should feel accumulated, not composed from a clean icon library.

## Five construction passes

1. **Seed + interrupt:** low-information pixel blocks, paper gaps, isolated heavy tones, fragmented rails.
2. **Perturb + mask:** overlapping hatches, frames, abrupt occlusions, local erasure, conflicting scales.
3. **Reconstruct + echo:** repeated structural fragments return with offsets; colour families become visible.
4. **Overlap + reveal:** clearer spatial clusters and partial semantic echoes emerge without removing earlier traces.
5. **Resolve + retain:** zero to two optional poem fragments may become stronger, while background noise, masks, and interruptions remain visible.

For motion, do not divide these into clean sequential wipes. Each pass should begin before the prior one finishes.

## Background balance

`solid` means filled archive-like colour blocks. `sparse` means line, hatch, frame, and open textures. Both must always appear. These ratios describe module types, not total canvas occupancy. The measured archive normally occupies 82–90% of the full frame.

| Theme | Solid | Sparse | Local tint strength |
|---|---:|---:|---:|
| abstract/default | 0.70 | 0.30 | 0.40 |
| night | 0.62 | 0.38 | 0.34 |
| water | 0.66 | 0.34 | 0.36 |
| spring | 0.74 | 0.26 | 0.43 |
| autumn | 0.78 | 0.22 | 0.46 |
| winter | 0.60 | 0.40 | 0.30 |
| dawn | 0.80 | 0.20 | 0.48 |
| joy | 0.84 | 0.16 | 0.52 |
| longing | 0.64 | 0.36 | 0.36 |
| sorrow | 0.62 | 0.38 | 0.34 |
| solitude | 0.58 | 0.42 | 0.28 |
| frontier | 0.82 | 0.18 | 0.48 |

When two themes are active, blend 74% primary with 26% secondary. Local tint is a weak event on selected modules, not a whole-frame filter. Every theme sits on the shared archive palette below.

## Shared archive palette

Keep the shared palette on 65–75% of colour-bearing modules in every image:

| Role | RGB | Hex |
|---|---|---|
| mineral yellow | 210,180,66 | `#D2B442` |
| archive green | 65,122,82 | `#417A52` |
| deep signal green | 43,116,82 | `#2B7452` |
| sage | 130,149,120 | `#829578` |
| muted brick | 170,111,81 | `#AA6F51` |
| oxide red | 141,81,68 | `#8D5144` |
| warm grey | 116,110,95 | `#746E5F` |
| charcoal | 31,40,33 | `#1F2821` |

Theme colours may bias 25–35% of modules. They must not replace the shared palette or produce a global colour cast.

## Palette roles

Use the six theme colours locally by role and proportion, not as equal full-frame swatches. RGB values are authoritative for the theme-biased 25–35% of modules only.

| Theme | Paper | Ink | Primary | Secondary | Accent | Soft |
|---|---|---|---|---|---|---|
| night / 月夜钴蓝 | 247,246,239 | 35,39,55 | 58,82,124 | 100,132,154 | 220,174,72 | 190,203,206 |
| water / 江海青碧 | 245,247,242 | 35,54,57 | 38,112,126 | 94,157,158 | 197,103,76 | 181,211,201 |
| spring / 春生新绿 | 248,247,239 | 43,55,42 | 61,126,77 | 134,167,92 | 202,85,72 | 204,215,162 |
| autumn / 秋野矿黄 | 248,245,236 | 59,49,37 | 174,117,55 | 205,166,78 | 137,63,55 | 213,198,151 |
| winter / 寒霜灰蓝 | 247,248,246 | 50,54,63 | 105,126,149 | 153,171,185 | 115,91,127 | 211,220,222 |
| dawn / 晨光朱砂 | 250,247,239 | 62,47,40 | 206,82,53 | 231,143,66 | 229,192,72 | 230,191,151 |
| joy / 欢悦信号 | 249,247,237 | 49,44,38 | 211,74,60 | 223,172,51 | 45,132,91 | 215,203,139 |
| longing / 遥思藕紫 | 248,245,241 | 54,45,57 | 130,87,125 | 171,120,137 | 66,112,117 | 211,188,193 |
| sorrow / 离愁黛青 | 247,246,241 | 42,49,51 | 56,84,84 | 102,126,119 | 139,79,72 | 187,199,188 |
| solitude / 空山留白 | 249,249,246 | 46,50,48 | 85,111,101 | 136,157,145 | 179,130,66 | 211,218,208 |
| frontier / 边塞土红 | 247,243,234 | 54,46,38 | 139,75,52 | 105,105,77 | 42,92,109 | 196,175,137 |
| abstract / 原作信号色 | 248,247,242 | 39,42,40 | 49,119,76 | 179,104,102 | 211,190,88 | 133,163,142 |

Keep near-black around 12–18% of the full frame, mainly as short hatches, partial frames, and broken rails. Avoid both black slabs and near-total removal of ink structure.

## Theme recognition

- night: 夜、月、星、暮、夕、暗、影、梦、灯、银河
- water: 水、江、河、湖、海、溪、泉、波、浪、流、舟、船、渔、桥
- spring: 春、花、草、柳、桃、梅、兰、芳、绿、翠、莺、燕
- autumn: 秋、黄、落、叶、雁、菊、桂、霜、暮、野
- winter: 冬、寒、冷、凉、冰、雪、霜、白、孤
- dawn: 日、阳、晴、明、光、照、晓、朝、晨、暖、红
- joy: 喜、欢、笑、乐、兴、佳、好、醉、舞、歌
- longing: 思、忆、念、怀、想、望、梦、归、乡、远、遥、寄
- sorrow: 悲、愁、伤、恨、泪、苦、离、别、残、断、难
- solitude: 孤、独、寂、静、空、闲、幽、隐、无、虚
- frontier: 边、塞、关、城、兵、征、马、旗、沙、漠、秦、汉

Choose at most two themes. If no theme is clear, use abstract rather than inventing a story.

Theme recognition is weighted rather than based on raw character counts. Strong concrete cues such as 月、雪、江、春、漠、关、秦、汉 outweigh ambiguous light or motion characters such as 明、光、日、落、野. Phrase bonuses resolve common poetic combinations: 明月 favours night, 寒江 favours water/winter, 落日 favours dawn-light, and 大漠／边关／长征 favour frontier. This prevents a single ambiguous character from replacing the poem's dominant image system.

## Semantic anchors

Semantic fragments are optional and should be recognizable only after attention: a crescent assembled from separated rectangular pixels, a river as offset horizontal bands, a mountain as interrupted stepped strata, a bird as an angular flight trace, a boat as a shallow broken block hull, or a flower as scattered square petals.

Do not use literal SVG clip-art, cartoon characters, readable Chinese glyph skeletons, emojis, faces, or smooth circles. The background must never become a repeated symbol field.

Semantic fragments together should occupy no more than 8% of the frame; each should remain below 3%. A moon is a broken rectangular crescent fragment, never a large disc. Keep the composition all-over and non-perspectival: no skyline, buildings, horizon, landscape, room, or foreground/background split. Preserve the flat near-white field as 11–16% distributed gaps and a narrow irregular outer edge, never as a coloured full-frame ground.

## Reference asset map

- `reference-01-night-moon.png`: pale night field, moon/frost vocabulary.
- `reference-02-fire-spring.png`: warm/high-energy field and dense solid modules.
- `reference-03-moon-water.png`: blended night and water palette.
- `reference-04-frontier.png`: earth-red frontier density and horizon pressure.
- `reference-05-autumn-night.png`: colder layered night/autumn interaction.
- `reference-06-water-spring.png`: softer water/spring balance.
- `reference-07-dense-growth.png`: highest-density dark/green micro-detail.
- `reference-08-quiet-autumn.png`: quieter yellow/green balance and distributed gaps.
- `reference-09-longing-purple.png`: purple/warm longing variation without losing the base palette.
- `reference-10-waterfall-blue.png`: high-motion blue/water variation with dense archive structure.
- `reference-11-abstract-signal.png`: theme-neutral multicolour balance.
- `reference-12-dawn-earth.png`: warm dawn/earth balance with strong yellow and brick.

Use three to four individual references per static generation, guided by `assets/reference-index.json`. Preserve their shared grammar while deriving composition from the new poem and deterministic seed. A contact sheet may support visual QA but must not be the only conditioning image.
