# AI·终端（`ai_terminal`）

| 项 | 内容 |
|---|---|
| 模板 ID | `ai_terminal` |
| 名称 | AI·终端 |
| 分类 | 行业专业 |
| 主色 | `#4F4FC8` |
| 适用 | 深色终端窗口，适合 AI 工具与效率软件 |
| 成品 HTML | `references/weixinhost/html/ai_terminal.html` |
| 原文 Markdown | `references/weixinhost/md/ai_terminal.md` |
| 体量 | 23,137 字符 · 52 个 section · 1 张表 · 4 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#283142` | 16 | 文字×16 |
| `#E3E6F0` | 16 | 描边×16 |
| `#4F4FC8` | 15 | 文字×10 / 描边×5 |
| `#161B26` | 11 | 底色×8 / 文字×3 |
| `#3DDC97` | 7 | 底色×1 / 文字×6 |
| `#FFFFFF` | 3 | 底色×3 |
| `#8B95A7` | 3 | 文字×3 |
| `#F5F6FB` | 3 | 底色×3 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 先说结论：哪些环节最省时间
02. 搭建过程：三步就能跑起来
03. 效果对比

## 套用方式

1. 读 `references/weixinhost/html/ai_terminal.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
