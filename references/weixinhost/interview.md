# 人物专访（`interview`）

| 项 | 内容 |
|---|---|
| 模板 ID | `interview` |
| 名称 | 人物专访 |
| 分类 | 人文干货 |
| 主色 | `#A23E2F` |
| 适用 | 杂志引号问答块，适合人物故事与创始人访谈 |
| 成品 HTML | `references/weixinhost/html/interview.html` |
| 原文 Markdown | `references/weixinhost/md/interview.md` |
| 体量 | 18,190 字符 · 58 个 section · 1 张表 · 3 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#1F1D1B` | 16 | 文字×10 / 描边×6 |
| `#A23E2F` | 14 | 底色×5 / 文字×9 |
| `#E7DDCF` | 13 | 描边×13 |
| `#2E2B28` | 11 | 文字×11 |
| `#FFFFFF` | 3 | 底色×3 |
| `#8C857D` | 1 | 文字×1 |
| `#F6F0E8` | 1 | 底色×1 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 缘起：从一箱旧书开始
02. 经营：一家旧书店怎么活下去
03. 未来：想让更多街区有这样一个角落

## 套用方式

1. 读 `references/weixinhost/html/interview.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
