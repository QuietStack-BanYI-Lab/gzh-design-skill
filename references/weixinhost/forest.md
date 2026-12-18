# 森野（`forest`）

| 项 | 内容 |
|---|---|
| 模板 ID | `forest` |
| 名称 | 森野 |
| 分类 | 简约通用 |
| 主色 | `#4B684A` |
| 适用 | 沉静森绿，适合自然与可持续生活 |
| 成品 HTML | `references/weixinhost/html/forest.html` |
| 原文 Markdown | `references/weixinhost/md/forest.md` |
| 体量 | 9,583 字符 · 28 个 section · 0 张表 · 0 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#303A32` | 9 | 文字×9 |
| `RGBA(75, 104, 74, 0.18)` | 4 | 描边×4 |
| `#4B684A` | 3 | 文字×3 |
| `#FFFFFF` | 1 | 底色×1 |
| `RGBA(75, 104, 74, 0.11)` | 1 | 描边×1 |
| `RGBA(75, 104, 74, 0.035)` | 1 | 底色×1 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 先认识你的阳台
02. 观察，比频繁照料更重要
03. 让生长走进日常

## 套用方式

1. 读 `references/weixinhost/html/forest.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
