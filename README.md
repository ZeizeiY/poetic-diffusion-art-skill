# Poetic Diffusion Art Skill

一个用于生成“诗意扩散”静态图像与动态视频提示词的 Codex Skill。它把中文诗句解析为主题、配色、实心／稀疏模块比例和后段语义意象，并保持统一的像素模块算法艺术语言。

## 视觉规则

- 16:10 的密集全幅像素模块构图
- 五轮交错叠加：噪声、组织、聚类、意象显现、回覆与收束
- 实心色块与稀疏线框按诗意自动配比
- 意象只在后段出现，并控制为画面中的小比例碎片
- 避免建筑天际线、透视场景、卡通符号和全局偏色滤镜
- 支持静态生成，以及 TapNow／Seedance 等视频模型的动态提示词

## 目录

```text
poetic-diffusion-art-skill/
├── SKILL.md
├── agents/
├── assets/                 # 六张风格参考图
├── references/
│   ├── style-system.md     # 静态视觉系统
│   └── motion-seedance.md  # 动态生成规范
└── scripts/
    └── build_prompt.py     # 确定性提示词生成器
```

## 使用

```bash
python scripts/build_prompt.py "春江潮水连海平，海上明月共潮生。" --mode both --format 16:10 --duration 15 --variant 0
```

输入和 `variant` 相同时，主题参数与种子保持一致；修改 `variant` 可得到同一诗句的另一组确定性变化。

在 Codex 中使用时，将整个目录复制到个人 Skills 目录，然后以 `$poetic-diffusion-art` 调用。

## 参考素材

`assets/` 中的图像用于约束视觉风格，不作为逐像素复制目标。生成时应选择少量与诗句主题相符的参考图，并继续遵守 `SKILL.md` 中的意象面积、留白与负面约束。

## 授权状态

此仓库目前未附带开源许可证。在许可证确定前，不应默认获得复制、再发布或商业使用权。
