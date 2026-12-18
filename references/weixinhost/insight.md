# 智研（`insight`）

| 项 | 内容 |
|---|---|
| 模板 ID | `insight` |
| 名称 | 智研 |
| 分类 | 简约通用 |
| 主色 | `#214B6B` |
| 适用 | 冷静蓝调，适合行业观察与数据分析 |
| 成品 HTML | `references/weixinhost/html/insight.html` |
| 原文 Markdown | `references/weixinhost/md/insight.md` |
| 体量 | 12,645 字符 · 29 个 section · 1 张表 · 0 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#293943` | 12 | 文字×12 |
| `RGBA(33, 75, 107, 0.11)` | 12 | 描边×12 |
| `RGBA(33, 75, 107, 0.18)` | 9 | 描边×9 |
| `#214B6B` | 6 | 底色×1 / 文字×3 / 描边×2 |
| `#FFFFFF` | 2 | 底色×1 / 文字×1 |
| `RGBA(33, 75, 107, 0.035)` | 1 | 底色×1 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 先把问题缩小
02. 把现象与解释分开
03. 下一步只改一件事

## 套用方式

1. 读 `references/weixinhost/html/insight.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
