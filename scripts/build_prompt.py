#!/usr/bin/env python3
"""Build deterministic static and motion prompts for Poetic Diffusion Art."""

from __future__ import annotations

import argparse
import hashlib
import json
import re


THEMES = {
    "night": {"name": "月夜钴蓝", "terms": "夜月星暮夕暗影梦灯银河", "colors": {"paper": [247, 246, 239], "ink": [35, 39, 55], "primary": [58, 82, 124], "secondary": [100, 132, 154], "accent": [220, 174, 72], "soft": [190, 203, 206]}, "solid": 0.62, "motifs": ["矩形像素月相", "偏置暗框", "稀疏星点"]},
    "water": {"name": "江海青碧", "terms": "水江河湖海溪泉波浪流舟船渔桥", "colors": {"paper": [245, 247, 242], "ink": [35, 54, 57], "primary": [38, 112, 126], "secondary": [94, 157, 158], "accent": [197, 103, 76], "soft": [181, 211, 201]}, "solid": 0.66, "motifs": ["错位水平水带", "浅块状舟影", "断裂河道"]},
    "spring": {"name": "春生新绿", "terms": "春花草柳桃梅兰芳绿翠莺燕", "colors": {"paper": [248, 247, 239], "ink": [43, 55, 42], "primary": [61, 126, 77], "secondary": [134, 167, 92], "accent": [202, 85, 72], "soft": [204, 215, 162]}, "solid": 0.74, "motifs": ["方块花簇", "阶梯枝条", "角状飞鸟轨迹"]},
    "autumn": {"name": "秋野矿黄", "terms": "秋黄落叶雁菊桂霜暮野", "colors": {"paper": [248, 245, 236], "ink": [59, 49, 37], "primary": [174, 117, 55], "secondary": [205, 166, 78], "accent": [137, 63, 55], "soft": [213, 198, 151]}, "solid": 0.78, "motifs": ["坠落叶块", "远行队列", "水平错层条带"]},
    "winter": {"name": "寒霜灰蓝", "terms": "冬寒冷凉冰雪霜白孤", "colors": {"paper": [247, 248, 246], "ink": [50, 54, 63], "primary": [105, 126, 149], "secondary": [153, 171, 185], "accent": [115, 91, 127], "soft": [211, 220, 222]}, "solid": 0.60, "motifs": ["碎雪像素", "冷色静止带", "碎片化冷色间隙"]},
    "dawn": {"name": "晨光朱砂", "terms": "日阳晴明光照晓朝晨暖红", "colors": {"paper": [250, 247, 239], "ink": [62, 47, 40], "primary": [206, 82, 53], "secondary": [231, 143, 66], "accent": [229, 192, 72], "soft": [230, 191, 151]}, "solid": 0.80, "motifs": ["方形日光核心", "错位水平光带", "外扩光带"]},
    "joy": {"name": "欢悦信号", "terms": "喜欢笑乐兴佳好醉舞歌", "colors": {"paper": [249, 247, 237], "ink": [49, 44, 38], "primary": [211, 74, 60], "secondary": [223, 172, 51], "accent": [45, 132, 91], "soft": [215, 203, 139]}, "solid": 0.84, "motifs": ["上升阶梯", "错拍节律块", "高饱和信号点"]},
    "longing": {"name": "遥思藕紫", "terms": "思忆念怀想望梦归乡远遥寄", "colors": {"paper": [248, 245, 241], "ink": [54, 45, 57], "primary": [130, 87, 125], "secondary": [171, 120, 137], "accent": [66, 112, 117], "soft": [211, 188, 193]}, "solid": 0.64, "motifs": ["断续牵引线", "远距双簇", "归向路径"]},
    "sorrow": {"name": "离愁黛青", "terms": "悲愁伤恨泪苦离别残断难", "colors": {"paper": [247, 246, 241], "ink": [42, 49, 51], "primary": [56, 84, 84], "secondary": [102, 126, 119], "accent": [139, 79, 72], "soft": [187, 199, 188]}, "solid": 0.62, "motifs": ["断裂色带", "分离双块", "斜向雨纹"]},
    "solitude": {"name": "空山留白", "terms": "孤独寂静空闲幽隐无虚", "colors": {"paper": [249, 249, 246], "ink": [46, 50, 48], "primary": [85, 111, 101], "secondary": [136, 157, 145], "accent": [179, 130, 66], "soft": [211, 218, 208]}, "solid": 0.58, "motifs": ["偏置孤块", "不完整门框", "分散纸底裂隙"]},
    "frontier": {"name": "边塞土红", "terms": "边塞关城兵征马旗沙漠秦汉", "colors": {"paper": [247, 243, 234], "ink": [54, 46, 38], "primary": [139, 75, 52], "secondary": [105, 105, 77], "accent": [42, 92, 109], "soft": [196, 175, 137]}, "solid": 0.82, "motifs": ["阶梯山体", "角状行进轨迹", "旗形信号块"]},
    "abstract": {"name": "原作信号色", "terms": "", "colors": {"paper": [248, 247, 242], "ink": [39, 42, 40], "primary": [49, 119, 76], "secondary": [179, 104, 102], "accent": [211, 190, 88], "soft": [133, 163, 142]}, "solid": 0.70, "motifs": ["断裂信号", "偏移框线", "阶梯色块"]},
}

