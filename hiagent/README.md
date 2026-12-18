# 接入 HiAgent（云端智能体）

HiAgent 跑在云上，看不见你本地的 `C:\...` 路径和 `file://` 页面。技能拆成三层：**提示词**（会排版）+ **静态 API**（能给模板）+ **选型台链接**（能让人挑）。

## 一、导入失败先按这个表排查

| 现象 | 原因 | 怎么修 |
|---|---|---|
| 导入报「接口不通 / 请求失败 / 404」 | 接口地址还没上线（Pages 没开，或托管目录不对） | 先在浏览器打开 `<base>/api/index.json`，能看到 JSON 才导入 |
| 导入报「OpenAPI 解析失败 / 不支持该格式」 | 用了 YAML，或平台只吃 3.0.0 | 改用 **`hiagent/openapi.json`**（3.0.0，JSON 版） |
| 导入报「路径参数非法 / path 含非法字符」 | 旧版路径是 `t-{id}.json`，参数没独占整段 | 已改成 **`/api/t/{id}/index.json`**，用最新版重新导入 |
| 导入成功但调用报 404 | `servers.url` 指向的域名没部署，或少了子路径 | 改 `servers.url` 为你的真实前缀（结尾不要带 `/`），重新导入 |
| 调用通但返回一串 HTML 报错页 | 用了 GitHub raw 直链（返回 text/plain 或被墙页） | 用 Pages 或自己的静态站点，别用 raw |
| 完全不允许导入插件 | 组织策略关闭了自定义插件 | 走下面「四、不导插件也能用」 |

## 二、三种托管，任选一种（都只需放 `docs/` 目录）

**A. GitHub Pages**：仓库 Settings → Pages → Source `Deploy from a branch`，Branch `main` + 目录 `/docs` → Save。等 1 分钟访问：

```
https://quietstack-banyi-lab.github.io/gzh-design-skill/api/index.json
```

Pages 只发布 `main`，本重构在 `feat/template-registry` 上，**先合并 PR** 才有内容。

**B. 自己服务器 / 内网（推荐给 HiAgent，最稳）**：

```bash
python scripts/serve_api.py --port 8080      # 本机验证，零依赖
curl http://127.0.0.1:8080/api/index.json
```

上线把 `docs/` 拷到服务器，nginx 静态托管：

```nginx
location /gzh/ { alias /var/www/gzh-docs/; charset utf-8; }
```

然后换前缀重生成，链接会自动跟着变：

```bash
GZH_PAGES_BASE=https://你的域名/gzh python scripts/template_import.py api
```

再把 `openapi.json` 里 `servers[0].url` 改成同一个前缀，重新导入。

**C. 对象存储（TOS/OSS）静态托管**：把 `docs/` 全部上传，开静态网站，同上换 `GZH_PAGES_BASE` 重生成。

## 三、导插件（拿到取模板的能力）

HiAgent → 插件/工具 → 自定义插件 → 导入 **`hiagent/openapi.json`**，`servers.url` 填你的真实前缀。得到两个工具：

| 工具 | 作用 |
|---|---|
| `listTemplates` | 拉 91 套清单（id / kind / 分类 / 主色 / 字数 / 详情路径） |
| `getTemplate` | 按 id 取详情：shell 返回成品 `html`，theme 返回组件库 `library` |

## 四、不导插件也能用（保底方案）

用平台的 **HTTP 请求节点 / HTTP 工具**（大多数 HiAgent 版本都有），两个请求：

```
GET  <base>/api/index.json
GET  <base>/api/t/{{id}}/index.json
```

效果和插件完全一样，只是要自己建两个请求节点。

## 五、提示词

HiAgent 智能体配置 → 提示词框，把 [system-prompt.md](system-prompt.md) 全文粘进去（已含选型分流、排版必做 7 条、平台红线、交付禁忌）。

**不要粘 SKILL.md**：那份满是本地路径，云端读不到，会误导模型。

## 六、知识库（可选，只放两份）

只上传 `references/templates/catalog.md` 和 `references/theme-index.md`，帮模型做模糊推荐。

**不要**上传 `references/weixinhost/html/*.html`（75 个、1.4 MB）或 `docs/api/`：切片后取到残片 HTML，粘进公众号必然掉样式。正确做法是插件按 id 整份取。

## 七、选型台

用户说"我自己挑"时发他链接：

```
<base>/template-gallery.html
```

全部/成品壳/组件库切换、6 类题材筛选、搜索、成品壳真实渲染、每卡「复制 id」。

## 八、验证（导入后先跑这三句）

1. 「有什么公众号模板」→ 应回选型台链接 + 6 个题材，不是背一串虚构模板名。
2. 「用 warm_story 排这篇：……」→ 应调 `getTemplate`，按成品 HTML 套壳，输出必须带 `<span leaf="">`。
3. 「帮我把这篇排版」→ 走 theme 或简约通用 shell，且不主动加署名/点赞文案。

## 九、上新模板

```bash
python scripts/template_import.py weixinhost   # 抓站 + 入册 + 重建 catalog/gallery/api
git add -A && git commit -m "sync templates" && git push
```

HiAgent 侧不用改配置（接口路径不变，只多了新 id）。
