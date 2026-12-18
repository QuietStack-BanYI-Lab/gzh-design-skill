# 清明·踏青（`qingming`）

| 项 | 内容 |
|---|---|
| 模板 ID | `qingming` |
| 名称 | 清明·踏青 |
| 分类 | 节日节气 |
| 主色 | `#107388` |
| 适用 | 青绿柳枝，适合清明踏青与传统文化 |
| 成品 HTML | `references/weixinhost/html/qingming.html` |
| 原文 Markdown | `references/weixinhost/md/qingming.md` |
| 体量 | 10,435 字符 · 36 个 section · 0 张表 · 0 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#333333` | 7 | 文字×7 |
| `#10738808` | 5 | 底色×5 |
| `#0E6578` | 3 | 文字×3 |
| `#9CCFD6` | 3 | 描边×3 |
| `#FFFFFF` | 1 | 底色×1 |
| `RGB(209, 240, 235)` | 1 | 底色×1 |
| `RGB(16, 115, 136)` | 1 | 文字×1 |
| `RGB(249, 254, 251)` | 1 | 底色×1 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 把想念放进日常
02. 轻轻走进山野
03. 留下一份新的记录

## 套用方式

1. 读 `references/weixinhost/html/qingming.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