FORMATS = {
    "16:10": {"label": "16:10 landscape", "size": [1280, 800]},
    "1:1": {"label": "1:1 square", "size": [1000, 1000]},
    "7m-wall": {"label": "7m × 4m wall", "size": [4488, 2565]},
}

ARCHIVE_BASE_PALETTE = {
    "mineral_yellow": [210, 180, 66],
    "archive_green": [65, 122, 82],
    "deep_signal_green": [43, 116, 82],
    "sage": [130, 149, 120],
    "muted_brick": [170, 111, 81],
    "oxide_red": [141, 81, 68],
    "warm_grey": [116, 110, 95],
    "charcoal": [31, 40, 33],
}

FIDELITY_TARGETS = {
    "occupied_fraction": [0.82, 0.90],
    "near_white_gap_fraction": [0.10, 0.18],
    "near_black_fraction": [0.11, 0.21],
    "saturated_fraction": [0.30, 0.62],
    "hard_edge_fraction": [0.115, 0.185],
    "archive_base_share_of_colored_modules": [0.65, 0.75],
    "theme_share_of_colored_modules": [0.25, 0.35],
    "semantic_anchor_total_max": 0.08,
    "semantic_anchor_individual_max": 0.03,
}

REFERENCE_BY_THEME = {
    "night": ["reference-05-autumn-night.png", "reference-09-longing-purple.png", "reference-03-moon-water.png"],
    "water": ["reference-03-moon-water.png", "reference-06-water-spring.png", "reference-10-waterfall-blue.png"],
    "spring": ["reference-02-fire-spring.png", "reference-07-dense-growth.png", "reference-08-quiet-autumn.png"],
    "autumn": ["reference-05-autumn-night.png", "reference-08-quiet-autumn.png", "reference-01-night-moon.png"],
    "winter": ["reference-08-quiet-autumn.png", "reference-01-night-moon.png", "reference-05-autumn-night.png"],
    "dawn": ["reference-12-dawn-earth.png", "reference-01-night-moon.png", "reference-04-frontier.png"],
    "joy": ["reference-02-fire-spring.png", "reference-12-dawn-earth.png", "reference-11-abstract-signal.png"],
    "longing": ["reference-09-longing-purple.png", "reference-01-night-moon.png", "reference-05-autumn-night.png"],
    "sorrow": ["reference-09-longing-purple.png", "reference-05-autumn-night.png", "reference-08-quiet-autumn.png"],
    "solitude": ["reference-08-quiet-autumn.png", "reference-09-longing-purple.png", "reference-11-abstract-signal.png"],
    "frontier": ["reference-04-frontier.png", "reference-12-dawn-earth.png", "reference-11-abstract-signal.png"],
    "abstract": ["reference-11-abstract-signal.png", "reference-07-dense-growth.png", "reference-08-quiet-autumn.png"],
}

