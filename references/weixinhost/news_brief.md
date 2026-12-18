# 早报速递（`news_brief`）

| 项 | 内容 |
|---|---|
| 模板 ID | `news_brief` |
| 名称 | 早报速递 |
| 分类 | 行业专业 |
| 主色 | `#C8231B` |
| 适用 | 报头红黑细线，适合行业早报与资讯汇总 |
| 成品 HTML | `references/weixinhost/html/news_brief.html` |
| 原文 Markdown | `references/weixinhost/md/news_brief.md` |
| 体量 | 16,735 字符 · 53 个 section · 1 张表 · 1 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#141414` | 24 | 底色×3 / 文字×9 / 描边×12 |
| `#D6D3CB` | 12 | 描边×12 |
| `#262626` | 10 | 文字×10 |
| `#C8231B` | 7 | 底色×2 / 文字×5 |
| `#77736B` | 5 | 文字×2 / 描边×3 |
| `#FFFFFF` | 4 | 底色×1 / 文字×3 |
| `#FBFAF6` | 1 | 底色×1 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 行业动态
02. 数据速览
03. 一句话新闻

## 套用方式

1. 读 `references/weixinhost/html/news_brief.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
