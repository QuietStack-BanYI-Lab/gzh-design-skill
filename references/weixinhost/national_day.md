# 国庆·礼赞（`national_day`）

| 项 | 内容 |
|---|---|
| 模板 ID | `national_day` |
| 名称 | 国庆·礼赞 |
| 分类 | 节日节气 |
| 主色 | `#e2331f` |
| 适用 | 中国红金星，适合国庆活动与品牌宣传 |
| 成品 HTML | `references/weixinhost/html/national_day.html` |
| 原文 Markdown | `references/weixinhost/md/national_day.md` |
| 体量 | 9,483 字符 · 39 个 section · 0 张表 · 0 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#333333` | 7 | 文字×7 |
| `#E2331F08` | 5 | 底色×5 |
| `#D42A17` | 3 | 底色×3 |
| `#FFF1EC` | 3 | 底色×3 |
| `#F3B9AE` | 3 | 描边×3 |
| `#C0271A` | 3 | 文字×3 |
| `#FFFFFF` | 1 | 底色×1 |
| `RGB(255, 231, 195)` | 1 | 底色×1 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 第一站：沿河走一段
02. 第二站：看看老街的招牌
03. 第三站：把时间留给相聚

## 套用方式

1. 读 `references/weixinhost/html/national_day.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
