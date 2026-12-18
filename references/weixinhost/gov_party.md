# 政务党建（`gov_party`）

| 项 | 内容 |
|---|---|
| 模板 ID | `gov_party` |
| 名称 | 政务党建 |
| 分类 | 行业专业 |
| 主色 | `#C8161D` |
| 适用 | 红金庄重，适合党建动态与政务简报 |
| 成品 HTML | `references/weixinhost/html/gov_party.html` |
| 原文 Markdown | `references/weixinhost/md/gov_party.md` |
| 体量 | 20,876 字符 · 56 个 section · 1 张表 · 1 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#C8161D` | 19 | 底色×1 / 文字×3 / 描边×15 |
| `#EBD5D0` | 19 | 描边×19 |
| `#2B2B2B` | 17 | 文字×17 |
| `#FFFFFF` | 7 | 底色×6 / 文字×1 |
| `#E8C97E` | 3 | 描边×3 |
| `#FDFBF6` | 3 | 底色×3 |
| `#332A24` | 2 | 文字×2 |
| `#D4A039` | 1 | 描边×1 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 筑牢一线堡垒，织密网格服务体系
02. 聚焦民生实事，提升政务服务效能
03. 阶段重点任务推进一览

## 套用方式

1. 读 `references/weixinhost/html/gov_party.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
