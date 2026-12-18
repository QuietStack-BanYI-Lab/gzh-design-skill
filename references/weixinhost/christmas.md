# 圣诞·冬礼（`christmas`）

| 项 | 内容 |
|---|---|
| 模板 ID | `christmas` |
| 名称 | 圣诞·冬礼 |
| 分类 | 节日节气 |
| 主色 | `#D72E26` |
| 适用 | 红绿冬青，适合圣诞活动与节日营销 |
| 成品 HTML | `references/weixinhost/html/christmas.html` |
| 原文 Markdown | `references/weixinhost/md/christmas.md` |
| 体量 | 9,726 字符 · 38 个 section · 0 张表 · 0 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#333333` | 7 | 文字×7 |
| `#D72E2608` | 5 | 底色×5 |
| `RGB(4, 133, 98)` | 4 | 底色×2 / 文字×1 / 描边×1 |
| `#C8261F` | 3 | 描边×3 |
| `#B3201A` | 3 | 文字×3 |
| `#1E6B45` | 3 | 描边×3 |
| `RGB(255, 255, 255)` | 2 | 底色×1 / 文字×1 |
| `#FFFFFF` | 1 | 底色×1 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 在纸上，说一句谢谢
02. 包一份有心意的礼物
03. 一起坐坐

## 套用方式

1. 读 `references/weixinhost/html/christmas.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
