# 干货笔记（`study_notes`）

| 项 | 内容 |
|---|---|
| 模板 ID | `study_notes` |
| 名称 | 干货笔记 |
| 分类 | 人文干货 |
| 主色 | `#4B6CB7` |
| 适用 | 几何蓝调，适合学习笔记与干货教程 |
| 成品 HTML | `references/weixinhost/html/study_notes.html` |
| 原文 Markdown | `references/weixinhost/md/study_notes.md` |
| 体量 | 17,424 字符 · 43 个 section · 1 张表 · 2 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#D5E3FA` | 15 | 描边×15 |
| `#333C4D` | 14 | 文字×14 |
| `#4B6CB7` | 8 | 文字×8 |
| `#FFFFFF` | 6 | 底色×6 |
| `#889FF7` | 6 | 描边×6 |
| `#7396E0` | 4 | 底色×2 / 描边×2 |
| `#F7FBFF` | 4 | 底色×4 |
| `#FFD68F` | 3 | 底色×1 / 描边×2 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 带着一个问题翻开书
02. 用自己的话重述核心框架
03. 把知识点转成行动清单

## 套用方式

1. 读 `references/weixinhost/html/study_notes.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
