# 电商大促（`online_retailers`）

| 项 | 内容 |
|---|---|
| 模板 ID | `online_retailers` |
| 名称 | 电商大促 |
| 分类 | 活动营销 |
| 主色 | `#FF5D44` |
| 适用 | 亮橙红调，适合电商活动与转化内容 |
| 成品 HTML | `references/weixinhost/html/online_retailers.html` |
| 原文 Markdown | `references/weixinhost/md/online_retailers.md` |
| 体量 | 9,488 字符 · 39 个 section · 0 张表 · 0 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#333333` | 7 | 文字×7 |
| `#FFFDF8` | 5 | 底色×5 |
| `#FFFFFF` | 4 | 底色×1 / 文字×3 |
| `#D6402A` | 3 | 底色×3 |
| `RGBA(214,64,42,0.18)` | 3 | 描边×3 |
| `RGB(255, 93, 68)` | 1 | 底色×1 |
| `RGB(51, 51, 51)` | 1 | 文字×1 |
| `RGB(255, 201, 95)` | 1 | 底色×1 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 分区清楚，取用更直接
02. 先看需求，再选颜色
03. 下单前确认这些信息

## 套用方式

1. 读 `references/weixinhost/html/online_retailers.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
