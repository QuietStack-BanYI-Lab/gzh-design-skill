# 春节·红火（`spring_festival`）

| 项 | 内容 |
|---|---|
| 模板 ID | `spring_festival` |
| 名称 | 春节·红火 |
| 分类 | 节日节气 |
| 主色 | `#EC2127` |
| 适用 | 红火喜庆，适合春节祝福与活动通知 |
| 成品 HTML | `references/weixinhost/html/spring_festival.html` |
| 原文 Markdown | `references/weixinhost/md/spring_festival.md` |
| 体量 | 14,795 字符 · 49 个 section · 0 张表 · 0 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#333333` | 8 | 文字×8 |
| `#EC212708` | 5 | 底色×5 |
| `#C4181E` | 3 | 底色×3 |
| `RGBA(196,24,30,0.18)` | 3 | 描边×3 |
| `#F2C46D` | 3 | 描边×3 |
| `#FFE6A8` | 3 | 文字×3 |
| `RGB(208, 55, 57)` | 2 | 底色×2 |
| `#FFFFFF` | 1 | 底色×1 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 一桌热饭，就是团圆
02. 把祝福说得具体一点
03. 新年，我们再见

## 套用方式

1. 读 `references/weixinhost/html/spring_festival.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
