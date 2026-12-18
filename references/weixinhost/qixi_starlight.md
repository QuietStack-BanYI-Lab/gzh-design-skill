# 七夕·星河（`qixi_starlight`）

| 项 | 内容 |
|---|---|
| 模板 ID | `qixi_starlight` |
| 名称 | 七夕·星河 |
| 分类 | 节日节气 |
| 主色 | `#3E2F5B` |
| 适用 | 暮紫星河鹊桥，适合七夕礼遇与约会 |
| 成品 HTML | `references/weixinhost/html/qixi_starlight.html` |
| 原文 Markdown | `references/weixinhost/md/qixi_starlight.md` |
| 体量 | 24,884 字符 · 63 个 section · 1 张表 · 5 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#2F273B` | 14 | 文字×14 |
| `#B34B6C` | 14 | 文字×14 |
| `#E9E1F0` | 14 | 描边×14 |
| `#3E2F5B` | 11 | 底色×1 / 文字×8 / 描边×2 |
| `#E8B8C8` | 8 | 描边×8 |
| `#F2ECF6` | 5 | 底色×5 |
| `#FFFFFF` | 4 | 底色×4 |
| `#FCF1F5` | 3 | 底色×3 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 七夕雅事与限定礼遇
02. 慢下来：把心意写进细节里
03. 预约方式与入场提醒

## 套用方式

1. 读 `references/weixinhost/html/qixi_starlight.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
