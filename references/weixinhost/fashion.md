# 潮流新品（`fashion`）

| 项 | 内容 |
|---|---|
| 模板 ID | `fashion` |
| 名称 | 潮流新品 |
| 分类 | 活动营销 |
| 主色 | `#E1AD66` |
| 适用 | 香槟金线，适合品牌新品与潮流内容 |
| 成品 HTML | `references/weixinhost/html/fashion.html` |
| 原文 Markdown | `references/weixinhost/md/fashion.md` |
| 体量 | 7,227 字符 · 33 个 section · 0 张表 · 0 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#333333` | 7 | 文字×7 |
| `#E1AD6608` | 5 | 底色×5 |
| `#E1AD66` | 3 | 描边×3 |
| `#2A2622` | 3 | 文字×3 |
| `#EADBC5` | 3 | 描边×3 |
| `RGB(73, 10, 26)` | 2 | 文字×2 |
| `RGB(255, 249, 242)` | 2 | 底色×1 / 描边×1 |
| `#FFFFFF` | 1 | 底色×1 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 工作日，留下清晰的线条
02. 午后散步，让层次松一点
03. 晚间见面，用细节换心情

## 套用方式

1. 读 `references/weixinhost/html/fashion.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
