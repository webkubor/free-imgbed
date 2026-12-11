# 目录约定

素材按类型分区，落点不对时 `tools/add.sh`、`imgbed push` 与 CI 都会拒绝（`tools/check-layout.sh`）。

| 目录 | 放什么 |
|---|---|
| `icons/social/` | 社交、电商、办公等平台图标，[社交平台图标包](/guide/social-icons)的素材、清单和来源说明 |
| `icons/ai/` | AI 厂商、模型与 Agent 图标，读 `manifest.json` 按别名查找 |
| `icons/bank/` | [银行徽标](/guide/bank-icons)，按银行代码查 `catalog.json` |
| `projects/<项目>/` | 自有项目的推广素材。现役标识用 `mark-v3.svg` + `mark-v3-dark.svg`（深浅成对）；其他素材用 `banner.*`、`og.*`、`demo.gif` + `demo.mp4`、`shot-*.png`。**每个项目只保留现役 logo，旧版不留在仓里** |
| `blog/` | 博客配图；`blog/projects/…` 为历史路径，只读保留 |
| `person/` | 个人照片 |
| `temp/YYYY-MM/` | 临时图（`add.sh` / `imgbed push` 默认落点） |

非素材目录：`brand/`（品牌登记 JSON）、`design/`（评审页）、`docs/`（本文档站）、`tools/`（脚本）、`web/`（R2 相册应用快照）。

新增图标分类（如 `icons/app/`）时，先改 `tools/check-layout.sh` 的 `ICON_KINDS` 和本页，再上传。目录名不带扩展名，不要建出 `xxx.png/` 这样的目录。

项目品牌的来源、共享关系与待设计项见 [品牌资产清单](https://github.com/webkubor/free-imgbed/blob/main/BRAND-ASSETS.md)。不要用 banner、截图或 favicon 自动冒充 logo；同一素材跨项目使用时共享一条链接。
