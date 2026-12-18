# 冬日·雪蓝（`winter`）

| 项 | 内容 |
|---|---|
| 模板 ID | `winter` |
| 名称 | 冬日·雪蓝 |
| 分类 | 节日节气 |
| 主色 | `#438adf` |
| 适用 | 冰雪蓝调，适合冬日活动与温暖陪伴 |
| 成品 HTML | `references/weixinhost/html/winter.html` |
| 原文 Markdown | `references/weixinhost/md/winter.md` |
| 体量 | 11,514 字符 · 43 个 section · 0 张表 · 0 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#333333` | 7 | 文字×7 |
| `#438ADF08` | 5 | 底色×5 |
| `#2A64AE` | 3 | 文字×3 |
| `#A9CDF3` | 3 | 描边×3 |
| `#FFFFFF` | 1 | 底色×1 |
| `RGB(84, 151, 204)` | 1 | 文字×1 |
| `RGB(215, 240, 255)` | 1 | 底色×1 |
| `RGB(244, 250, 255)` | 1 | 底色×1 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 把团圆放进一只碗里
02. 一顿饭，不必忙得太满
03. 给远方的人打个电话

## 套用方式

1. 读 `references/weixinhost/html/winter.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
