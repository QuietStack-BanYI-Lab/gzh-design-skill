# 母亲节·康乃馨（`mothers_day`）

| 项 | 内容 |
|---|---|
| 模板 ID | `mothers_day` |
| 名称 | 母亲节·康乃馨 |
| 分类 | 节日节气 |
| 主色 | `#C23B52` |
| 适用 | 康乃馨暖粉，适合母亲节感恩与亲子 |
| 成品 HTML | `references/weixinhost/html/mothers_day.html` |
| 原文 Markdown | `references/weixinhost/md/mothers_day.md` |
| 体量 | 17,988 字符 · 50 个 section · 1 张表 · 1 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#F7D3DC` | 15 | 描边×15 |
| `#333333` | 14 | 文字×14 |
| `#FFFFFF` | 7 | 底色×7 |
| `#C23B52` | 7 | 文字×7 |
| `#F29BA3` | 5 | 描边×5 |
| `#FFEAF1` | 3 | 描边×3 |
| `#F7B5C4` | 2 | 描边×2 |
| `#FFF6F8` | 2 | 底色×2 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 先把厨房和家务接过来
02. 认真听她讲一段年轻时的故事
03. 一份轻松的母亲节陪伴安排

## 套用方式

1. 读 `references/weixinhost/html/mothers_day.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
