# 经典（`default`）

| 项 | 内容 |
|---|---|
| 模板 ID | `default` |
| 名称 | 经典 |
| 分类 | 简约通用 |
| 主色 | `#1F5EA8` |
| 适用 | 稳重蓝调，适合大多数通用文章 |
| 成品 HTML | `references/weixinhost/html/default.html` |
| 原文 Markdown | `references/weixinhost/md/default.md` |
| 体量 | 10,375 字符 · 42 个 section · 0 张表 · 1 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#333333` | 9 | 文字×9 |
| `#1F5EA8` | 9 | 底色×1 / 文字×7 / 描边×1 |
| `RGBA(31, 94, 168, 0.035)` | 5 | 底色×5 |
| `#5C6470` | 2 | 文字×2 |
| `#FFFFFF` | 1 | 底色×1 |
| `RGBA(31, 94, 168, 0.11)` | 1 | 描边×1 |
| `RGBA(31, 94, 168, 0.075)` | 1 | 底色×1 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 先写结论，再讲过程
02. 把问题写成可协作的事项
03. 最后列出下周计划

## 套用方式

1. 读 `references/weixinhost/html/default.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
