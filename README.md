# Poetic Diffusion Art Skill

一个用于生成“诗意扩散”静态图像与动态视频提示词的 Codex Skill。它以 50 张展览版原作为校准集，把中文诗句解析为主题、局部配色、实心／稀疏模块比例和后段语义意象，并用可测量的视觉阈值约束生成结果。

## 视觉规则

- 16:10 的密集全幅像素模块构图
- 五轮交错叠加：噪声、组织、聚类、意象显现、回覆与收束
- 实心色块与稀疏线框按诗意自动配比
- 固定档案基底色盘占有色模块 65–75%，诗歌主题色仅局部影响 25–35%
- 画面占用率 82–90%，近白碎片间隙 11–16%，近黑短排线 12–18%
- 意象只在后段出现，并控制为画面中的小比例碎片
- 避免建筑天际线、纺织／马赛克／电路板外观、纸张颗粒、卡通符号和全局偏色滤镜
- 支持静态生成，以及 TapNow／Seedance 等视频模型的动态提示词

## 目录

```text
poetic-diffusion-art-skill/
├── SKILL.md
├── agents/
├── assets/                 # 十二张原作参考图与主题索引
├── references/
│   ├── style-system.md     # 静态视觉系统
│   ├── fidelity-calibration.md # 50 张原作的量化校准带
│   └── motion-seedance.md  # 动态生成规范
└── scripts/
    ├── build_prompt.py     # 确定性提示词生成器
    └── check_fidelity.py   # 生成图像偏移检查器
```

## 使用

```bash
python scripts/build_prompt.py "春江潮水连海平，海上明月共潮生。" --mode both --format 16:10 --duration 15 --variant 0
```

输入和 `variant` 相同时，主题参数与种子保持一致；修改 `variant` 可得到同一诗句的另一组确定性变化。

生成静态图后，可用下面的命令检查它是否明显偏离原作的密度、留白、黑色量、饱和色比例和硬边频率：

```bash
python scripts/check_fidelity.py path/to/generated.png
```

指标通过仍不等于视觉完成；还要对照参考图检查模块语法、构图关系和意象克制程度。

在 Codex 中使用时，将整个目录复制到个人 Skills 目录，然后以 `$poetic-diffusion-art` 调用。

## 参考素材

`assets/` 中的图像用于约束视觉风格，不作为逐像素复制目标。静态生成时根据 `assets/reference-index.json` 选择 3–4 张独立参考图：一张匹配密度、一张匹配色彩、一张保持共同语法的反差样本；不要只用接触表作为条件图。

## 授权状态

此仓库目前未附带开源许可证。在许可证确定前，不应默认获得复制、再发布或商业使用权。
