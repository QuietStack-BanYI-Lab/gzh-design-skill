# 企业内刊（`corporate_bulletin`）

| 项 | 内容 |
|---|---|
| 模板 ID | `corporate_bulletin` |
| 名称 | 企业内刊 |
| 分类 | 行业专业 |
| 主色 | `#3A3F45` |
| 适用 | 石墨铜金，适合企业内刊与新闻动态 |
| 成品 HTML | `references/weixinhost/html/corporate_bulletin.html` |
| 原文 Markdown | `references/weixinhost/md/corporate_bulletin.md` |
| 体量 | 20,475 字符 · 59 个 section · 1 张表 · 5 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#3A3F45` | 20 | 底色×4 / 文字×6 / 描边×10 |
| `#2B2E32` | 14 | 文字×14 |
| `#C9CDD2` | 14 | 描边×14 |
| `#FFFFFF` | 7 | 底色×3 / 文字×4 |
| `#22262A` | 7 | 文字×7 |
| `#EEE6D8` | 5 | 底色×5 |
| `#A8742F` | 4 | 底色×4 |
| `#F6F5F2` | 3 | 底色×3 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 要闻速览：年度大事记
02. 一线故事：凌晨四点的产线
03. 部门动态一览

## 套用方式

1. 读 `references/weixinhost/html/corporate_bulletin.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
