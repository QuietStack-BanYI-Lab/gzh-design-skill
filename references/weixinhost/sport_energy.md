# 运动·能量（`sport_energy`）

| 项 | 内容 |
|---|---|
| 模板 ID | `sport_energy` |
| 名称 | 运动·能量 |
| 分类 | 活动营销 |
| 主色 | `#D2553F` |
| 适用 | 墨黑荧光绿，适合健身跑步与赛事报名 |
| 成品 HTML | `references/weixinhost/html/sport_energy.html` |
| 原文 Markdown | `references/weixinhost/md/sport_energy.md` |
| 体量 | 28,198 字符 · 71 个 section · 1 张表 · 4 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#1B1D22` | 24 | 底色×2 / 文字×17 / 描边×5 |
| `#E6E6E3` | 15 | 描边×15 |
| `#26282D` | 13 | 文字×13 |
| `#D2553F` | 11 | 文字×2 / 描边×9 |
| `#FFFFFF` | 7 | 底色×6 / 文字×1 |
| `#F4F4F2` | 7 | 底色×7 |
| `#FFD8CC` | 4 | 底色×4 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 为什么是夜跑
02. 本季训练计划
03. 报名与集合

## 套用方式

1. 读 `references/weixinhost/html/sport_energy.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
