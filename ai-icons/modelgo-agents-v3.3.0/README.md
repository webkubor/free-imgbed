# AI 与 Agent 图标

从公开 npm 包 `@model-go/icons@3.3.0` 导出的静态 SVG，覆盖全部 146 个 Agent，以及 219 个第三方 AI 厂商、模型与平台条目。品牌目录筛除 ModelGo 自身条目。保留包中方形图标的 color、mono 变体。每个 SVG 与 npm 包内对应内容逐字节一致。

其中 12 个 Agent 变体与 13 个 AI 品牌变体由上游将 PNG 内嵌于 SVG。清单用 `embeddedRaster` 标记，实际清晰度由内嵌位图决定。

## 接入

读取同目录的 `manifest.json`。`agents` 和 `brands` 各自保留原始展示名、别名、颜色、`sourceSlug` 及来源元数据，`slug` 使用小写连字符命名。两组各自解析别名，Agent 使用 `agentAliasIndex`，AI 品牌使用 `aliasIndex`。先去掉输入末尾的 `.color` 或 `.mono`，再转小写并移除字母、数字和中文之外的字符。`integrationAliases` 补充 `hermes` 到 `hermes-agent`，此映射由图床维护。

品牌元数据中的 `iconFrom`、`vendorOf` 沿用上游大小写，引用目标以 `sourceSlug` 查找。需要复现上游厂商让位逻辑时，解析别名后沿 `iconFrom` 找到目标条目，再取目标的图标路径。

取条目的 `path` 即默认图标。有 color 时默认 color，其余使用 mono。指定变体时读取 `variants.color.path` 或 `variants.mono.path`，并检查该变体是否存在。`variants` 同时记录每个资源的 SHA-256。

所有 `path` 相对于仓库根目录，与 `delivery.rawBaseUrl` 或 `delivery.cdnBaseUrl` 拼接即可得到地址。相同字节的 SVG 共享同一 `path`，因此调用方应始终使用清单给出的路径。

| Agent | 默认文件 | 别名索引键 |
| --- | --- | --- |
| Claude Code | `claude-code.svg` | `claudecode` |
| Codex | `codex.svg` | `codex` |
| Hermes Agent | `hermes-agent.svg` | `hermesagent`，另有 `integrationAliases.hermes` |

例如 Claude Code 的 GitHub raw 地址如下。

```text
https://raw.githubusercontent.com/webkubor/free-imgbed/main/ai-icons/modelgo-agents-v3.3.0/claude-code.svg
```

`mono` 沿用上游变体名。其中使用 `currentColor` 的部分在内联 SVG 后会跟随文字颜色，通过 `<img>` 加载时通常显示为黑色。需要整体随宿主文字颜色变化时，可将 SVG 作为 CSS mask 使用。部分 mono 图标带有固定填色，彩色图标也沿用来源填色与比例。

## 来源与更新

`manifest.json` 的 `source` 记录 npm 下载地址、版本、包完整性摘要和上游清单文件名。授权全文见 `LICENSE-modelgo.txt`，品牌的额外来源与授权说明见 `NOTICE.md`。

更新时通过公开 npm registry 下载指定版本，校验 tarball 的 integrity，读取包内 SVG 数据及两个清单。先按全仓 SVG 内容哈希去重，已有资源由清单引用，新增资源逐个通过 `tools/add.sh` 导入，最后运行 `tools/check.sh` 并一并提交自动生成的 `INDEX.md`。本目录按版本命名，已发布路径保持稳定。品牌使用规范及额外授权说明跟随来源更新。
