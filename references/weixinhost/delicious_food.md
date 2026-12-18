# 美食探店（`delicious_food`）

| 项 | 内容 |
|---|---|
| 模板 ID | `delicious_food` |
| 名称 | 美食探店 |
| 分类 | 生活种草 |
| 主色 | `#DE8454` |
| 适用 | 暖橙菜单风，适合美食探店与餐饮推广 |
| 成品 HTML | `references/weixinhost/html/delicious_food.html` |
| 原文 Markdown | `references/weixinhost/md/delicious_food.md` |
| 体量 | 15,067 字符 · 47 个 section · 0 张表 · 0 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#333333` | 7 | 文字×7 |
| `#FFFAE7` | 5 | 底色×5 |
| `#DE8454` | 3 | 描边×3 |
| `#B1501C` | 3 | 文字×3 |
| `#FFFFFF` | 1 | 底色×1 |
| `RGB(255, 208, 96)` | 1 | 底色×1 |
| `RGB(255, 251, 242)` | 1 | 底色×1 |
| `RGB(168, 84, 36)` | 1 | 文字×1 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 汤底，是慢慢等出来的
02. 记得客人的一点习惯
03. 给自己留一顿热饭

## 套用方式

1. 读 `references/weixinhost/html/delicious_food.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
