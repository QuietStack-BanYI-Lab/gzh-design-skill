# 端午·粽叶（`dragon_boat`）

| 项 | 内容 |
|---|---|
| 模板 ID | `dragon_boat` |
| 名称 | 端午·粽叶 |
| 分类 | 节日节气 |
| 主色 | `#2A7249` |
| 适用 | 粽叶青绿细框，适合端午祝福与民俗 |
| 成品 HTML | `references/weixinhost/html/dragon_boat.html` |
| 原文 Markdown | `references/weixinhost/md/dragon_boat.md` |
| 体量 | 18,714 字符 · 52 个 section · 1 张表 · 1 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#D5E6D9` | 15 | 描边×15 |
| `#333333` | 14 | 文字×14 |
| `#FFFFFF` | 8 | 底色×8 |
| `#2A7249` | 7 | 文字×7 |
| `#6E9C76` | 5 | 描边×5 |
| `#A4C96C` | 3 | 描边×3 |
| `#A9D1B3` | 2 | 描边×2 |
| `#F5FAF6` | 2 | 底色×2 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 先把仲夏的清香请进家门
02. 甜咸不争高下，热气腾腾才对味
03. 一份舒缓的端午假日安排

## 套用方式

1. 读 `references/weixinhost/html/dragon_boat.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
