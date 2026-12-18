# 新中式·山水（`ink_landscape`）

| 项 | 内容 |
|---|---|
| 模板 ID | `ink_landscape` |
| 名称 | 新中式·山水 |
| 分类 | 人文干货 |
| 主色 | `#2F4440` |
| 适用 | 水墨远山朱印，适合国风品牌与文化非遗 |
| 成品 HTML | `references/weixinhost/html/ink_landscape.html` |
| 原文 Markdown | `references/weixinhost/md/ink_landscape.md` |
| 体量 | 22,176 字符 · 58 个 section · 1 张表 · 4 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#E4DCC9` | 15 | 描边×15 |
| `#33403D` | 13 | 文字×13 |
| `#2F4440` | 11 | 文字×8 / 描边×3 |
| `#B23A2E` | 10 | 文字×10 |
| `#B08D57` | 2 | 描边×2 |
| `#FBF8F1` | 1 | 底色×1 |
| `#FFFFFF` | 1 | 底色×1 |
| `#F4EFE3` | 1 | 底色×1 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 一叶之始：寻茶于高山云雾
02. 四季茶单
03. 茶室雅集邀约

## 套用方式

1. 读 `references/weixinhost/html/ink_landscape.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
