# 科技发布（`technology`）

| 项 | 内容 |
|---|---|
| 模板 ID | `technology` |
| 名称 | 科技发布 |
| 分类 | 行业专业 |
| 主色 | `#024BD8` |
| 适用 | 科技深蓝，适合产品发布与科技资讯 |
| 成品 HTML | `references/weixinhost/html/technology.html` |
| 原文 Markdown | `references/weixinhost/md/technology.md` |
| 体量 | 10,245 字符 · 46 个 section · 0 张表 · 0 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#333333` | 7 | 文字×7 |
| `RGB(35, 86, 235)` | 6 | 底色×6 |
| `#C9D8F8` | 3 | 描边×3 |
| `#0240B8` | 3 | 文字×3 |
| `RGB(64, 131, 255)` | 2 | 底色×2 |
| `RGB(244, 248, 255)` | 2 | 底色×2 |
| `#FFFFFF` | 1 | 底色×1 |
| `RGB(2, 75, 216)` | 1 | 文字×1 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 收进来，少一次打断
02. 理清楚，保留自己的结构
03. 找得到，看清命中的位置

## 套用方式

1. 读 `references/weixinhost/html/technology.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