TERM_WEIGHTS = {
    "night": {"夜": 3.5, "月": 3.0, "星": 2.5, "暮": 1.0, "夕": 2.0, "暗": 2.0, "影": 1.5, "梦": 1.0, "灯": 2.0, "银": 1.0},
    "water": {"水": 3.0, "江": 3.0, "河": 3.0, "湖": 4.0, "海": 4.0, "溪": 4.0, "泉": 4.0, "波": 3.0, "浪": 3.0, "流": 2.0, "舟": 3.0, "船": 3.0, "渔": 2.0, "桥": 1.5},
    "spring": {"春": 4.0, "花": 2.0, "草": 2.0, "柳": 3.0, "桃": 3.0, "梅": 3.0, "兰": 2.5, "芳": 1.5, "绿": 1.0, "翠": 2.0, "莺": 3.0, "燕": 3.0},
    "autumn": {"秋": 4.0, "黄": 1.0, "落": 1.2, "叶": 2.5, "雁": 3.0, "菊": 3.0, "桂": 3.0, "霜": 2.0, "暮": 1.0, "野": 0.8},
    "winter": {"冬": 4.0, "寒": 3.5, "冷": 3.0, "凉": 1.5, "冰": 4.0, "雪": 4.0, "霜": 3.0, "白": 0.5, "孤": 0.8},
    "dawn": {"日": 1.0, "阳": 3.0, "晴": 2.5, "明": 0.8, "光": 0.8, "照": 1.5, "晓": 4.0, "朝": 3.0, "晨": 4.0, "暖": 1.5, "红": 0.5},
    "joy": {"喜": 3.0, "欢": 3.0, "笑": 2.5, "乐": 2.5, "兴": 2.0, "佳": 1.0, "好": 0.8, "醉": 2.0, "舞": 2.0, "歌": 2.0},
    "longing": {"思": 3.0, "忆": 3.0, "念": 3.0, "怀": 2.5, "想": 2.0, "望": 2.0, "梦": 1.5, "归": 3.0, "乡": 3.0, "远": 1.5, "遥": 2.5, "寄": 2.5},
    "sorrow": {"悲": 3.5, "愁": 3.5, "伤": 3.0, "恨": 3.0, "泪": 3.0, "苦": 2.5, "离": 2.0, "别": 2.0, "残": 2.0, "断": 1.5, "难": 2.0},
    "solitude": {"孤": 3.5, "独": 3.5, "寂": 3.5, "静": 2.5, "空": 2.0, "闲": 2.0, "幽": 3.0, "隐": 2.5, "无": 0.5, "虚": 1.5},
    "frontier": {"边": 2.5, "塞": 4.0, "关": 4.0, "城": 2.0, "兵": 3.0, "征": 3.0, "马": 2.0, "旗": 3.0, "沙": 2.5, "漠": 4.0, "秦": 4.0, "汉": 4.0},
}

PHRASE_BONUSES = {
    "night": {"明月": 3.0, "银河": 4.0, "月夜": 3.0},
    "water": {"寒江": 2.0, "黄河": 2.0, "清泉": 2.0},
    "spring": {"春眠": 2.0, "春风": 2.0},
    "winter": {"寒江": 2.0, "霜满": 2.0},
    "dawn": {"落日": 3.0, "朝阳": 3.0},
    "frontier": {"大漠": 3.0, "边关": 3.0, "长征": 3.0},
}


def theme_score(poem: str, theme: dict) -> float:
    theme_id = next((name for name, candidate in THEMES.items() if candidate is theme), "abstract")
    weights = TERM_WEIGHTS.get(theme_id, {})
    score = sum(poem.count(character) * weights.get(character, 1.0) for character in theme["terms"])
    score += sum(poem.count(phrase) * bonus for phrase, bonus in PHRASE_BONUSES.get(theme_id, {}).items())
    return score


