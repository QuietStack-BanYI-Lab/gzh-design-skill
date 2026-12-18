# 母婴亲子（`parenting_baby`）

| 项 | 内容 |
|---|---|
| 模板 ID | `parenting_baby` |
| 名称 | 母婴亲子 |
| 分类 | 人文干货 |
| 主色 | `#9B561E` |
| 适用 | 奶杏暖黄，适合育儿科普与亲子故事 |
| 成品 HTML | `references/weixinhost/html/parenting_baby.html` |
| 原文 Markdown | `references/weixinhost/md/parenting_baby.md` |
| 体量 | 18,444 字符 · 47 个 section · 1 张表 · 1 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#3B332A` | 18 | 文字×18 |
| `#F0D483` | 18 | 描边×18 |
| `#F4B829` | 11 | 底色×1 / 描边×10 |
| `#FFFFFF` | 7 | 底色×7 |
| `#FFFDF4` | 4 | 底色×4 |
| `#9B561E` | 3 | 文字×3 |
| `#F4A498` | 2 | 描边×2 |
| `#5A442C` | 2 | 文字×2 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 为什么睡前阅读比催促更有用
02. 不同月龄选书不必贪多求全
03. 常见年龄段睡前绘本推荐方向

## 套用方式

1. 读 `references/weixinhost/html/parenting_baby.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
