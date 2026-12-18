# 暖叙（`warm_story`）

| 项 | 内容 |
|---|---|
| 模板 ID | `warm_story` |
| 名称 | 暖叙 |
| 分类 | 简约通用 |
| 主色 | `#A64F61` |
| 适用 | 莓果暖调，适合人物与情绪故事 |
| 成品 HTML | `references/weixinhost/html/warm_story.html` |
| 原文 Markdown | `references/weixinhost/md/warm_story.md` |
| 体量 | 6,660 字符 · 23 个 section · 0 张表 · 0 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#40363A` | 9 | 文字×9 |
| `#A64F61` | 6 | 文字×3 / 描边×3 |
| `RGBA(166, 79, 97, 0.18)` | 3 | 描边×3 |
| `#FFFFFF` | 1 | 底色×1 |
| `RGBA(166, 79, 97, 0.035)` | 1 | 底色×1 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 第一位客人
02. 把手艺分享出去
03. 留给下一个周三

## 套用方式

1. 读 `references/weixinhost/html/warm_story.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
