# 简洁（`simple`）

| 项 | 内容 |
|---|---|
| 模板 ID | `simple` |
| 名称 | 简洁 |
| 分类 | 简约通用 |
| 主色 | `#33363A` |
| 适用 | 黑白少装饰，适合通知与干货 |
| 成品 HTML | `references/weixinhost/html/simple.html` |
| 原文 Markdown | `references/weixinhost/md/simple.md` |
| 体量 | 7,623 字符 · 39 个 section · 0 张表 · 0 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#333333` | 13 | 文字×13 |
| `#33363A` | 8 | 底色×3 / 文字×3 / 描边×2 |
| `RGBA(0,0,0,0.12)` | 3 | 描边×3 |
| `#FFFFFF` | 1 | 底色×1 |
| `RGBA(0,0,0,0.62)` | 1 | 文字×1 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 开放与入场
02. 三件需要一起遵守的小事
03. 如何借阅

## 套用方式

1. 读 `references/weixinhost/html/simple.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
