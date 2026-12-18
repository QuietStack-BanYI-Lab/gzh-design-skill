# 年度研报（`data_report`）

| 项 | 内容 |
|---|---|
| 模板 ID | `data_report` |
| 名称 | 年度研报 |
| 分类 | 行业专业 |
| 主色 | `#164A41` |
| 适用 | 墨松绿白皮书风，适合行业研报与数据洞察 |
| 成品 HTML | `references/weixinhost/html/data_report.html` |
| 原文 Markdown | `references/weixinhost/md/data_report.md` |
| 体量 | 23,441 字符 · 62 个 section · 1 张表 · 4 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#164A41` | 19 | 底色×1 / 文字×15 / 描边×3 |
| `#D4DFDB` | 18 | 描边×18 |
| `#273230` | 13 | 文字×13 |
| `#F1F5F3` | 9 | 底色×9 |
| `#C6D7D2` | 7 | 描边×7 |
| `#9A6B27` | 6 | 文字×6 |
| `#182220` | 4 | 文字×4 |
| `#FAFBF9` | 2 | 底色×1 / 文字×1 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 核心指标概览
02. 关键趋势拆解
03. 2027 落地路线建议

## 套用方式

1. 读 `references/weixinhost/html/data_report.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
