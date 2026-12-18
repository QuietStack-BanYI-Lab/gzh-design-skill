# 手账·胶带（`hand_journal`）

| 项 | 内容 |
|---|---|
| 模板 ID | `hand_journal` |
| 名称 | 手账·胶带 |
| 分类 | 生活种草 |
| 主色 | `#5A4632` |
| 适用 | 牛皮纸和纸胶带，适合生活记录与学习打卡 |
| 成品 HTML | `references/weixinhost/html/hand_journal.html` |
| 原文 Markdown | `references/weixinhost/md/hand_journal.md` |
| 体量 | 23,441 字符 · 64 个 section · 1 张表 · 4 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#E6D8C0` | 23 | 描边×23 |
| `#5A4632` | 22 | 文字×16 / 描边×6 |
| `#4A3F33` | 15 | 文字×15 |
| `#FFFDF7` | 9 | 底色×9 |
| `#FFE38A` | 4 | 底色×4 |
| `#FFF1BC` | 3 | 底色×3 |
| `RGBA(90, 70, 50, 0.14)` | 3 | 描边×3 |
| `#FBF6EC` | 1 | 底色×1 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 为什么想开始早起
02. 三十天打卡记录
03. 写给也想试试的你

## 套用方式

1. 读 `references/weixinhost/html/hand_journal.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
