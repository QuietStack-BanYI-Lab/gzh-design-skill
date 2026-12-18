# 情人节·信笺（`valentines_day`）

| 项 | 内容 |
|---|---|
| 模板 ID | `valentines_day` |
| 名称 | 情人节·信笺 |
| 分类 | 节日节气 |
| 主色 | `#C73659` |
| 适用 | 柔粉信笺风，适合情人节与浪漫礼赠 |
| 成品 HTML | `references/weixinhost/html/valentines_day.html` |
| 原文 Markdown | `references/weixinhost/md/valentines_day.md` |
| 体量 | 19,063 字符 · 53 个 section · 1 张表 · 2 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#F8D2DC` | 15 | 描边×15 |
| `#333333` | 14 | 文字×14 |
| `#C73659` | 8 | 底色×3 / 文字×5 |
| `#FFFFFF` | 7 | 底色×4 / 文字×3 |
| `#FFD6DF` | 4 | 底色×3 / 描边×1 |
| `#F2A7B8` | 3 | 描边×3 |
| `#F5A3B7` | 2 | 描边×2 |
| `#FFF5F7` | 2 | 底色×2 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 从一条慢节奏的散步路线开始
02. 找一间灯光柔和的小店坐下来
03. 一份轻松的约会准备清单

## 套用方式

1. 读 `references/weixinhost/html/valentines_day.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
