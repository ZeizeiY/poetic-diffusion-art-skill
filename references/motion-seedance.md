# Motion direction for TapNow / Seedance-style models

## Motion objective

The video is not a moving finished poster. It is a visible computation in which information repeatedly appears, is interrupted, and re-forms. The viewer should feel an algorithm searching for the poem's image while retaining the manual, archival quality of the modules.

Default to 15 seconds, 16:10, one locked orthographic view, and a seamless full-canvas field. If the interface cannot output 16:10, keep all essential material inside a central 16:10 safe area and crop afterward.

## Timing for a 15-second result

- **0.0–3.0 s — seed + interrupt:** flat near-white digital field, scattered hard pixel blocks, isolated heavy tones, sparse rails and small hatch fragments. No readable motif.
- **2.2–6.0 s — perturb + mask:** new blocks arrive out of order; some earlier marks are partly occluded or erased; frames and hatches overlap at conflicting scales.
- **5.0–9.0 s — reconstruct + echo:** colour families and directional clusters emerge; fragments recur with offsets; density spreads across the whole field.
- **8.0–12.5 s — overlap + reveal:** semantic fragments begin to appear among the noise, then partially disappear behind later modules.
- **11.0–15.0 s — resolve + retain:** zero to two small poem fragments become partly readable without becoming icons; motion slows but never freezes completely; earlier noise and construction traces remain.

The overlaps are intentional. Never use five isolated scenes or a slideshow.

## Ready-to-paste text-to-video prompt

Replace bracketed values with the output of `scripts/build_prompt.py`.

```text
输入诗句：“[POEM]”。生成 15 秒、16:10 横向、固定正交机位的算法艺术过程视频。画面从平坦近白数字底 RGB(248,247,242) 开始，无纸纹、画布颗粒和做旧质感；由硬边、最近邻像素质感的实心不规则直角色块、阶梯矩形、断裂导轨、密集排线、嵌套框线、网格和条码短线交错累积。始终让矿物黄、档案绿、深信号绿、鼠尾草、砖红、氧化红、暖灰和炭黑组成 65–75% 的有色模块；[PRIMARY THEME]与[SECONDARY THEME]只局部影响其余 25–35%。色块与线性稀疏纹理比例约为 [SOLID]% : [SPARSE]%，禁止全画面统一滤镜。

0–3 秒先出现无明确意义的像素种子、重色与断裂信息；2.2–6 秒加入错序遮挡、局部擦除与不同尺度的线框；5–9 秒旧结构以偏移和残影方式重新出现，画面逐渐铺满；8–12.5 秒才可能隐约出现与诗句相关的[SEMANTIC MOTIFS]，它们要由分离的方形像素和阶梯块构成，并被后续模块部分遮挡；11–15 秒保持零到两个意象碎片，同时保留噪声、空隙和早期痕迹。所有意象总面积不超过画面 8%，单个不超过 3%。每一层与上一层交错重叠，不做整齐的阶段切换，不做单次由模糊到清晰的直线揭示。大量 3–28 px 的微小排线、断轨和阶梯块必须持续穿过较大模块；最终占用率保持 82–90%，近白间隙保持 11–16%，近黑短排线保持 12–18%。画面密集、平面、档案感强，呈现手工绘制模块与计算机程序共同生成的张力。

镜头完全固定，无推拉摇移，无景深，无三维空间；全程无文字、无字幕、无界面、无标注、无橙色扫描线。
```

## Ready-to-paste image-to-video prompt

When the interface accepts a still image, upload one newly generated final frame—not a reference asset from this skill—and use:

```text
把上传图像视为同一算法在第 15 秒的最终状态。反向推导并重演它的生成过程，但不要简单淡入、溶解或把整张图打散成粒子。固定镜头和画布边界，保持最终图像的像素硬边、色彩比例、纸底和模块词汇。

开始时只保留约 15% 的低信息像素种子、重色、断裂导轨和稀疏排线；随后多轮加入、遮挡、局部擦除、偏移回声与重建，让不规则实心色块、框线、网格、条码短线彼此交错。与诗句相关的意象碎片只能在后半段逐步出现，并由分离的方块和阶梯结构构成；总面积不超过 8%，单个不超过 3%，出现后仍会被新层短暂遮住，再重新显现。最后 2 秒接近上传图像，但不要完全静止，保留轻微局部更新和计算过程感。保持上传图像的档案基底色盘与近白间隙，不添加全局色罩、纸纹或画布颗粒。无镜头运动、无液体变形、无烟雾扩散、无三维翻转。
```

If the interface provides an end-frame mode, use the final artwork as the end frame. If it provides only ordinary image-to-video, use the same image as the visual reference and explicitly preserve its final composition.

## Negative prompt

```text
不要摄影写实，不要 3D，不要玻璃或金属质感，不要液体流动，不要烟雾云团，不要粒子爆炸，不要万花筒，不要镜头推拉摇移，不要景深，不要运动模糊，不要抗锯齿矢量曲线，不要圆形装饰，不要笑脸、卡通人物、emoji、图标库或清晰汉字轮廓，不要重复同一个符号，不要全局滤镜，不要单色偏色，不要整齐网格铺砖，不要纺织物、马赛克、城市平面图、建筑立面或电路板，不要物理纸张纹理、画布颗粒或做旧印刷，不要大面积纯黑块或中央空场，不要简单淡入淡出，不要一键由模糊变清晰，不要把最终图像当作一张纸进行旋转或折叠，不要文字、字幕、水印、界面和扫描线。
```

## Stability protocol

For comparison runs, keep poem, seed, duration, format, palette, texture ratio, prompt, negative prompt, and reference image fixed. Generate at least three variants with the same settings. Change only the model's variation seed when testing diversity.

Accept a result only when:

- the frame is covered by layered construction by the midpoint;
- semantic motifs first become noticeable after 50% of the duration;
- the final two seconds preserve subtle local activity;
- there is no global camera movement or global colour cast;
- the final frame could plausibly belong to the static reference set.
