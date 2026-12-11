# 品牌资产清单

本表记录自有项目和组织的**现役标识**。多个项目共用同一标识时，直接引用同一份素材。品牌条目以 `brand/*.json` 为准，画廊、评审页与 README 均由它生成。

## GitHub 组织

| 组织 | 现役标识 |
|---|---|
| [museav-ai](https://github.com/museav-ai) | `projects/museav-ai/logo.svg` |
| [supercli-site](https://github.com/supercli-site) | `projects/supercli/mark-v3.svg` + `projects/supercli/mark-v3-dark.svg` |
| [xianling-music](https://github.com/xianling-music) | `projects/xianling-music/logo-light.svg` + `projects/xianling-music/logo-dark.svg` |

## 项目标识

| 项目 | 现役标识 | 状态 |
|---|---|---|
| chat-mood-gen | `projects/chat-mood-gen/mark-v4.svg` + `projects/chat-mood-gen/mark-v4-dark.svg` | 青潮渐变，项目已实装 |
| claude-usage-statusline | `projects/claude-usage-statusline/mark-v3.svg` + `projects/claude-usage-statusline/mark-v3-dark.svg` | 定稿 |
| facet | `projects/facet/mark-v3.svg` + `projects/facet/mark-v3-dark.svg` | 定稿 |
| fovea | `projects/fovea/logo.svg` + `projects/fovea/logo-dark.svg` | 项目定稿 |
| free-imgbed | `projects/free-imgbed/mark-v3.svg` | 定稿 |
| [GHAM](https://gham.webkubor.online/) | `projects/gham/logo-v1.svg` + `projects/gham/favicon-v1.svg` | 登录页、侧栏与浏览器标签已上线 |
| harnessweight | `projects/harnessweight/logo.svg` + `projects/harnessweight/logo-dark.svg` | 项目定稿 |
| jianpu-editor | `projects/xianling-music/logo-light.svg` + `projects/xianling-music/logo-dark.svg` | 复用仙灵音乐组织标识 |
| kyvault | `projects/kyvault/app-preview.png` | Ky.app 现用图标，透明标志另附 |
| muse-tv | `projects/muse-tv/mark-v4.svg` | S2 银光署名，macOS 图标另附 |
| nativecrew | `nativecrew/logo.svg` | 项目定稿 |
| scorecard | `projects/scorecard/mark-v4.svg` | S2 品牌署名，深浅底共用 |
| supercli | `projects/supercli/mark-v3.svg` + `projects/supercli/mark-v3-dark.svg` | 定稿 |
| vite-plugin-agent-eyes | `projects/vite-plugin-agent-eyes/mark-v3.svg` + `projects/vite-plugin-agent-eyes/mark-v3-dark.svg` | 定稿 |
| voxflow | `projects/voxflow/mark-v3.svg` + `projects/voxflow/mark-v3-dark.svg` | 定稿 |
| wallpaper-generator | `projects/wallpaper-generator/mark-v4.svg` | 青柚绿定稿，搭配深色底 |
| xiaobai-kanban | `projects/xiaobai-kanban/logo.svg` + `projects/xiaobai-kanban/logo-dark.svg` | 网站导航现用标识 |

## 版本策略

- 图床只保留每项目的现役 logo；替换完成后清理弃用的旧版、过渡版和草稿。
- 替换标识时**先迁移使用方**（各项目 README、站点、博客数据），确认无引用后再移除旧文件。
- 跨仓替换期间可在 `transitionAssets` 登记临时共存的 SVG。使用方迁移后移除这些文件及登记。
- 已确认的母版若有专属留白，用 `subjectSpan` 记录 256 px 渲染实测的主体跨度，后续校验沿用这份测量。
- 深浅主题成对的文件（`mark-v3.svg` + `mark-v3-dark.svg`）视为同一版本，成对保留。
- banner、截图、favicon、OG 图不属于 logo，不在此表；也不自动冒充 logo。

## 查看现役标识

[现役标识预览](/design/logo-review.html)支持切换深浅背景和显示尺寸。

## 待设计或核验

- **Bloom for Typora**：项目仅有花形 favicon；README 目前展示 banner，需按主题品牌另行确定正式字标或 logo。
- **Boiling Snow**：README 顶部现有 banner/宣传图，不能仅凭文件名或 alt 文本认定它们是 logo。
- **有 banner、缺独立 logo**：Boiling Snow、Bloom for Typora、dsh-bloom-theme、ego-lite-ref。先保留现有 banner；在各项目确定专属视觉后再增补 logo。
- **未列入现役展示**：device-passport 的项目链接已无法解析。dsh-llm-hub 的插件入口使用另一枚图标，reel-kit 已迁移为 Muse TV，现役标识登记在 muse-tv 条目。原素材直链保留。
- **无可确认源图的自有项目**：ai-sse-kit、ui-craft、im-notify-kit、mlx-vlm-kit、path-guard、charmoji-sticker-skill、deadcode-reaper-skill、release-sync-skill、writing-standard-skills、suno-publisher、vite-plugin-refresh-guard 等。先保留文本标题，不自动生成相同模板的占位 logo。

后续新增：先核对项目源文件、视觉用途及名称；优先用合格 SVG。确认实际使用后写入 `brand/*.json` 并在本表登记，迁移使用方引用，最后刷新画廊与评审页。U 盘原始素材不动。
