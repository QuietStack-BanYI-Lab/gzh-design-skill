# 律政财税（`legal_finance`）

| 项 | 内容 |
|---|---|
| 模板 ID | `legal_finance` |
| 名称 | 律政财税 |
| 分类 | 行业专业 |
| 主色 | `#1E3566` |
| 适用 | 藏蓝金线，适合普法解读与财税合规 |
| 成品 HTML | `references/weixinhost/html/legal_finance.html` |
| 原文 Markdown | `references/weixinhost/md/legal_finance.md` |
| 体量 | 19,003 字符 · 43 个 section · 1 张表 · 1 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#CFD7E6` | 22 | 描边×22 |
| `#1E3566` | 20 | 文字×6 / 描边×14 |
| `#2A2E37` | 15 | 文字×15 |
| `#FFFFFF` | 7 | 底色×7 |
| `#7D90B8` | 6 | 描边×6 |
| `#F6F8FB` | 3 | 底色×3 |
| `#D8B254` | 2 | 底色×2 |
| `#E8CA7A` | 2 | 描边×2 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 商事合同签约前的核心风险核查
02. 财税合规中的“四流一致”实务要点
03. 高频业务风控自查对照表

## 套用方式

1. 读 `references/weixinhost/html/legal_finance.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
