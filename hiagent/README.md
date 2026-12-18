# 接入 HiAgent（云端智能体）

HiAgent 跑在云上，看不见你本地的 `C:\...` 路径和 `file://` 页面。所以技能拆成三层：**提示词**（会排版）+ **静态 API**（能给模板）+ **选型台链接**（能让人挑）。全部由 GitHub Pages 托管，不需要你跑服务器。

## 0. 先开 Pages（一次性，2 次点击）

仓库 `QuietStack-BanYI-Lab/gzh-design-skill` → **Settings → Pages** → Source 选 `Deploy from a branch`，Branch 选 `main` + 目录 `/docs` → Save。

等 1 分钟，访问下面两个地址确认返回内容（不是 404）：

- `https://quietstack-banyi-lab.github.io/gzh-design-skill/api/index.json`
- `https://quietstack-banyi-lab.github.io/gzh-design-skill/template-gallery.html`

> 注意：Pages 只发布 `main` 分支。本重构还在 `feat/template-registry` 分支上，**合并 PR 后**这些文件才会出现在 `main`。想先试，把分支临时设成 Pages 的源即可。

## 1. 提示词

HiAgent 智能体配置 → 提示词（角色设定）框，把 [system-prompt.md](system-prompt.md) 全文粘进去。它已经包含：两类模板的分流、选型流程、排版必做项、平台红线、交付禁忌。

**不要把 SKILL.md 直接粘进去**——那份是给有本地文件系统的 agent 用的，里面全是本地路径，云端读不到，会误导模型。

## 2. 插件（取模板的能力）

HiAgent → 插件/工具 → 自定义插件 → 导入 [openapi.yaml](openapi.yaml)。

导入后智能体就有两个工具：

| 工具 | 作用 |
|---|---|
| `listTemplates` | 拉 91 套清单，按需要在本端按 kind / category / 关键词筛 |
| `getTemplate` | 按 id 取详情：shell 返回成品 `html`，theme 返回组件库 `library` |

如果平台导入时对 `/api/t-{id}.json` 这种"参数后带后缀"的路径报错，改用平台的 **HTTP 请求节点/HTTP 工具**，URL 模板填：

```
https://quietstack-banyi-lab.github.io/gzh-design-skill/api/t-{{id}}.json
```

效果一样。

## 3. 知识库（可选，只放选型用的两份）

要上传就只传这两个文件，帮助模型做模糊推荐：

- `references/templates/catalog.md`
- `references/theme-index.md`

**不要**把 `references/weixinhost/html/*.html`（75 个、1.4 MB）或 `docs/api/` 塞进知识库：切片后取到的是残片 HTML，粘进公众号必然掉样式，正确做法是走插件按 id 整份取。

## 4. 选型台

用户说"我自己挑"时，直接把链接发给他：

```
https://quietstack-banyi-lab.github.io/gzh-design-skill/template-gallery.html
```

页面能力：全部/成品壳/组件库切换、6 类题材筛选、关键词搜索、成品壳真实渲染、每卡「复制 id」。他复制 id 回来说一句就行。

## 5. 验证（导入后先跑这三句）

1. 「有什么公众号模板」→ 应回选型台链接 + 6 个题材，不是背一串虚构模板名。
2. 「用 warm_story 排这篇：……」→ 应调 `getTemplate`，按成品 HTML 套壳，输出里必须带 `<span leaf="">`。
3. 「帮我把这篇排版」→ 应走 theme 或简约通用 shell，且不主动加署名/点赞文案（红线第 6 条）。

## 6. 上新模板怎么更新

本地技能目录跑一条命令，把 `docs/api/` 和选型台重建，再 push 到 `main`，Pages 自动生效：

```bash
python scripts/template_import.py weixinhost   # 抓站 + 入册 + 重建 catalog/gallery/api
git add -A && git commit -m "sync templates" && git push
```

模板清单是 `references/templates/registry.json` 一份，HiAgent 侧不需要改任何配置。

## 内网 HiAgent 怎么办

若 HiAgent 访问不了 github.io，把整个 `docs/` 目录传到内网对象存储（TOS/OSS 静态托管），然后本地重跑：

```bash
GZH_PAGES_BASE=https://你的域名/路径 python scripts/template_import.py api
```

生成的 `index.json`、`t-*.json` 和选型台里的链接会指向新域名，再把 `openapi.yaml` 的 `servers.url` 改掉重新导入即可。
