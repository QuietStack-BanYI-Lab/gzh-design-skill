# 咖啡烘焙（`coffee_bakery`）

| 项 | 内容 |
|---|---|
| 模板 ID | `coffee_bakery` |
| 名称 | 咖啡烘焙 |
| 分类 | 生活种草 |
| 主色 | `#231B18` |
| 适用 | 冷灰深焙工业风，适合精品咖啡烘焙 |
| 成品 HTML | `references/weixinhost/html/coffee_bakery.html` |
| 原文 Markdown | `references/weixinhost/md/coffee_bakery.md` |
| 体量 | 25,871 字符 · 61 个 section · 1 张表 · 5 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#231B18` | 34 | 底色×13 / 文字×8 / 描边×13 |
| `#C4CAD2` | 15 | 描边×15 |
| `#1E1D1C` | 14 | 文字×14 |
| `#9E5329` | 11 | 文字×11 |
| `#F2D2B6` | 9 | 文字×9 |
| `#DCE0E6` | 6 | 描边×6 |
| `#FFFFFF` | 4 | 底色×4 |
| `#E8EAEE` | 2 | 底色×2 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 本季限定豆单与风味
02. 现烤烘焙：配一杯热拿铁刚好
03. 门店出炉时间与外带提醒

## 套用方式

1. 读 `references/weixinhost/html/coffee_bakery.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
