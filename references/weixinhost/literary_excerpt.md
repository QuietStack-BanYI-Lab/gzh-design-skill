# 文艺书摘（`literary_excerpt`）

| 项 | 内容 |
|---|---|
| 模板 ID | `literary_excerpt` |
| 名称 | 文艺书摘 |
| 分类 | 人文干货 |
| 主色 | `#8C3B23` |
| 适用 | 暖纸双线框，适合书评影评与夜读叙事 |
| 成品 HTML | `references/weixinhost/html/literary_excerpt.html` |
| 原文 Markdown | `references/weixinhost/md/literary_excerpt.md` |
| 体量 | 18,006 字符 · 44 个 section · 1 张表 · 1 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#DFC4A6` | 18 | 描边×18 |
| `#3A2E28` | 14 | 文字×14 |
| `#8C3B23` | 7 | 文字×7 |
| `#B87B50` | 7 | 描边×7 |
| `#FFFFFF` | 6 | 底色×6 |
| `#92321C` | 6 | 底色×1 / 描边×5 |
| `#FBF6EC` | 6 | 底色×6 |
| `#5B4030` | 2 | 文字×2 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 好句子不是背出来的，是撞见自己的
02. 在故事里，看见另一种生活的可能
03. 不同心境的夜读书单搭配

## 套用方式

1. 读 `references/weixinhost/html/literary_excerpt.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
