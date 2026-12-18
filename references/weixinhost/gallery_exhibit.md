# 展讯画廊（`gallery_exhibit`）

| 项 | 内容 |
|---|---|
| 模板 ID | `gallery_exhibit` |
| 名称 | 展讯画廊 |
| 分类 | 人文干货 |
| 主色 | `#1B3CE8` |
| 适用 | 克莱因蓝画廊风，适合看展摄影导览 |
| 成品 HTML | `references/weixinhost/html/gallery_exhibit.html` |
| 原文 Markdown | `references/weixinhost/md/gallery_exhibit.md` |
| 体量 | 20,831 字符 · 48 个 section · 1 张表 · 5 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#16181D` | 22 | 底色×3 / 文字×11 / 描边×8 |
| `#1B3CE8` | 16 | 文字×16 |
| `#232730` | 14 | 文字×14 |
| `#D8DFEB` | 13 | 描边×13 |
| `#F4F6FA` | 7 | 底色×7 |
| `#EAEEF5` | 6 | 描边×6 |
| `#FFFFFF` | 3 | 底色×3 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 展厅动线与核心单元
02. 策展亮点：两处不容错过的细节
03. 展期与预约须知

## 套用方式

1. 读 `references/weixinhost/html/gallery_exhibit.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
