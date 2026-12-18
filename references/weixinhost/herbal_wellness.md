# 本草养生（`herbal_wellness`）

| 项 | 内容 |
|---|---|
| 模板 ID | `herbal_wellness` |
| 名称 | 本草养生 |
| 分类 | 生活种草 |
| 主色 | `#3D5A3E` |
| 适用 | 艾草绿宣纸风，适合中医养生与节气食疗 |
| 成品 HTML | `references/weixinhost/html/herbal_wellness.html` |
| 原文 Markdown | `references/weixinhost/md/herbal_wellness.md` |
| 体量 | 25,919 字符 · 63 个 section · 1 张表 · 5 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#DDD4C2` | 19 | 描边×19 |
| `#31382E` | 17 | 文字×17 |
| `#3D5A3E` | 15 | 文字×10 / 描边×5 |
| `#9E5B24` | 12 | 文字×11 / 描边×1 |
| `#F2ECE0` | 7 | 底色×7 |
| `#FAF6ED` | 1 | 底色×1 |
| `#FFFFFF` | 1 | 底色×1 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 三款冬季常备茶方
02. 选材与冲泡要点
03. 一周温和调养清单

## 套用方式

1. 读 `references/weixinhost/html/herbal_wellness.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
