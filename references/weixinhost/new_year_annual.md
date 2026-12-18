# 元旦·年度刊（`new_year_annual`）

| 项 | 内容 |
|---|---|
| 模板 ID | `new_year_annual` |
| 名称 | 元旦·年度刊 |
| 分类 | 节日节气 |
| 主色 | `#1F3354` |
| 适用 | 墨蓝报刊风，适合年度复盘与新年计划 |
| 成品 HTML | `references/weixinhost/html/new_year_annual.html` |
| 原文 Markdown | `references/weixinhost/md/new_year_annual.md` |
| 体量 | 21,319 字符 · 57 个 section · 1 张表 · 4 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#1F3354` | 32 | 底色×2 / 文字×16 / 描边×14 |
| `#262E3B` | 14 | 文字×14 |
| `#C9CFDA` | 12 | 描边×12 |
| `#ECE3CF` | 4 | 底色×4 |
| `#F6F1E7` | 4 | 底色×2 / 文字×2 |
| `#FFFFFF` | 3 | 底色×3 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 年度回望：一年里做成的几件事
02. 年度数据一览
03. 新年计划：写在第一页的承诺

## 套用方式

1. 读 `references/weixinhost/html/new_year_annual.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
