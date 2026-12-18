# 腊八·粥香（`laba`）

| 项 | 内容 |
|---|---|
| 模板 ID | `laba` |
| 名称 | 腊八·粥香 |
| 分类 | 节日节气 |
| 主色 | `#9B3026` |
| 适用 | 枣红八宝，适合腊八习俗与施粥活动 |
| 成品 HTML | `references/weixinhost/html/laba.html` |
| 原文 Markdown | `references/weixinhost/md/laba.md` |
| 体量 | 27,252 字符 · 60 个 section · 1 张表 · 6 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#D4A86A` | 17 | 描边×17 |
| `#3B2820` | 15 | 文字×15 |
| `#9B3026` | 12 | 底色×4 / 文字×8 |
| `#6A2018` | 10 | 文字×10 |
| `#F8E1C9` | 6 | 底色×6 |
| `#FFFFFF` | 3 | 底色×3 |
| `#F6E9D2` | 3 | 底色×3 |
| `#FBF4E6` | 3 | 底色×3 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 一碗腊八粥里的讲究
02. 社区腊八施粥，邀你来尝一碗
03. 施粥安排一览

## 套用方式

1. 读 `references/weixinhost/html/laba.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
