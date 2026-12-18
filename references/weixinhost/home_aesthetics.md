# 家居美学（`home_aesthetics`）

| 项 | 内容 |
|---|---|
| 模板 ID | `home_aesthetics` |
| 名称 | 家居美学 |
| 分类 | 生活种草 |
| 主色 | `#8C5528` |
| 适用 | 暖木线框，适合家装设计与空间美学 |
| 成品 HTML | `references/weixinhost/html/home_aesthetics.html` |
| 原文 Markdown | `references/weixinhost/md/home_aesthetics.md` |
| 体量 | 18,260 字符 · 48 个 section · 1 张表 · 1 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#E5D5C3` | 17 | 描边×17 |
| `#3B332D` | 14 | 文字×14 |
| `#8C5528` | 7 | 文字×7 |
| `#FFFFFF` | 3 | 底色×3 |
| `#FAF6F0` | 3 | 底色×3 |
| `#5C432C` | 2 | 文字×2 |
| `#DEC09D` | 1 | 描边×1 |
| `#CA8D51` | 1 | 描边×1 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 用克制留白放大空间尺幅
02. 让客餐厨成为真正的家庭中心
03. 重点空间材质与灯光搭配建议

## 套用方式

1. 读 `references/weixinhost/html/home_aesthetics.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
