# 夏日·清凉（`summer`）

| 项 | 内容 |
|---|---|
| 模板 ID | `summer` |
| 名称 | 夏日·清凉 |
| 分类 | 节日节气 |
| 主色 | `#58B2FF` |
| 适用 | 晴空浅蓝，适合夏日活动与清爽内容 |
| 成品 HTML | `references/weixinhost/html/summer.html` |
| 原文 Markdown | `references/weixinhost/md/summer.md` |
| 体量 | 9,654 字符 · 36 个 section · 0 张表 · 0 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#333333` | 7 | 文字×7 |
| `RGB(255, 255, 255)` | 4 | 底色×3 / 文字×1 |
| `#1D6FB8` | 3 | 文字×3 |
| `RGB(88, 178, 255)` | 2 | 底色×2 |
| `RGB(187, 238, 255)` | 2 | 描边×2 |
| `#FFFFFF` | 1 | 底色×1 |
| `RGB(248, 253, 255)` | 1 | 底色×1 |
| `RGB(248, 224, 72)` | 1 | 底色×1 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 不急着抵达哪里
02. 看看夏天的小变化
03. 回家前，再坐一会儿

## 套用方式

1. 读 `references/weixinhost/html/summer.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
