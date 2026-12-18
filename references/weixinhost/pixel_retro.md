# 复古像素（`pixel_retro`）

| 项 | 内容 |
|---|---|
| 模板 ID | `pixel_retro` |
| 名称 | 复古像素 |
| 分类 | 生活种草 |
| 主色 | `#26233A` |
| 适用 | 8-bit 像素对话框，适合游戏潮玩与年轻社群 |
| 成品 HTML | `references/weixinhost/html/pixel_retro.html` |
| 原文 Markdown | `references/weixinhost/md/pixel_retro.md` |
| 体量 | 48,987 字符 · 89 个 section · 1 张表 · 5 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#26233A` | 25 | 底色×1 / 文字×7 / 描边×17 |
| `#2C2A40` | 16 | 文字×16 |
| `#FF5D8F` | 15 | 底色×8 / 描边×7 |
| `#FFFFFF` | 12 | 底色×3 / 文字×9 |
| `#E5427A` | 5 | 文字×5 |
| `#FFD23F` | 3 | 底色×1 / 文字×1 / 描边×1 |
| `#FFF6E5` | 1 | 底色×1 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 今晚有什么好玩的
02. 挑战规则
03. 报名方式

## 套用方式

1. 读 `references/weixinhost/html/pixel_retro.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
