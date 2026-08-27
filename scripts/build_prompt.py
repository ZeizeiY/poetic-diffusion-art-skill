#!/usr/bin/env python3
"""Build deterministic static and motion prompts for Poetic Diffusion Art."""

from __future__ import annotations

import argparse
import hashlib
import json
import re


THEMES = {
    "night": {"name": "月夜钴蓝", "terms": "夜月星暮夕暗影梦灯银河", "colors": {"paper": [247, 246, 239], "ink": [35, 39, 55], "primary": [58, 82, 124], "secondary": [100, 132, 154], "accent": [220, 174, 72], "soft": [190, 203, 206]}, "solid": 0.62, "motifs": ["矩形像素月相", "暗色窗格", "稀疏星点"]},
    "water": {"name": "江海青碧", "terms": "水江河湖海溪泉波浪流舟船渔桥", "colors": {"paper": [245, 247, 242], "ink": [35, 54, 57], "primary": [38, 112, 126], "secondary": [94, 157, 158], "accent": [197, 103, 76], "soft": [181, 211, 201]}, "solid": 0.66, "motifs": ["错位水平水带", "浅块状舟影", "断裂河道"]},
    "spring": {"name": "春生新绿", "terms": "春花草柳桃梅兰芳绿翠莺燕", "colors": {"paper": [248, 247, 239], "ink": [43, 55, 42], "primary": [61, 126, 77], "secondary": [134, 167, 92], "accent": [202, 85, 72], "soft": [204, 215, 162]}, "solid": 0.74, "motifs": ["方块花簇", "阶梯枝条", "角状飞鸟轨迹"]},
    "autumn": {"name": "秋野矿黄", "terms": "秋黄落叶雁菊桂霜暮野", "colors": {"paper": [248, 245, 236], "ink": [59, 49, 37], "primary": [174, 117, 55], "secondary": [205, 166, 78], "accent": [137, 63, 55], "soft": [213, 198, 151]}, "solid": 0.78, "motifs": ["坠落叶块", "远行队列", "水平地层"]},
    "winter": {"name": "寒霜灰蓝", "terms": "冬寒冷凉冰雪霜白孤", "colors": {"paper": [247, 248, 246], "ink": [50, 54, 63], "primary": [105, 126, 149], "secondary": [153, 171, 185], "accent": [115, 91, 127], "soft": [211, 220, 222]}, "solid": 0.60, "motifs": ["碎雪像素", "冷色静止带", "留白空场"]},
    "dawn": {"name": "晨光朱砂", "terms": "日阳晴明光照晓朝晨暖红", "colors": {"paper": [250, 247, 239], "ink": [62, 47, 40], "primary": [206, 82, 53], "secondary": [231, 143, 66], "accent": [229, 192, 72], "soft": [230, 191, 151]}, "solid": 0.80, "motifs": ["方形日光核心", "断续地平线", "外扩光带"]},
    "joy": {"name": "欢悦信号", "terms": "喜欢笑乐兴佳好醉舞歌", "colors": {"paper": [249, 247, 237], "ink": [49, 44, 38], "primary": [211, 74, 60], "secondary": [223, 172, 51], "accent": [45, 132, 91], "soft": [215, 203, 139]}, "solid": 0.84, "motifs": ["上升阶梯", "错拍节律块", "高饱和信号点"]},
    "longing": {"name": "遥思藕紫", "terms": "思忆念怀想望梦归乡远遥寄", "colors": {"paper": [248, 245, 241], "ink": [54, 45, 57], "primary": [130, 87, 125], "secondary": [171, 120, 137], "accent": [66, 112, 117], "soft": [211, 188, 193]}, "solid": 0.64, "motifs": ["断续牵引线", "远距双簇", "归向路径"]},
    "sorrow": {"name": "离愁黛青", "terms": "悲愁伤恨泪苦离别残断难", "colors": {"paper": [247, 246, 241], "ink": [42, 49, 51], "primary": [56, 84, 84], "secondary": [102, 126, 119], "accent": [139, 79, 72], "soft": [187, 199, 188]}, "solid": 0.62, "motifs": ["断裂色带", "分离双块", "斜向雨纹"]},
    "solitude": {"name": "空山留白", "terms": "孤独寂静空闲幽隐无虚", "colors": {"paper": [249, 249, 246], "ink": [46, 50, 48], "primary": [85, 111, 101], "secondary": [136, 157, 145], "accent": [179, 130, 66], "soft": [211, 218, 208]}, "solid": 0.58, "motifs": ["偏置孤块", "不完整门框", "大尺度局部留白"]},
    "frontier": {"name": "边塞土红", "terms": "边塞关城兵征马旗沙漠秦汉", "colors": {"paper": [247, 243, 234], "ink": [54, 46, 38], "primary": [139, 75, 52], "secondary": [105, 105, 77], "accent": [42, 92, 109], "soft": [196, 175, 137]}, "solid": 0.82, "motifs": ["阶梯山体", "角状行进轨迹", "旗形信号块"]},
    "abstract": {"name": "原作信号色", "terms": "", "colors": {"paper": [248, 247, 242], "ink": [39, 42, 40], "primary": [49, 119, 76], "secondary": [179, 104, 102], "accent": [211, 190, 88], "soft": [133, 163, 142]}, "solid": 0.70, "motifs": ["断裂信号", "偏移框线", "阶梯色块"]},
}

