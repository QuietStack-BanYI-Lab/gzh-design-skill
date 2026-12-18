# 播客笔记（`podcast_notes`）

| 项 | 内容 |
|---|---|
| 模板 ID | `podcast_notes` |
| 名称 | 播客笔记 |
| 分类 | 人文干货 |
| 主色 | `#C64315` |
| 适用 | 炭黑橙声波风，适合播客文字稿与对谈 |
| 成品 HTML | `references/weixinhost/html/podcast_notes.html` |
| 原文 Markdown | `references/weixinhost/md/podcast_notes.md` |
| 体量 | 47,310 字符 · 78 个 section · 1 张表 · 6 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#E2DCD2` | 24 | 描边×24 |
| `#1E1F22` | 21 | 底色×6 / 文字×9 / 描边×6 |
| `#C64315` | 14 | 文字×13 / 描边×1 |
| `#2A2B2F` | 13 | 文字×13 |
| `#FFB088` | 5 | 文字×5 |
| `#FFFFFF` | 4 | 底色×4 |
| `#F3EFE8` | 4 | 底色×4 |
| `#FAF8F4` | 1 | 底色×1 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 本期时间轴
02. 核心对谈摘录
03. 本期提及与行动建议

## 套用方式

1. 读 `references/weixinhost/html/podcast_notes.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
