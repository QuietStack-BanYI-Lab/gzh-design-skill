# 妇女节·花漾（`womens_day`）

| 项 | 内容 |
|---|---|
| 模板 ID | `womens_day` |
| 名称 | 妇女节·花漾 |
| 分类 | 节日节气 |
| 主色 | `#6D3B8E` |
| 适用 | 粉紫花漾金框，适合妇女节致敬与礼遇 |
| 成品 HTML | `references/weixinhost/html/womens_day.html` |
| 原文 Markdown | `references/weixinhost/md/womens_day.md` |
| 体量 | 22,947 字符 · 43 个 section · 1 张表 · 1 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#DECBE9` | 22 | 描边×22 |
| `#322938` | 14 | 文字×14 |
| `#FFFFFF` | 7 | 底色×7 |
| `#6D3B8E` | 7 | 文字×7 |
| `#C9973E` | 4 | 描边×4 |
| `#F9F5FC` | 3 | 底色×3 |
| `#4C365C` | 2 | 文字×2 |
| `#E6B8CE` | 1 | 描边×1 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 不必被定义，每一种绽放都闪耀
02. 彼此托举，让善意在春日延续
03. 三八春日礼遇活动安排

## 套用方式

1. 读 `references/weixinhost/html/womens_day.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