FORMATS = {
    "16:10": {"label": "16:10 landscape", "size": [1280, 800]},
    "1:1": {"label": "1:1 square", "size": [1000, 1000]},
    "7m-wall": {"label": "7m × 4m wall", "size": [4488, 2565]},
}


def theme_score(poem: str, theme: dict) -> int:
    return sum(poem.count(character) for character in theme["terms"])


def select_themes(poem: str) -> list[str]:
    scored = [(theme_score(poem, theme), name) for name, theme in THEMES.items() if name != "abstract"]
    scored.sort(key=lambda item: (-item[0], item[1]))
    selected = [name for score, name in scored if score > 0][:2]
    return selected or ["abstract"]


def make_seed(poem: str, variant: int) -> str:
    return hashlib.sha256(f"{poem}|{variant}".encode("utf-8")).hexdigest()[:8].upper()


def safe_stem(poem: str, seed: str) -> str:
    stem = re.sub(r"[<>:\"/\\|?*\s，。！？；、,.!;：:（）()\[\]{}《》“”‘’]+", "-", poem)
    stem = stem.strip("-. ")[:32] or "未命名诗句"
    return f"{stem}_edition-{seed}"


def palette_text(theme: dict) -> str:
    return "，".join(f"{role}=RGB{tuple(value)}" for role, value in theme["colors"].items())