def select_themes(poem: str) -> list[str]:
    scored = [(theme_score(poem, theme), name) for name, theme in THEMES.items() if name != "abstract"]
    scored.sort(key=lambda item: (-item[0], item[1]))
    selected = [name for score, name in scored if score >= 1.5][:2]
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
    reference_candidates = REFERENCE_BY_THEME[theme_ids[0]] + (
        REFERENCE_BY_THEME[theme_ids[1]][:2] if len(theme_ids) > 1 else []
    )
    reference_files = list(dict.fromkeys(reference_candidates))[:4]
    theme_line = f"主主题 {theme_ids[0]} / {primary['name']}"
    if len(theme_ids) > 1:
        theme_line += f"，辅主题 {theme_ids[1]} / {secondary['name']}（26%）"
    ratio_line = f"实心模块 {solid * 100:.0f}%，稀疏线性模块 {sparse * 100:.0f}%"
    negative = (
        "不要摄影写实、3D、玻璃、金属、液体、烟雾、粒子爆炸、万花筒、镜头运动、景深、运动模糊、"
        "抗锯齿矢量曲线、圆形装饰、笑脸、卡通人物、emoji、图标库、清晰汉字轮廓、重复符号、"
        "全局滤镜、统一偏色、整齐网格铺砖、纺织物、马赛克、城市平面图、建筑立面、电路板、物理纸张纹理、"
        "画布颗粒、做旧印刷、大面积纯黑块、大面积空白中心、简单淡入淡出、文字、字幕、水印、界面、标注或橙色扫描线。"
    )
    static_prompt = (
        f"Use case: stylized-concept。为诗句“{poem}”生成一幅 {fmt['label']} 算法艺术作品，"
        f"尺寸比例 {fmt['size'][0]}×{fmt['size'][1]}，确定性种子 {seed}。{theme_line}。"
        f"主题局部色角色：{palette_text(primary)}。{ratio_line}。"
        "这不是通用像素画，也不是纺织、马赛克、城市图或电路板。使用平坦的近白数字底 RGB(248,247,242)，无纸纹和画布颗粒。"
        "画面占用率保持 82–90%，近白只以 11–16% 的细碎间隙和狭窄不规则外缘出现，绝不留下大片中央空场。"
        "所有作品先保留原作档案基底色盘：矿物黄 #D2B442、档案绿 #417A52、深信号绿 #2B7452、鼠尾草 #829578、"
        "砖红 #AA6F51、氧化红 #8D5144、暖灰 #746E5F、炭黑 #1F2821；它们占有色模块的 65–75%。"
        "诗歌主题色只影响其余 25–35% 的局部模块；至少同时出现五种色彩角色，任何单一色系不得统治全画面。"
        "以多层硬边最近邻栅格碎片铺满画面：3–10 px 的短排线、条码、断轨和中断约 35–45%；10–28 px 的阶梯色块和裁切矩形约 35–45%；"
        "28–64 px 的色块、框线和遮罩约 12–20%；64–120 px 的较大碎片不超过 8%，且必须被小尺度层穿过和遮挡。"
        "近黑结构占全画面 12–18%，主要作为短排线、局部框和断裂导轨，连续纯黑块不得超过画面 2%。"
        "保持无透视、无中心焦点的全覆盖抽象场：禁止城市、建筑、房间、地平线、风景和前中后景。最终静帧同时保留"
        "五轮生成痕迹：种子与中断、扰动与遮罩、重建与回声、重叠与揭示、解析与保留。背景符号保持无明确含义；"
        f"可选择不出现意象，或仅在后半层留下 1–2 个由分离方块构成的候选诗意碎片：{'、'.join(motifs)}。所有意象总面积不超过 8%，"
        "单个不超过 3%，并继续被后层遮挡；月亮只能是断裂的矩形像素片段，不能是大圆盘。无文字。"
    )
    motion_prompt = (
        f"输入诗句：“{poem}”。生成 {duration} 秒、{fmt['label']}、固定正交机位的算法艺术过程视频，"
        f"确定性种子 {seed}。{theme_line}；{ratio_line}。原作档案基底色盘始终占有色模块 65–75%，主题色只局部影响 25–35%。"
        "从平坦近白数字底 RGB(248,247,242) 开始，不出现纸纹、画布颗粒或全局色罩：0–20% 时段只出现无明确意义的微型像素种子、重色、断裂导轨与稀疏排线；"
        "15–40% 时段加入错序遮挡、局部擦除和不同尺度线框；33–60% 时段让旧结构以偏移回声重现并逐渐铺满；"
        "53–83% 时段才可能隐约出现语义碎片，同时继续被新层遮挡；73–100% 时段保持零到两个诗意碎片可辨并保留噪声、"
        f"空隙和早期痕迹。候选碎片为{'、'.join(motifs)}。各阶段相互交叠，不做整齐切换。大量 3–28 px 微小模块持续穿过较大色块，"
        "硬边最近邻像素、平面数字栅格、手绘档案模块与计算机程序共同生成；保持无透视的全覆盖抽象场，禁止城市、建筑、地平线和风景；"
        "画面占用率最终保持 82–90%，近黑短排线保持 12–18%，语义碎片总面积不超过 8%；无镜头运动，最终两秒仍有轻微局部更新。"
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
        "archive_base_palette": ARCHIVE_BASE_PALETTE,
        "background_ratio": {"solid": round(solid, 4), "sparse": round(sparse, 4)},
        "semantic_motifs": motifs,
        "reference_files": reference_files,
        "fidelity_targets": FIDELITY_TARGETS,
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
