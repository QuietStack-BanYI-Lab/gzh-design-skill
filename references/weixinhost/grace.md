# 优雅（`grace`）

| 项 | 内容 |
|---|---|
| 模板 ID | `grace` |
| 名称 | 优雅 |
| 分类 | 简约通用 |
| 主色 | `#6C5278` |
| 适用 | 雅紫留白，适合品牌长文与随笔 |
| 成品 HTML | `references/weixinhost/html/grace.html` |
| 原文 Markdown | `references/weixinhost/md/grace.md` |
| 体量 | 8,275 字符 · 25 个 section · 0 张表 · 0 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `RGBA(0,0,0,0.78)` | 5 | 文字×5 |
| `#6C5278` | 4 | 文字×3 / 描边×1 |
| `#FFFDF9` | 1 | 底色×1 |
| `RGBA(0,0,0,0.82)` | 1 | 文字×1 |
| `RGBA(0,0,0,0.6)` | 1 | 文字×1 |
| `RGBA(0,0,0,0.68)` | 1 | 文字×1 |
| `RGBA(108, 82, 120, 0.34)` | 1 | 描边×1 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 从一张长桌开始
02. 把日常认真做好
03. 下一次再见

## 套用方式

1. 读 `references/weixinhost/html/grace.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