def build(poem: str, mode: str, format_id: str, duration: int, variant: int) -> dict:
    theme_ids = select_themes(poem)
    primary = THEMES[theme_ids[0]]
    secondary = THEMES[theme_ids[1]] if len(theme_ids) > 1 else primary
    secondary_weight = 0.26 if len(theme_ids) > 1 else 0.0
    solid = primary["solid"] + (secondary["solid"] - primary["solid"]) * secondary_weight
    sparse = 1.0 - solid
    seed = make_seed(poem, variant)
    fmt = FORMATS[format_id]
    motifs = list(dict.fromkeys(primary["motifs"] + secondary["motifs"]))[:3]
    theme_line = f"主主题 {theme_ids[0]} / {primary['name']}"
    if len(theme_ids) > 1:
        theme_line += f"，辅主题 {theme_ids[1]} / {secondary['name']}（26%）"
    ratio_line = f"实心模块 {solid * 100:.0f}%，稀疏线性模块 {sparse * 100:.0f}%"
    negative = (
        "不要摄影写实、3D、玻璃、金属、液体、烟雾、粒子爆炸、万花筒、镜头运动、景深、运动模糊、"
        "抗锯齿矢量曲线、圆形装饰、笑脸、卡通人物、emoji、图标库、清晰汉字轮廓、重复符号、"
        "全局滤镜、统一偏色、整齐网格铺砖、简单淡入淡出、文字、字幕、水印、界面、标注或橙色扫描线。"
    )
    static_prompt = (
        f"Use case: stylized-concept。为诗句“{poem}”生成一幅 {fmt['label']} 算法艺术作品，"
        f"尺寸比例 {fmt['size'][0]}×{fmt['size'][1]}，确定性种子 {seed}。{theme_line}。"
        f"主色角色：{palette_text(primary)}。{ratio_line}。"
        "在温暖近白纸底上铺满多层硬边最近邻像素模块：不规则直角色块、阶梯矩形、断裂导轨、密集排线、"
        "嵌套框线、网格、条码短线。纸底以 8–18% 分散的小空隙保留，不允许铺成蓝色、黄色或其他彩色底。"
        "保持无透视、无中心焦点的全覆盖抽象场：禁止城市、建筑、房间、地平线、风景和前中后景。最终静帧要同时保留"
        "五轮生成痕迹：种子与中断、扰动与遮罩、重建与回声、重叠与揭示、解析与保留。背景符号保持无明确含义；"
        f"仅在后半层留下 1–3 个由方块和阶梯构成的诗意锚点：{'、'.join(motifs)}。所有锚点总面积不超过画面的 12%，"
        "单个不超过 5%；月亮只能是断裂的矩形像素月相，不能是大圆盘。意象可辨但不做成图标，颜色只做局部模块变化，"
        "不使用全画面滤镜。无文字。"
    )
    motion_prompt = (
        f"输入诗句：“{poem}”。生成 {duration} 秒、{fmt['label']}、固定正交机位的算法艺术过程视频，"
        f"确定性种子 {seed}。{theme_line}；{ratio_line}。"
        "从温暖近白纸底开始：0–20% 时段只出现无明确意义的像素种子、重色、断裂导轨与稀疏排线；"
        "15–40% 时段加入错序遮挡、局部擦除和不同尺度线框；33–60% 时段让旧结构以偏移回声重现并逐渐铺满；"
        "53–83% 时段才隐约出现语义片段，同时继续被新层遮挡；73–100% 时段让 1–3 个诗意锚点逐渐明确但保留噪声、"
        f"空隙和早期痕迹。锚点为{'、'.join(motifs)}。各阶段相互交叠，不做整齐切换。硬边最近邻像素、平面印刷感、"
        "手绘档案模块与计算机程序共同生成；保持无透视的全覆盖抽象场，禁止城市、建筑、地平线和风景；"
        "语义锚点总面积不超过 12%，暖白纸底以分散空隙保留；无镜头运动，最终两秒仍有轻微局部更新。"
    )
    result = {
        "poem": poem,
        "variant": variant,
        "seed": seed,
        "format": {"id": format_id, **fmt},
        "duration_seconds": duration,
        "themes": theme_ids,
        "primary_palette": primary,
        "secondary_palette": secondary if len(theme_ids) > 1 else None,
        "background_ratio": {"solid": round(solid, 4), "sparse": round(sparse, 4)},
        "semantic_motifs": motifs,
        "filename_stem": safe_stem(poem, seed),
        "negative_prompt": negative,
    }
    if mode in ("static", "both"):
        result["static_prompt"] = static_prompt
    if mode in ("motion", "both"):
        result["motion_prompt"] = motion_prompt
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("poem", help="Chinese poem line or short phrase")
    parser.add_argument("--mode", choices=("static", "motion", "both"), default="both")
    parser.add_argument("--format", choices=tuple(FORMATS), default="16:10")
    parser.add_argument("--duration", type=int, default=15)
    parser.add_argument("--variant", type=int, default=0)
    args = parser.parse_args()
    if not args.poem.strip():
        parser.error("poem must not be empty")
    if args.duration < 4 or args.duration > 60:
        parser.error("duration must be between 4 and 60 seconds")
    print(json.dumps(build(args.poem.strip(), args.mode, args.format, args.duration, args.variant), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
