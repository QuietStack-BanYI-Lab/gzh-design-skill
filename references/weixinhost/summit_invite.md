# 峰会邀请（`summit_invite`）

| 项 | 内容 |
|---|---|
| 模板 ID | `summit_invite` |
| 名称 | 峰会邀请 |
| 分类 | 活动营销 |
| 主色 | `#1B3F8B` |
| 适用 | 蓝橙几何风，适合峰会论坛与活动报名 |
| 成品 HTML | `references/weixinhost/html/summit_invite.html` |
| 原文 Markdown | `references/weixinhost/md/summit_invite.md` |
| 体量 | 18,568 字符 · 46 个 section · 1 张表 · 1 处关键词下划线 |

## 色板（按出现频次，自动统计自成品 HTML）

| 色值 | 次数 | 用途分布 |
|---|---|---|
| `#C8D8F0` | 20 | 描边×20 |
| `#28303D` | 14 | 文字×14 |
| `#1B3F8B` | 7 | 底色×1 / 文字×6 |
| `#F4F7FC` | 6 | 底色×6 |
| `#FFFFFF` | 5 | 底色×4 / 文字×1 |
| `#E56B1F` | 5 | 描边×5 |
| `#3B6FD4` | 3 | 描边×3 |
| `#324461` | 2 | 文字×2 |

## 结构大纲（来自原文 Markdown 二级标题）

01. 聚焦实战案例，拒绝空泛趋势堆砌
02. 提前锁定席位，现场领取资料手册
03. 峰会核心议程安排一览

## 套用方式

1. 读 `references/weixinhost/html/summit_invite.html`，它是可直接粘贴的完整正文片段（纯 `<section>`、样式全内联、无图片外链）。
2. 按上表色板与 section 骨架，把用户内容替换进同结构 section，**样式串与色值原样保留**。
3. 关键词下划线沿用成品写法：`<strong style="…border-bottom:…">`。
4. 生成后必跑 `scripts/validate_gzh_html.py`，ERROR 与半角标点 WARN 清零再交付。
