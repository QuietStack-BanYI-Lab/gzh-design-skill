# 金序（`golden_report`）

| 项 | 内容 |
|---|---|
| 模板 ID | `golden_report` |
| 名称 | 金序 |
| 分类 | 简约通用 |
| 主色 | `#776132` |
| 适用 | 克制墨金，适合商业案例与年度复盘 |
| 成品 HTML | `references/weixinhost/html/golden_report.html` |
| 原文 Markdown | `references/weixinhost/md/golden_report.md` |
| 体量 | 11,982 字符 · 29 个 section · 1 张表 · 0 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#34322D` | 12 | 文字×12 |
| `#776132` | 12 | 底色×1 / 文字×3 / 描边×8 |
| `#E8E0D2` | 12 | 描边×12 |
| `RGBA(119, 97, 50, 0.18)` | 4 | 描边×4 |
| `#FFFFFF` | 2 | 底色×1 / 文字×1 |
| `RGBA(119, 97, 50, 0.035)` | 1 | 底色×1 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 年初面对的问题
02. 三项调整
03. 保留与继续改进

## 套用方式

1. 读 `references/weixinhost/html/golden_report.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
