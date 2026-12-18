# 博物图鉴（`nature_atlas`）

| 项 | 内容 |
|---|---|
| 模板 ID | `nature_atlas` |
| 名称 | 博物图鉴 |
| 分类 | 人文干货 |
| 主色 | `#1B5E63` |
| 适用 | 矿物青蝶翼图版，适合自然科普长文 |
| 成品 HTML | `references/weixinhost/html/nature_atlas.html` |
| 原文 Markdown | `references/weixinhost/md/nature_atlas.md` |
| 体量 | 24,539 字符 · 60 个 section · 1 张表 · 5 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#DCE6E4` | 21 | 描边×21 |
| `#1B5E63` | 17 | 文字×12 / 描边×5 |
| `#2A3738` | 14 | 文字×14 |
| `#A14224` | 9 | 文字×6 / 描边×3 |
| `#E2B6A6` | 5 | 描边×5 |
| `#FFFFFF` | 5 | 底色×5 |
| `#1F2D2E` | 4 | 文字×4 |
| `#ECF2F0` | 3 | 底色×3 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 常见城市苔藓图谱
02. 田野观察：从三处细节入手
03. 城市博物记录守则

## 套用方式

1. 读 `references/weixinhost/html/nature_atlas.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
