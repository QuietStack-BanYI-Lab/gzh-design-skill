# 影评票根（`cinema_ticket`）

| 项 | 内容 |
|---|---|
| 模板 ID | `cinema_ticket` |
| 名称 | 影评票根 |
| 分类 | 人文干货 |
| 主色 | `#8C2332` |
| 适用 | 勃艮第票根风，适合影评剧评与演出看展 |
| 成品 HTML | `references/weixinhost/html/cinema_ticket.html` |
| 原文 Markdown | `references/weixinhost/md/cinema_ticket.md` |
| 体量 | 31,098 字符 · 78 个 section · 1 张表 · 5 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#DFD3C3` | 26 | 描边×26 |
| `#8C2332` | 25 | 文字×17 / 描边×8 |
| `#2F2628` | 13 | 文字×13 |
| `#FFFFFF` | 9 | 底色×9 |
| `#23191C` | 9 | 底色×2 / 文字×6 / 描边×1 |
| `#F5EDE0` | 5 | 底色×5 |
| `#FBF8F1` | 4 | 底色×4 |
| `#E8C784` | 2 | 文字×2 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 影片档案
02. 银幕里的三个瞬间
03. 观影与排片建议

## 套用方式

1. 读 `references/weixinhost/html/cinema_ticket.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
