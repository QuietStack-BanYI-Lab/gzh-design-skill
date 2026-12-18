# 户外出游（`spring_outing`）

| 项 | 内容 |
|---|---|
| 模板 ID | `spring_outing` |
| 名称 | 户外出游 |
| 分类 | 生活种草 |
| 主色 | `#A7BF49` |
| 适用 | 草木嫩绿，适合出游户外与城市生活 |
| 成品 HTML | `references/weixinhost/html/spring_outing.html` |
| 原文 Markdown | `references/weixinhost/md/spring_outing.md` |
| 体量 | 12,468 字符 · 53 个 section · 0 张表 · 0 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#333333` | 7 | 文字×7 |
| `#A7BF4908` | 5 | 底色×5 |
| `RGB(167, 191, 73)` | 3 | 底色×3 |
| `#4F6A0E` | 3 | 文字×3 |
| `#C9DA8C` | 3 | 描边×3 |
| `RGB(255, 255, 255)` | 2 | 底色×1 / 文字×1 |
| `#FFFFFF` | 1 | 底色×1 |
| `RGB(51, 51, 51)` | 1 | 文字×1 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 出发前，减轻一点行李
02. 给地图加上自己的坐标
03. 回家后，把这一页收好

## 套用方式

1. 读 `references/weixinhost/html/spring_outing.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
