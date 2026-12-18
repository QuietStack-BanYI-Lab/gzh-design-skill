# 清爽（`fresh`）

| 项 | 内容 |
|---|---|
| 模板 ID | `fresh` |
| 名称 | 清爽 |
| 分类 | 简约通用 |
| 主色 | `#0D806F` |
| 适用 | 清透青绿，适合生活与日常分享 |
| 成品 HTML | `references/weixinhost/html/fresh.html` |
| 原文 Markdown | `references/weixinhost/md/fresh.md` |
| 体量 | 9,205 字符 · 33 个 section · 0 张表 · 0 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#333333` | 9 | 文字×9 |
| `RGBA(13, 128, 111, 0.035)` | 4 | 底色×4 |
| `#FFFFFF` | 1 | 底色×1 |
| `RGBA(13, 128, 111, 0.11)` | 1 | 描边×1 |
| `RGBA(0,0,0,0.66)` | 1 | 文字×1 |
| `RGBA(0,0,0,0.68)` | 1 | 文字×1 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 从最容易的一件事开始
02. 不必把空闲填满
03. 把习惯放在顺手的位置

## 套用方式

1. 读 `references/weixinhost/html/fresh.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
