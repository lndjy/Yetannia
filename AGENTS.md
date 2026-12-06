# AGENTS.md — 自动化代理入口

> **每次在本仓库做任何更新、修复或发布之前，先完整阅读 [`docs/RELEASE-WORKFLOW.md`](docs/RELEASE-WORKFLOW.md)，
> 并严格按它的清单执行。** 那个文件记录的是已经真实踩过、并且发出去过的坑，不是建议。

## 每次更新都必须满足的 10 条（细节见 workflow）

1. **卡牌表双档**：`Yetannia-卡牌表.xlsx` 必须同时维护「原版」和「东尼测试版」两档数值（workflow §6.1），
   生成器 `.tools/cards-xlsx.js` 会拒绝在漏维护时生成。
2. **双分支**：同一个构建必须同时支持正式版 v0.111.1 和 beta v0.114.0；包/工作坊不能锁 beta，
   正式版与 beta 都要分别跑 QA（§0.1、§2、§7.0）。
3. **独立 subagent 做 QA**：上传前必须由**另一个** subagent 跑实机验收，不能自己验自己（§7.1）；
   覆盖面必须包括**战斗 + 营火 + 商店**，以及本轮改动影响的其它场景；只看战斗的 sweep 算「未完成」。
4. **程序代替鼠标**：QA 与截图一律程序驱动（`PrintWindow` + `SW_SHOWNOACTIVATE`、`PostMessage`、
   游戏自带 `--autoslay`/QA harness），**不得接管用户的鼠标或键盘**、不得把游戏窗口置顶（§7.2）。
5. **更新视频**：每次更新必须发一个 B 站更新介绍视频，**全程实机、用游戏内截图/画面**介绍改动；
   禁止 PPT/卡面渲染页冒充实机（§10.1）。所有视频**先以“仅自己可见”上传**，用户看过并明确说
   “公开”后才能改为公开；未确认前保持 private。
6. **git 安全与隐私**：推送/发布前必须过安全与隐私检查（§8）；`README.md` 与 zip 内 `README.txt`
   是**写给用户看的**（安装、兼容性、更新内容、反馈方式），不是给实现者看的（§8.3）。
7. **收尾清理**：本轮结束前删除临时产物——QA 原始连拍、复制的浏览器/Steam profile、解密 cookie 临时文件、
   scratch 解包目录、`*.bak`；只保留报告引用的证据与下一轮需要的产物（§11）。
8. **诚实汇报**：按 §10 说明发布内容、哈希、测过什么、视频 BV，以及**明确列出没有验证的部分**。
9. **有问题不上传**：只要还有未修复/未验证项就不上传（热更新同样），全部关闭并在**同一构建**上复验后才能发布（§9.0）。
10. **QQ 群公告**：每次更新必须用键鼠插件操作当前登录的 QQ，在群 **1135190898** 发**群公告**，同步版本、更新内容、创意工坊链接和 B 站视频链接；发完要验证公告真的出现在群里（§10.2）。

## 快速定位

| 需要做的事 | 位置 |
|---|---|
| 发布流程 / 检查清单 | `docs/RELEASE-WORKFLOW.md` |
| 双分支构建 / QA | `docs/RELEASE-WORKFLOW.md` §0.1、§2、§7.0 |
| 联机测试方法 | `docs/MULTIPLAYER-TESTING.md` |
| 开发与历史 | `docs/DEVELOPMENT.md` |
| 版本号 | `Yetannia/Yetannia.json`、`.tools/mod-readme.txt`（用 `.tools/bump-version.ps1`） |
| 卡牌数值两档 | `Yetannia/Code/Config/CardBalance.cs`（`Original` / `TonyTest`） |
| 联机档位同步 | `Yetannia/Code/Config/CardBalanceSync.cs`（客机跟随主机） |
| 卡牌表生成 | `.tools/cards-xlsx.js` → `Yetannia-卡牌表.xlsx` |
| 打包 / 上传 | `.tools/package-mod.ps1`、`.tools/make-workshop.py`、`.tools/uploader/win/ModUploader.exe` |
| 更新视频（实机） | `docs/RELEASE-WORKFLOW.md` §10.1、`.tools/video/`、B站工作台 |
| QQ 群公告 | `docs/RELEASE-WORKFLOW.md` §10.2，QQ 群 **1135190898** |
| 视频 AI 配音 | `.tools/tts/`（固定用 `channel` preset；`python .tools/tts/voice.py --text "…" --out voice.mp3`） |
