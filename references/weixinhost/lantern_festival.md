# 元宵·灯市（`lantern_festival`）

| 项 | 内容 |
|---|---|
| 模板 ID | `lantern_festival` |
| 名称 | 元宵·灯市 |
| 分类 | 节日节气 |
| 主色 | `#1F2E66` |
| 适用 | 靛蓝灯笼橙，适合灯会攻略与亲子活动 |
| 成品 HTML | `references/weixinhost/html/lantern_festival.html` |
| 原文 Markdown | `references/weixinhost/md/lantern_festival.md` |
| 体量 | 29,339 字符 · 56 个 section · 1 张表 · 2 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#262B3D` | 14 | 文字×14 |
| `#CCD2E8` | 13 | 描边×13 |
| `#A8480F` | 11 | 文字×11 |
| `#EE7B30` | 5 | 描边×5 |
| `#1F2E66` | 4 | 底色×3 / 文字×1 |
| `#FFF3E0` | 4 | 文字×4 |
| `#FFFFFF` | 3 | 底色×3 |
| `#FFF4E4` | 3 | 底色×3 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 灯会攻略：这样逛最省心
02. 猜灯谜，赢一份元宵小礼
03. 灯会时间与交通

## 套用方式

1. 读 `references/weixinhost/html/lantern_festival.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
