# AGENTS.md — AI 助手工作守则

## 这是什么

GitHub 开源项目**推广素材库**，同时是一套**开箱即用的 GitHub 免费图床方案**（fork 即用）：
logo / banner / OG 图 / 演示 GIF+MP4 / 宣传截图，GitHub raw + jsDelivr 分发。
内容仓，无构建无测试（`web/` 是 R2 相册应用快照，非图床本体）。
许可：代码 MIT（见 LICENSE），自有项目图片 © webkubor 保留所有权利；第三方素材遵循所在目录的来源与授权说明。

## 红线（CI 强制，2026-10-27 起）

- **图片 ≤ 2MB，视频 ≤ 10MB**，超限放 U 盘（`AI素材资源`）或 Cloudflare R2。
- **先压缩后进仓**：一律 `tools/add.sh`，提交前 `tools/check.sh` 预检。
- **同一路径不改名、不覆盖**（外链绑死路径）；但**图床只保留每项目现役 logo**，弃用版本在迁移完使用方后清理，不做历史留存。
- 品牌图库只登记已确认、已经在项目中使用的标识。未收到明确评审要求时，候选、评审页、截图和待评审记录留在工作目录。经授权的演示案例另行标注。
- **内容不重复**：同一素材全仓一份，新目录要放相同内容时引用已有外链。
- **原图不进仓**：U 盘是原图唯一权威来源。
- 文档站 UI 改动走[浏览器检查](docs/guide/ci.md#ui-检查)。除了运行检查，还要查看实际截图，确认对齐、层级和操作反馈。

## 目录约定

按类型分区，详见 [docs/guide/structure.md](docs/guide/structure.md)，由 `tools/check-layout.sh` 在 add.sh、imgbed push 与 CI 强制：

- 第三方品牌图标进 `icons/<分类>/`（social / ai / bank）；自有项目推广素材进 `projects/<项目名>/`。
- 确认归属和展示用途的正式标识才用 `logo.*` 命名。banner、截图、favicon 不冒充 logo。品牌来源及待设计项见 [BRAND-ASSETS.md](BRAND-ASSETS.md)，巡检用 `python3 tools/audit-brand.py`。
- 博客配图 `blog/`，个人照片 `person/`，临时图 `temp/YYYY-MM/`。
- 引用片段抄 [TEMPLATES.md](TEMPLATES.md)

## 历史

2026-12-11 顶层平铺的 50 多个目录按类型归入 `icons/` 与 `projects/`，本机各使用方链接同步改写；旧路径外链失效。

2026-10-27 已按 U 盘 MD5 比对清除 541 张重复图（443MB），旧「只进不出」政策废止，以 README 为准。
