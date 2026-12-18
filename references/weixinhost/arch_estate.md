# 建筑空间（`arch_estate`）

| 项 | 内容 |
|---|---|
| 模板 ID | `arch_estate` |
| 名称 | 建筑空间 |
| 分类 | 行业专业 |
| 主色 | `#3B3832` |
| 适用 | 洞石香槟金风，适合建筑空间与招商 |
| 成品 HTML | `references/weixinhost/html/arch_estate.html` |
| 原文 Markdown | `references/weixinhost/md/arch_estate.md` |
| 体量 | 24,919 字符 · 62 个 section · 1 张表 · 5 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#3B3832` | 15 | 文字×14 / 描边×1 |
| `#34322E` | 14 | 文字×14 |
| `#C9B596` | 12 | 描边×12 |
| `#E6E1D7` | 12 | 描边×12 |
| `#7D6037` | 11 | 文字×11 |
| `#FFFFFF` | 8 | 底色×8 |
| `#D8D2C5` | 2 | 描边×2 |
| `#9A7B4F` | 2 | 描边×2 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 项目核心规划指标
02. 建筑营造：留出呼吸的尺度
03. 招商接待与品鉴预约

## 套用方式

1. 读 `references/weixinhost/html/arch_estate.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
