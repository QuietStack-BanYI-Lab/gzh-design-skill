# 黑金臻选（`black_gold`）

| 项 | 内容 |
|---|---|
| 模板 ID | `black_gold` |
| 名称 | 黑金臻选 |
| 分类 | 活动营销 |
| 主色 | `#1C1B19` |
| 适用 | 墨黑香槟金，适合高端品牌与臻选服务 |
| 成品 HTML | `references/weixinhost/html/black_gold.html` |
| 原文 Markdown | `references/weixinhost/md/black_gold.md` |
| 体量 | 24,459 字符 · 58 个 section · 1 张表 · 5 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#E3D3AE` | 17 | 描边×17 |
| `#2A2824` | 14 | 文字×14 |
| `#1C1B19` | 12 | 底色×2 / 文字×9 / 描边×1 |
| `#B8954F` | 8 | 描边×8 |
| `#7E5F26` | 6 | 文字×6 |
| `#FFFFFF` | 3 | 底色×3 |
| `#FAF7F0` | 3 | 底色×3 |
| `#F6EFDF` | 2 | 文字×2 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 本季礼遇：三项专属体验
02. 一次完整的到店体验
03. 礼遇时间与预约方式

## 套用方式

1. 读 `references/weixinhost/html/black_gold.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
