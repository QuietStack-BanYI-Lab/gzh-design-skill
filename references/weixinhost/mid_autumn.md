# 中秋·桂月（`mid_autumn`）

| 项 | 内容 |
|---|---|
| 模板 ID | `mid_autumn` |
| 名称 | 中秋·桂月 |
| 分类 | 节日节气 |
| 主色 | `#2B3873` |
| 适用 | 靛蓝暖金细框，适合中秋祝福与团圆 |
| 成品 HTML | `references/weixinhost/html/mid_autumn.html` |
| 原文 Markdown | `references/weixinhost/md/mid_autumn.md` |
| 体量 | 18,543 字符 · 45 个 section · 1 张表 · 1 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#C9D0E8` | 16 | 描边×16 |
| `#2E3340` | 14 | 文字×14 |
| `#2B3873` | 10 | 文字×7 / 描边×3 |
| `#FFFFFF` | 7 | 底色×7 |
| `#F7F8FC` | 3 | 底色×3 |
| `#CCA376` | 2 | 描边×2 |
| `#F5D98E` | 2 | 描边×2 |
| `#3A425E` | 2 | 文字×2 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 一壶好茶，解腻更添秋韵
02. 无论归途远近，心意总能抵达
03. 月饼口味与茶饮搭配参考

## 套用方式

1. 读 `references/weixinhost/html/mid_autumn.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
