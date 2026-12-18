# 春节·剪纸（`spring_papercut`）

| 项 | 内容 |
|---|---|
| 模板 ID | `spring_papercut` |
| 名称 | 春节·剪纸 |
| 分类 | 节日节气 |
| 主色 | `#BE2F28` |
| 适用 | 朱砂剪纸门框，适合年俗与春节指南 |
| 成品 HTML | `references/weixinhost/html/spring_papercut.html` |
| 原文 Markdown | `references/weixinhost/md/spring_papercut.md` |
| 体量 | 29,658 字符 · 70 个 section · 1 张表 · 2 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#E8B4A6` | 16 | 描边×16 |
| `#3A2421` | 14 | 文字×14 |
| `#BE2F28` | 13 | 底色×1 / 文字×10 / 描边×2 |
| `#FBF5EA` | 5 | 底色×4 / 文字×1 |
| `#FFFFFF` | 3 | 底色×3 |
| `#8F1F1A` | 3 | 文字×3 |
| `#F5E9D6` | 3 | 底色×3 |
| `#FBE1D8` | 2 | 底色×2 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 年俗小科普：门上窗上的讲究
02. 新春手作课：带孩子剪一张窗花
03. 春节活动时间安排

## 套用方式

1. 读 `references/weixinhost/html/spring_papercut.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
