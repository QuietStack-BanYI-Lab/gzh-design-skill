# 文旅攻略（`travel_guide`）

| 项 | 内容 |
|---|---|
| 模板 ID | `travel_guide` |
| 名称 | 文旅攻略 |
| 分类 | 生活种草 |
| 主色 | `#186B8C` |
| 适用 | 晴空青蓝，适合旅行攻略与城市漫游 |
| 成品 HTML | `references/weixinhost/html/travel_guide.html` |
| 原文 Markdown | `references/weixinhost/md/travel_guide.md` |
| 体量 | 20,243 字符 · 49 个 section · 1 张表 · 1 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#BBDCEB` | 19 | 描边×19 |
| `#28363E` | 14 | 文字×14 |
| `#186B8C` | 8 | 文字×7 / 描边×1 |
| `#F2F9FC` | 7 | 底色×7 |
| `#3EA3C8` | 4 | 描边×4 |
| `#FFFFFF` | 3 | 底色×3 |
| `#E87A48` | 2 | 描边×2 |
| `#2A4E61` | 2 | 文字×2 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 老城街区：用双脚读懂城市烟火
02. 滨海日落：把最松弛的时刻留给傍晚
03. 两日漫游节奏与路线参考

## 套用方式

1. 读 `references/weixinhost/html/travel_guide.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
