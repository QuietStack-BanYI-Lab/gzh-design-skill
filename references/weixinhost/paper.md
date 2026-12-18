# 纸感（`paper`）

| 项 | 内容 |
|---|---|
| 模板 ID | `paper` |
| 名称 | 纸感 |
| 分类 | 简约通用 |
| 主色 | `#8A5A2B` |
| 适用 | 暖纸棕调，适合故事与生活复盘 |
| 成品 HTML | `references/weixinhost/html/paper.html` |
| 原文 Markdown | `references/weixinhost/md/paper.md` |
| 体量 | 7,651 字符 · 36 个 section · 0 张表 · 0 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#3F362C` | 5 | 文字×5 |
| `#3D3022` | 4 | 文字×4 |
| `#8A5A2B` | 4 | 底色×3 / 描边×1 |
| `RGBA(124,91,48,0.24)` | 4 | 描边×4 |
| `#FFFFFF` | 4 | 底色×4 |
| `RGBA(138, 90, 43, 0.075)` | 3 | 描边×3 |
| `RGBA(61,48,34,0.78)` | 2 | 文字×2 |
| `#FFFAF1` | 1 | 底色×1 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 那些没有刻度的配方
02. 一顿饭的旁注
03. 给旧菜谱添一页

## 套用方式

1. 读 `references/weixinhost/html/paper.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
