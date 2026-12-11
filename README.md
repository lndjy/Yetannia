# 耶坦尼娅 Yetannia —《杀戮尖塔 2》角色 Mod

为《杀戮尖塔 2》加入《千年之旅：ELF》的角色 **耶坦尼娅**：**82 张卡**、关键词**「先知」**、
专属遗物、**中英双语文案**、**中/日双语语音**（游戏内可切/可关），以及**逐帧动画**的战斗·营火·商人形象。

- 创意工坊（订阅即装）：<https://steamcommunity.com/sharedfiles/filedetails/?id=3819506337>
- 源码仓库：<https://github.com/lndjy/Yetannia>
- 开发文档 / 项目历史：[`docs/DEVELOPMENT.md`](docs/DEVELOPMENT.md)
- 发布流程（含发布前的安全与隐私检查）：[`docs/RELEASE-WORKFLOW.md`](docs/RELEASE-WORKFLOW.md)
- 当前版本：**v1.2.2**（以 `Yetannia/Yetannia.json` 为准；同时支持正式版 v0.111.1 与 beta 分支 v0.115.0）

> ### ✅ 正式版与 beta 双分支 · PUBLIC & BETA
>
> 本 Mod 同时支持《杀戮尖塔 2》**正式版 v0.111.1** 与 **beta 分支 v0.115.0**。
> 创意工坊条目不再锁定 beta；正式版和 beta 都可以直接订阅使用。
> 切换游戏分支后请重启游戏，并确认 BaseLib 与 Yetannia 都已启用。

## English

*The detailed documentation below is in Chinese. This section covers everything an English-speaking player needs.*

**Yetannia** is a fan-made character mod for *Slay the Spire 2* — it supports **both the public branch (v0.111.1) and the beta branch (v0.115.0)**.

- Steam Workshop (subscribe and play): <https://steamcommunity.com/sharedfiles/filedetails/?id=3819506337>
- Source code: <https://github.com/lndjy/Yetannia>

### Requirements

| | Requirement |
|---|---|
| Game | *Slay the Spire 2* **≥ 0.111.1**, on the **public or beta branch** |
| Dependency | **BaseLib ≥ 3.4.7** (Steam Workshop) |
| Launch | Start the game **through Steam** |
| After installing | Enable both mods once in the in-game **Mods** list |

### Installation (Workshop, recommended)

1. Subscribe to **BaseLib** on the Workshop (author **Alchyr**; also on [GitHub releases](https://github.com/Alchyr/BaseLib-StS2/releases)). It must be **≥ 3.4.7** — this mod will not load without it.
2. Subscribe to **[Yetannia](https://steamcommunity.com/sharedfiles/filedetails/?id=3819506337)**.
   **Do not also unpack the zip into `mods\Yetannia`** — a local copy shadows the Workshop build and causes version mismatches.
3. Launch the game from Steam on either the **public branch** or the **beta branch** (the mod supports both; restart the game after changing branches).
4. Open **Mods** from the main menu and make sure both BaseLib and Yetannia are enabled.
5. Restart the game. Yetannia appears on the character-select screen; the character does not need to be unlocked.

### Manual installation (zip)

**Not recommended, and the Workshop description no longer documents it.** A local `mods\Yetannia` copy shadows the Workshop version (the game logs *loaded both via Steam and local mods directory*) and is the usual reason a player sees an old version. Subscribe on the Workshop instead; if you must test a local build, delete/rename `mods\Yetannia` afterwards.

### What this mod adds

- **New character**: Yetannia, 70 HP, with a 10-card starter deck (4× Strike, 4× Defend, Evade, Probe), a purple card frame, and custom energy orb / map icon / character-select portrait.
- **82 cards**: 4 Basic, 2 Ancient, 18 Common, 32 Uncommon, 24 Rare, 2 Status; 26 Attacks, 37 Skills, 17 Powers, 2 Statuses. Six cards are multiplayer-only.
- **The "Prophet" keyword**: when a card moves from your draw pile to your discard pile, its Prophet effect triggers. Being discarded from your hand does **not** trigger it.
- **Relics**: the starter relic **Prophet's Hair Ornament** (Scry 5) and its Orobas replacement **Prophet's Crown** (Scry 10), plus Agate's Potion Belt, Prophet's Bracelet, and a currently placeholder-named foresight charm.
- **Voice**: 11 voiced moments (attack, skill, fatal damage, character select, run start, combat start, card reward, campfire, shop, event, relic), with an in-game **Voice language = Chinese / Japanese / Off** setting (default Japanese). "Off" silences only her lines and never touches the base game's audio.
- **Dedicated dialogue** for the nine Ancients: Neow / Orobas / Pael / Vakuu / Tanx / Tezcatara / Nonupeipe / Darv / The Architect.
- **Animated figures** in combat, at the campfire and in shops — frame-by-frame animation, not static portraits.

### Language support

- **Card, power, relic, keyword and character text is available in both Chinese and English** and follows the game's language setting. Other game languages currently fall back to Chinese.
- The nine Ancients' **dialogue lines are Chinese-only for now**, in English mode as well (translation is in progress).
- Voice audio is Chinese and Japanese only — there is no English dub.

### Known limitations

- Multiplayer logic is written against the game's own API contract but has not been tested in a real two-player run yet.
- In multiplayer, every player must use the same mod set and the same versions (the game compares mod lists and blocks mismatches).
- "Scry" itself is not a hoverable keyword; currently only Guiding Light carries a Scry hover tip.
- The full card table at the bottom of this README is auto-generated in Chinese; in game, card names and text are shown in your language.

### Bug reports

- Log file: `%APPDATA%\SlayTheSpire2\logs\godot.log`. Every line starting with `[Yetannia]` is useful, especially the `self-check` lines: they state whether the mod loaded, whether all 82 cards registered, and whether card art loaded.
- Include the **card name and the situation** (how many enemies, what was in hand, how many Prophet triggers had happened).
- For a Scry card that gets stuck (the card sits in the middle of the screen and never resolves), please also include the `[scry]` lines from the log.
- Report on the Workshop page or open an issue at <https://github.com/lndjy/Yetannia/issues>.

### Building from source (short version)

Requires the **.NET 9 SDK**, **Godot 4.5.1** (only to export the art `.pck`), the **game itself on the public or beta branch** (for its assemblies; the release DLL is built against public v0.111.1), and the **BaseLib NuGet package** (3.4.7 for the release build, 3.4.8 for the beta compile-check). The release build must pass both `-p:Sts2DataDir="<public data_sts2_windows_x86_64>"` and `-p:BaseLibVersion=3.4.7`; the full dual-branch commands, scripts and caveats are in `docs/RELEASE-WORKFLOW.md` §2. Voice audio is deliberately not committed, so a build from source has no voice.

### Credits

Yetannia is a fan work. Character, art and voice assets come from the Chinese mobile game 《千年之旅：ELF》. Not affiliated with MegaCrit (the developer of *Slay the Spire 2*) or with the rights holders of 《千年之旅：ELF》; all assets remain the property of their respective owners. Takedown requests will be honoured. BaseLib is developed by [Alchyr](https://github.com/Alchyr/BaseLib-StS2).

## 环境要求

| | 要求 | 为什么 |
|---|---|---|
| 游戏 | 《杀戮尖塔 2》**≥ 0.111.1**，正式版和 beta 分支都支持 | Mod 清单里 `min_game_version` 是 `0.111.1`；同一个构建同时兼容 v0.111.1 与 v0.115.0 |
| 前置 Mod | **BaseLib ≥ 3.4.7**（创意工坊订阅） | 没有它本 Mod 不会加载，日志里也不会有任何 `[Yetannia]` 字样 |
| 启动方式 | **必须从 Steam 启动游戏** | 直接双击 exe 启动会 Steam 初始化失败 |
| 安装之后 | 在游戏内 Mod 列表里**手动启用一次** | 游戏会把新装的 Mod 默认设成禁用，不启用永远不会加载 |

## 安装

### 方式一：创意工坊（推荐）

1. 订阅 **BaseLib**（创意工坊里搜 `BaseLib`，作者 **Alchyr**；也在
   [GitHub 发版](https://github.com/Alchyr/BaseLib-StS2/releases)）。**版本要 ≥ 3.4.7**——
   它是前置，版本不够本 Mod 不会加载。
2. 订阅 **[耶坦尼娅 Yetannia](https://steamcommunity.com/sharedfiles/filedetails/?id=3819506337)**。
3. 从 Steam 启动游戏，**正式版和 beta 分支都可以**；切换分支后请重启一次游戏。
4. 进主菜单 → **Mod 列表**，确认 BaseLib 和 Yetannia 都是「启用」。
5. 重启游戏。选人界面就会出现「耶坦尼娅」，**角色不需要解锁**，装上就能选。

### 方式二：手动安装（压缩包 / 自己打包）

1. 先订阅 BaseLib（同上）。
2. 把压缩包里的 `Yetannia` 文件夹整个解压到：

   ```
   <Steam>\steamapps\common\Slay the Spire 2\mods\
   ```

   解压完的层级应该是：

   ```
   ...\Slay the Spire 2\mods\Yetannia\Yetannia.dll
   ...\Slay the Spire 2\mods\Yetannia\Yetannia.json
   ...\Slay the Spire 2\mods\Yetannia\Yetannia.pck
   ```

3. 从 Steam 启动游戏 → 在 Mod 列表里启用 Yetannia → 重启。

> **第 3 步别跳过。** 游戏会把「尚未在设置里启用」的 Mod 记为 `is_enabled: false` 并跳过加载，
> 日志里是 `Skipping loading mod Yetannia, it is set to disabled in settings`。
> 这也正是「Mod 突然不生效了」最常见的原因：先去 Mod 列表看一眼。

## 这个 Mod 加了什么

### 角色

- 生命上限 **70**。
- 初始牌组 **10 张：4×打击 + 4×防御 + 回避 + 试探**。
- 卡框紫色，能量球 / 地图头像 / 选人立绘都是自制资源。

### 82 张卡

| 维度 | 明细 |
|---|---|
| 合计 | **82 张**（另有 1 张已删除的存档记录，不列入下面的卡牌总览） |
| 按稀有度 | 基础 4 / 先古 2 / 白 18 / 蓝 32 / 金 24 / 状态 2 |
| 按类型 | 攻击 26 / 技能 37 / 能力 17 / 状态 2 |
| 联机专属 | **6 张**：先知的指引、归途终尽之景、身先士卒、先知的援助、回应愿景之心、天之恩典 |
| 单机 | **76 张**（82 − 6） |

- 那 6 张联机专属牌用的是游戏自带的 `CardMultiplayerConstraint.MultiplayerOnly`，
  所以**单人局里它们不会出现在任何牌池、奖励或商店**，不需要你手动回避。
  反过来，其余 76 张单机牌在联机下也能正常使用。
- **全部 82 张卡都有自己的卡面**（`images/card_portraits/<卡 id>.png`）：两张先古卡
  （合击 / 引领之光）是 608×856 的竖幅大图，其余 80 张是 500×380，没有一张还在用占位图。
- 82 张的完整清单见下面「[卡牌总览](#卡牌总览)」，那张表由源码生成，不会和代码脱节。

### 关键词：先知

> 当此牌**从抽牌堆进入弃牌堆**时，触发本牌的先知效果。
> **从手牌被弃置不会触发**——这是词条本来的要求。

- 带「重放」的牌被弃置时，先知效果会触发同样次数；能力牌触发后和打出一样离开本场战斗
  （即「等效打出」，不会出现「效果发动了、牌还在，能再抽回来打一次」）。
- 先知效果里不询问玩家做选择（换堆不是玩家操作，没有真正的选择上下文）。

### 遗物

- 初始遗物 **先知发饰**：战斗开始时，**预见 5**。
- 在欧洛巴斯（Orobas）处替换初始遗物时获得的先古遗物 **先知头冠**：战斗开始时，**预见 10**。
- 其余普通遗物还有玛瑙的药水腰带、**希楠之约**（消耗状态牌时获得格挡），以及占位名的「未命名·预见」。
- **先知的手链**改为**事件遗物**：不再从普通宝箱 / 精英 / 首领的遗物掉落里出现，
  只能在事件「记忆先知」里获得；效果不变（所有问号事件新增「跳过拿 50 金币」选项）。

### 事件（v1.1.0 新增）

- **记忆先知**（共享事件，任意层都可能遇到）：献上自己的记忆，获得事件遗物**先知的手链**；
  在先知周围祈祷，获得 **50 金币**。
- **调和仪式**（**第三层限定**，且需要**所有玩家**都带着非永恒诅咒牌）：
  - 走入左侧**秩序**能量：移除随机一张非永恒诅咒牌，并**失去 10% 当前生命**；
  - 走入右侧**混乱**能量：**你每有一张诅咒牌，向卡组加入两张随机升级过的卡牌**。

### 语音（11 处）+ 游戏内设置

- **11 处语音**：攻击、技能、受到致命伤、选人、开局、战斗开始、卡牌奖励、营火、商店、事件、遗物。
- 游戏设置里会多出一项 **语音语言**，可选 **中文 / 日语 / 关闭**（默认为日语）。
- **「关闭」只让耶坦尼娅不出声，不会动游戏原版的任何音效。**

### 九位先古之民的专属对话

涅奥 / 欧洛巴斯 / 佩尔 / 瓦库 / 坦克斯 / 特兹卡塔拉 / 诺奴佩普 / 达弗 / 建筑师 ——
九位先古各有一套按访问次数推进的专属对话。

### 美术

- **战斗形象、营火、商人三处都是「会动的角色」**：从模型渲染出来的**逐帧动画**，不是静态立绘。
- 选人立绘（含未解锁时的剪影）、遗物图标、卡面上的费用图标、左下角能量球与能量文字图标、
  地图头像都是自制资源，不沿用原版。

## 语音语言怎么设置

1. 主菜单 → **设置（Settings）** → 找到 **语音 Voice** 分组下的 **语音语言**。
2. 选择 **中文** / **日语** / **关闭**。
3. 「关闭」只影响耶坦尼娅的台词，**不影响原版音效**；随时可以再打开。

## 更新记录

### v1.2.2（适配 beta v0.115.0）
- **适配《杀戮尖塔 2》beta 分支 v0.115.0**，仍保持正式版 v0.111.1 的双分支兼容。
- beta v0.115.0 主要调整原版卡；Mod 代码与卡池无需改数值，公共构建通过 beta 编译检查与 v0.115 游戏内自检。
- 最低游戏版本仍为 **0.111.1**，最低 BaseLib 仍为 **3.4.7**。

### v1.2.1（正式版 / beta 双分支兼容）
- **同时支持《杀戮尖塔 2》正式版 v0.111.1 与 beta 分支 v0.114.0**，同一个创意工坊构建、同一个 zip。
- 公开分支与 beta 分支的接口差异改用反射兼容层处理（`EventModel.IsShared`、`CharacterModel.ShortTitle`、`CardModel.UpgradeInternal` 的签名差异），不再依赖单一分支。
- 最低游戏版本调整为 **0.111.1**，最低 BaseLib 调整为 **3.4.7**；beta 玩家继续使用 BaseLib 3.4.8。
- 创意工坊条目不再限制 beta 分支。

### v1.2.0（适配游戏 v0.114.0）

- **适配《杀戮尖塔 2》v0.114.0 本体更新**（仅支持 beta 分支；需要 BaseLib 3.4.8+）。
- 修复 v0.114「恐惧模式（Dread）」选人界面里角色名显示成原始 key 的问题：补上 `shortTitle` 本地化。
- 「先知的手链」在多人合作投票事件（v0.114 共享事件）中保持不生效，避免不同玩家的选项列表 / 投票索引不一致导致数据不同步。
- 不再建议手动安装压缩包；只走创意工坊订阅（本地 mods 目录会顶掉工坊版）。

### v1.1.1（v1.1.0 热修复）

- 修复「临时力量」「临时敏捷」在状态栏里显示成原始 key（`YETANNIA-TEMP_..._POWER.title`）的问题。
- 预见监控再补两处健壮性：战斗结束被跳过的预见不再误报 `STILL PENDING`；极端情况下（战斗还没真正
  进入进行中就已结束）也不会一直等下去。
- 发布流程新增硬性规则：**只要还有未修复/未验证项，就不上传**；全部通过后才发布或热更新。

### v1.1.0

- **新增两个事件**：
  - 「**记忆先知**」：献上自己的记忆 → 获得事件遗物**先知的手链**；在先知周围祈祷 → **50 金币**。
  - 「**调和仪式**」（**第三层限定**，需**所有玩家**都带着非永恒诅咒牌）：
    左侧秩序 → 移除随机一张非永恒诅咒牌并**失去 10% 当前生命**；
    右侧混乱 → **你每有一张诅咒牌，向卡组加入两张随机升级过的卡牌**。
- **先知的手链改为事件遗物**：不再从普通遗物掉落中出现，只能从「记忆先知」获得（效果不变）。
- **新增普通遗物 希楠之约**：每当你消耗一张状态牌，获得 **2 点格挡**。
- **全力进攻**（金卡）升级效果调整：**不再降到 0 费**，升级后仍是 1 费并**获得「保留」**。
- 两个新事件立绘与新遗物图标目前是**程序生成的占位图**，后续会替换为正式美术。
- 修复预见监控的一个诊断误报：战斗已经结束而被跳过的预见，不再在 300 秒后于日志里误报
  `STILL PENDING`（这会让「预见卡住」的反馈排查出现假线索）。玩法本身没有变化。
- 已在游戏 **v0.113.1** 上实测通过（最低要求仍是 v0.113.0、BaseLib 3.4.8+）。

### v1.0.9

- **适配《杀戮尖塔 2》v0.113.0 本体更新**：本体这次调整了多处接口，旧版本会加载失败。
  - 依赖升级到 **BaseLib 3.4.8**（需同为 3.4.8 或更高）。
  - 修复**角色选择 / 随机选人**的语音触发：本体改了选人方法的参数，旧的挂钩取不到角色模型，
    已改为从选人按钮读取。
  - 其余功能（卡牌/遗物/能力、预见、营火与商店模型、联机数值同步）已按新接口回归通过。
- 现在要求游戏 **>= v0.113.0**；仍在 beta 分支上开发与测试。

### v1.0.8

- **联机不再因两档数值不同而报「数据不同步」**：主机和客机的「卡牌数值」档位不一致时，客机会在进入
  对局前**自动改用主机的档位**（以主机为准）。本次对局的卡牌数值因此两机一致；卡面**文字**仍是游戏
  加载时生成的，所以文字要等下次启动才跟上（数值不会再出错）；客机的档位会写回本地设置，
  下次启动仍保持主机的档位。
- **东尼测试版**：**挺身而出** 的格挡改为**敲前 13 / 敲后 15**（原版仍是 16，且升级不加格挡）。
  东尼档与原版不同的卡因此从 12 张变成 **13 张**，卡牌表现已同时维护两档数值。

### v1.0.7

- **修复**：v1.0.6 把战斗立绘按 1.5 倍重渲染后，**营火（火堆）和商店（商人）的角色模型错位 / 破碎**。
  原因是这两个场景的帧区域还是旧图集的坐标，没有跟着新图集重建。现已重新生成，两处的模型与战斗立绘
  尺寸、站位一致。
- 立绘清晰度提升本身是 v1.0.6 的内容，本版只修好它带出来的这两处场景。

### v1.0.6

- **战斗立绘重渲染**：把 3D 模型按 1.5 倍分辨率重新渲染成翻页动画（人物源像素 179×216 → 253×305），
  但屏幕上的显示尺寸不变（仍是约 277px 高）。头发丝、金边、裙摆这些细节现在是「缩小显示」而不是
  「放大显示」，实机明显更清晰。代价是包体变大（pck 约 40MB → 57MB）。
- **联机手部图标重做**：多人游戏里显示在队友/选遗物处的那只手，原本是细长手臂 + 小拳头，现改为
  与原版同款的构图——手更大、小臂更短、袖子带褶皱并在底部渐隐；手指长度也比之前长了一截
  （食指 197px）。配色改为她的淡肤色 + 海军蓝袖子 + 金色星点。

### v1.0.5

- **纯爱幻想 / 幻想纯爱**（状态牌）：被消耗时**额外抽 1 张牌**（6 点随机伤害 / 4 点格挡不变）。
- **凯旋之路**（消耗状态牌时抽 1 张）：稀有度 **金卡 → 蓝卡**。
- **运筹帷幄**（手牌控顶、预见 8）：**增加「保留」、升为金卡**（「消耗」原本就有）。
- 以上三条对**原版与东尼测试版都生效**。
- 英文措辞修正：「东尼」是「安东尼」的简称，英文由 Tony 改为 **Anthony**（设置选项现在叫 `Anthony Test Build`）。

### v1.0.4

- **新增「卡牌数值」设置**：设置里可在 **原版** 与 **东尼测试版** 之间切换。测试版对 12 张卡
  （试探、合击、修顿、有条不紊、制敌机先、积厚成势、请君入瓮、背水一战、交叉防御、临危不乱、夹击之势、冰刃轮舞）
  采用另一套数值，**其余 70 张卡两档完全一致**。数值与卡面文字都在游戏加载时确定，**切换后需重启游戏**。
- **修复**：局外收益牌（积厚成势 / 致命洞察 / 天之恩典）不再能被局内随机印牌或战斗内转化生成
  （对齐原版狂宴 `CanBeGeneratedInCombat => false`）；它们仍正常出现在卡牌奖励与商店。
- **文案**：全面校对，修正错别字与中英不一致（如「眩晕」→「晕眩」、「费用」→「耗能」），
  8 个战斗内能力名统一成对应卡名。
- **英文补全**：九位先古的专属对话共 246 行已全部译成英文。

### v1.0.3

- 修复联机时「预见」在战斗结束瞬间卡住整局的问题；修好预见选牌界面的居中位置。

## 反馈问题

- 日志文件：`%APPDATA%\SlayTheSpire2\logs\godot.log`
  里面所有 `[Yetannia]` 开头的行都有用，尤其是几十行 `self-check`——它们会直接说明 Mod
  有没有加载成功、82 张卡有没有注册上、卡面有没有加载。
- 出问题的**卡名 + 当时场面**（几个敌人、手上有什么、之前触发过几次先知）。
- 如果是「预见」类卡牌卡住（牌停在屏幕中间不结算），请一并提供日志里的 `[scry]` 行。
- 反馈渠道：创意工坊留言 <https://steamcommunity.com/sharedfiles/filedetails/?id=3819506337>，
  或在 <https://github.com/lndjy/Yetannia/issues> 开 issue。

## 当前完成度与已知问题（说实话）

- **1 处名字还是占位名**：遗物「未命名·预见」（效果见上）。
  **82 张卡的名字全部是正式名，卡名占位 0 个；战斗里显示的能力名也都已换成正式名，没有占位名。**
- 全部 82 张卡都有自己的卡面；遗物图标、费用图标、能量球、能量文字图标、地图头像均已自制。
- 两个新事件（记忆先知 / 调和仪式）的立绘、以及「希楠之约」的图标，**目前是程序生成的占位图**，
  效果与流程都已实现，只等正式美术替换。
- 「预见」本身不是可悬停的关键词；目前只有「引领之光」带有预见的悬停提示。
- 英文版里，卡牌 / 能力 / 遗物 / 关键词 / 角色文本[b]以及九位先古的专属对话（共 246 行）都已提供英文[/b]；语音只有中文 / 日语。
- 联机（多人）逻辑是按原版实现与 API 契约写的，还没有真正跑过双人局实测。

## 从源码构建（开发者向）

这是一个**源码仓库**，不是只有成品。构建需要：

1. **.NET 9 SDK** —— `Yetannia/Yetannia.csproj` 是普通 `net9.0` 类库（刻意不用 `Godot.NET.Sdk`，
   因为 .NET 侧没有 Godot 场景和 C# 源码生成器）。
2. **Godot 4.5.1** —— 只用来导出美术包（`.tools/export-pck.ps1` 调用
   `.tools/godot/Godot_v4.5.1-stable_win64_console.exe`）。
3. **游戏本体（正式版或 beta 分支）** —— 编译要引用游戏自己的程序集；发布用的 DLL 以正式版 v0.111.1 为基准编译。`Yetannia/Sts2PathDiscovery.props`
   会自动在常见安装位置找 Slay the Spire 2，找不到时显式指定。发布构建必须按分支覆盖引用目录和
   BaseLib 版本（默认 `BaseLibVersion` 是 3.4.8，发布版用 3.4.7）：

   ```powershell
   .tools\dotnet\dotnet.exe build Yetannia\Yetannia.csproj -c Release --no-restore `
     -p:Sts2DataDir="<正式版>\data_sts2_windows_x86_64" -p:BaseLibVersion=3.4.7
   ```

   它会引用 `data_sts2_windows_x86_64` 下的 `sts2.dll` / `GodotSharp.dll` / `0Harmony.dll`。
   改完后再用 beta 引用目录（`-p:BaseLibVersion=3.4.8`）跑一次编译检查，但**打包用的仍是正式版引用
   构建出来的 DLL**。完整命令与双分支 QA 见 `docs/RELEASE-WORKFLOW.md` §2、§7.0。
4. **BaseLib 的 NuGet 包**（`Alchyr.Sts2.BaseLib`；发布版编译用 3.4.7，beta 编译检查用 3.4.8）。

两个脚本：

| 脚本 | 作用 |
|---|---|
| `.tools/export-pck.ps1` | 把 `.tools/pckproject/` 里的美术导入并导出成 `Yetannia/build/Yetannia.pck`。**改了任何美术之后必须重跑**，否则游戏里还是旧图 |
| `.tools/package-mod.ps1` | 构建 Release + 刷新卡牌表 + 暂存 + 打成可以直接解压进 `mods\` 的 zip |

`.tools/pckproject/` 是一个**只有美术、没有任何 C# 的 Godot 工程**（`project.godot` +
`images/` + `scenes/` + `materials/` + `audio/`）。它存在的意义就是当导出源：
`.dll` 由 .NET 构建，`.pck` 由这个工程导出，两边互不干扰。里面还有个坑值得知道：
`project.godot` 里设了 `export/convert_text_resources_to_binary=false`，否则 Godot 会把
`.tscn` 转成二进制 + `.remap`，导致运行时 `scene.ResourcePath` 与注册的
`res://Yetannia/scenes/...` 对不上，BaseLib 的场景转换会**静默失效**。

**从零克隆能做什么、不能做什么（如实说）：**

- 能：构建出 `Yetannia.dll`；用 `.tools/pckproject/` 里已入库的全部卡面 / 立绘 / 场景
  导出 `.pck`；打包成 zip。
- **不能一步到位：语音音频是刻意不入库的**（`.gitignore` 忽略
  `.tools/pckproject/Yetannia/audio/voice/` 和 `*.ogg`，因为语音素材来自原游戏、有版权顾虑）。
  所以**从源码构建出来的 Mod 是没有语音的**：设置里的「语音语言」还在，但不会出声，
  只会在日志里留下一行 `[voice] missing audio file, playing nothing: ...` 警告
  （这是设计好的降级路径，不报错、不会卡住游戏）。想要语音请用创意工坊版本或发行 zip。
- 便携工具链也不入库：`.tools/dotnet/`（.NET 9 SDK）、`.tools/godot/`（Godot 4.5.1）、
  `.tools/src/` 都被忽略，需要自己装。
- `Yetannia/nuget.config` 目前指向作者本机的本地 NuGet 代理，只适用于作者的开发环境。
  在其他环境构建时，请把它改成 `https://api.nuget.org/v3/index.json`，或删掉这一项让 NuGet 走官方源。
- `.tools/cards-xlsx.js` 会同时生成 `Yetannia-卡牌表.xlsx`（**该 xlsx 不入库**，按需本地生成）
  和 README 里那段卡表；`package-mod.ps1` 每次打包都会跑它，所以卡表不会掉队。

## 联机

- 6 张联机专属牌见上面「82 张卡」；它们靠游戏自带的 `CardMultiplayerConstraint` 自动从单人牌池里筛掉。
- ⚠️ **联机时所有玩家必须装同一套 Mod 且版本一致**：游戏会比对双方的 Mod 列表，
  不一致会直接拦下来；BaseLib 同理。
- 联机逻辑尚未经过双人局实测（见「当前完成度」）。

## 致谢与声明

- 角色、立绘与语音素材来自游戏 **《千年之旅：ELF》**（[角色页](https://wiki.biligame.com/elf/%E8%80%B6%E5%9D%A6%E5%B0%BC%E5%A8%85)）。
- 本 Mod 是**同人作品（fan work）**，与 MegaCrit（《杀戮尖塔 2》的开发商）以及
  《千年之旅：ELF》的官方均无关联；相关素材版权归各自权利人所有。
- **如有异议请联系我下架（takedown on request）。**
- 前置依赖 **BaseLib** 由 [Alchyr](https://github.com/Alchyr/BaseLib-StS2) 开发。

## 卡牌总览

> 本节表格**由 `.tools/cards-xlsx.js` 从源码生成**（`package-mod.ps1` 每次打包都会自动刷新），
> **请勿手改**——它是这份 README 里唯一由脚本维护的部分，改了下次打包就会被覆盖。
> 表格的列是：卡名 `类名` / 费用 / 类型 / 效果（`敲后：` 是升级后的变化）。
> 表下还会列出已删除的存档记录。想按稀有度/类型看统计，见上面「82 张卡」一节。

<!-- BEGIN CARD TABLE (generated by .tools/cards-xlsx.js - do not edit by hand) -->
**共 82 张。**

**基础（Basic），4 张**

| 卡 | 费 | 类型 | 效果 |
|---|---|---|---|
| 打击 `YetanniaStrike` | 1 | 攻击 | 造成 6 点伤害。<br>敲后：伤害 6→9。 |
| 防御 `YetanniaDefend` | 1 | 技能 | 获得 5 点格挡。<br>敲后：格挡 5→8。 |
| 回避 `ForesightWard` | 0 | 技能 | 获得 3 点格挡。 先知：获得 4 点格挡。<br>敲后：格挡 3→4；先知格挡 4→6。 |
| 试探 `OminousDecree` | 1 | 攻击 | 对所有敌人造成 6 点伤害，并给予所有敌人 1 层易伤和 1 层虚弱。 先知：效果与打出相同。<br>敲后：费用 1→0；伤害与层数不变。 |

**先古（Ancient），2 张**

| 卡 | 费 | 类型 | 效果 |
|---|---|---|---|
| 合击 `OminousDecreeTranscendent` | 1 | 攻击 | 给予所有敌人 2 层易伤和 2 层虚弱，并造成 15 点伤害。 先知：效果与打出相同。<br>敲后：费用 1→0，伤害 15→20。 （走「古老之牙」路线时替换初始卡「试探」） |
| 引领之光 `DarvsProphecy` | 3 | 技能 | 固有。预见你的抽牌堆。消耗。<br>敲后：费用 3→2。 （来自达弗的「陈旧的书卷」） |

**白（Common），18 张**

| 卡 | 费 | 类型 | 效果 |
|---|---|---|---|
| 挥舞 `GlimpseFate` | 0 | 技能 | 预见 1。抽 1 张牌。<br>敲后：预见 1→2。 |
| 高举旗帜 `Divination` | 1 | 技能 | 预见 3。抽 2 张牌。<br>敲后：预见 3→4。 |
| 横扫 `PropheticCleave` | 1 | 攻击 | 对所有敌人造成 10 点伤害。 先知。<br>敲后：伤害 10→14。 |
| 后撤 `WardOfForesight` | 2 | 技能 | 获得 7 点格挡。 先知。<br>敲后：格挡 7→10。 |
| 先制 `CutThroughFate` | 1 | 攻击 | 造成 7 点伤害。预见 2。抽 1 张牌。<br>敲后：伤害 7→9，预见 2→3。 |
| 修顿 `ThirdEye` | 1 | 技能 | 获得 7 点格挡。预见 3。<br>敲后：格挡 7→9，预见 3→5。 |
| 预备 `RearrangedFate` | 0 | 技能 | 将任意数量的手牌放到抽牌堆顶。消耗、保留。<br>敲后：去掉消耗。 |
| 奋不顾身 `RecklessCharge` | 0 | 攻击 | 造成 11 点伤害。将一张晕眩加入你的弃牌堆。<br>敲后：伤害 11→15。 |
| 伺机而动 `WaitForTheMoment` | 2 | 攻击 | 造成 12 点伤害。如果你在本回合内预见过牌，获得 2 点能量。<br>敲后：伤害 12→16。 |
| 斩铁波 `IronWave` | 0 | 攻击 | 造成 4 点伤害，获得 3 点格挡。<br>敲后：伤害 4→5，格挡 3→5。 |
| 交叉防御 `TwinBulwark` | 1 | 技能 | 获得 5 点格挡，2 次。<br>敲后：格挡 5→7。 |
| 水色之舞 `CounterStrike` | 0 | 攻击 | 造成 11 点伤害。 只有当敌人的意图是攻击时才能打出。<br>敲后：伤害 11→15。 |
| 众志成城 `PatientBulwark` | 4 | 技能 | 获得 18 点格挡。 每当你抽到这张牌时，这张牌的耗能减少1。<br>敲后：费用 4→3。 |
| 霜色华斩 `PatientStrike` | 4 | 攻击 | 造成 26 点伤害。 每当你抽到这张牌时，这张牌的耗能减少1。<br>敲后：费用 4→3。 |
| 风中笑颜 `ReinforceStatus` | 1 | 攻击 | 造成 11 点伤害，将一张幻想纯爱加入你的手牌。<br>敲后：伤害 11→15。 |
| 火中白花 `SupplyStatus` | 1 | 技能 | 获得 10 点格挡，将一张纯爱幻想加入你的手牌。<br>敲后：格挡 10→13。 |
| 常备不懈 `ShuffleStatus` | 0 | 攻击 | 造成 7 点伤害，随机将一张纯爱幻想或幻想纯爱放入你的抽牌堆。<br>敲后：伤害 7→10。 |
| 天之恩典 `SharedRegen` | 0 | 技能 | 所有玩家获得 2 点再生。消耗。<br>敲后：再生 2→3。 ※ 联机专属。 |

**蓝（Uncommon），32 张**

| 卡 | 费 | 类型 | 效果 |
|---|---|---|---|
| 先知打击 `BuildingMomentum` | 1 | 攻击 | 造成 6 点伤害。你每拥有 1 张先知牌，此牌额外造成 2 点伤害。 先知。<br>敲后：伤害 6→9，每张增量 2→3。 |
| 白刃乱舞 `FlurryStrike` | 1 | 攻击 | 造成 3 点伤害 X 次。X 为本回合此前打出的牌数。<br>敲后：伤害 3→4。 |
| 按部就班 `BalancedInsight` | 3 | 能力 | 获得 1 点力量与 1 点敏捷。 先知。<br>敲后：力量 1→2，敏捷 1→2。 |
| 厚积薄发 `AccumulatedFate` | 1 | 攻击 | 对所有敌人造成 6 点伤害。本场战斗中每触发一次先知效果，此牌伤害 +3。（卡面另显示本场已触发先知次数） 先知。<br>敲后：伤害 6→9，每次增量 +3→+4。 |
| 引蛇出洞 `UnplayedOmen` | 0 | 技能 | 不能被打出。 先知：抽 2 张牌。<br>敲后：抽牌 2→3。 |
| 蓄势待发 `LatentPower` | 0 | 技能 | 不能被打出。 先知：获得 1 点能量。<br>敲后：能量 1→2。 |
| 抉择 `PurifyingVision` | 1 | 技能 | 预见 2。消耗因此被弃置的牌。抽 2 张牌。<br>敲后：抽牌 2→3。 |
| 有条不紊 `Foresight` | 1 | 能力 | 在你的回合开始时（抽 5 张之前），预见 3。<br>敲后：预见 3→4。 |
| 步步为营 `Nirvana` | 1 | 能力 | 每当你预见时，获得 3 点格挡。<br>敲后：格挡 3→4。 |
| 回马枪 `Weave` | 0 | 攻击 | 造成 4 点伤害。每当你预见时，将此牌从弃牌堆移回你的手牌。<br>敲后：伤害 4→6。 |
| 制敌机先 `SeizeTheInitiative` | 1 | 攻击 | 造成 9 点伤害。如果目标敌人的意图是攻击，给予其 2 层虚弱。<br>敲后：伤害 9→12。 |
| 奇袭 `Ambush` | 1 | 技能 | 给予 2 层易伤，获得 1 点力量。如果目标敌人的意图不是攻击，则获得的力量翻倍。<br>敲后：易伤 2→3，力量 1→2。 |
| 先见之明 `Prescience` | 0 | 技能 | 固有。预见 3，抽 2 张牌。消耗。<br>敲后：预见 3→4，抽牌 2→3。 |
| 韬光养晦 `BideTime` | 1 | 技能 | 在本回合保留你的手牌。将手牌中任意数量的牌置于抽牌堆顶。下回合获得 1 点能量。<br>敲后：下回合能量 1→2。 |
| 水色睿智 `DelayedEcho` | 0 | 技能 | 获得 2 点能量。本回合结束时，将这张牌的一张复制加入你的弃牌堆。 消耗。<br>敲后：能量 2→3。 |
| 藏器待时 `ScryMight` | 1 | 能力 | 打出后每累计预见 6 张牌，获得 1 点力量。<br>敲后：阈值 6→4。 |
| 后发先制 `ScryAgility` | 1 | 能力 | 打出后每累计预见 7 张牌，获得 1 点敏捷。<br>敲后：阈值 7→5。 |
| 挺身而出 `UnnamedTechnique` | 2 | 技能 | 获得 16 点格挡。给予自己 1 层虚弱。下回合获得 1 点能量。<br>敲后：下回合能量 1→2（格挡与虚弱不变）。 |
| 能量调和 `Equilibrium` | 1 | 技能 | 如果本回合你打出的先知牌数和非先知牌数相等，从抽牌堆中选择一张先知牌和一张非先知牌加入手牌。 （本回合已打出先知牌 a 张，非先知牌 b 张） 保留、消耗。<br>敲后：费用 1→0。 |
| 现场休整 `Reclaim` | 1 | 技能 | 将弃牌堆中至多 2 张牌放到抽牌堆顶。<br>敲后：获得保留。 |
| 严阵以待 `ForecastBulwark` | X | 技能 | 获得 7X 点格挡。下个回合开始时预见 X。<br>敲后：格挡 7X→9X。 |
| 命定的抗争 `GrowingStrike` | 2 | 攻击 | 造成 18 点伤害。虚无。 当这张牌被消耗时，本局游戏中它的伤害永久+2。<br>敲后：伤害 18→26。 |
| 银铃响起之时 `RisingMight` | 1 | 技能 | 获得 3 点临时力量。如果本回合已经打出超过 2 张攻击牌，改为永久获得，并且下回合额外抽 2 张牌。<br>敲后：力量 3→4。 |
| 临危不乱 `SteadyAgility` | 1 | 技能 | 获得 2 点临时敏捷。如果本回合未受到过伤害，改为永久获得，并且下回合额外获得 2 点能量。<br>敲后：敏捷 2→3。 |
| 趁势而动 `PurifyStatus` | 1 | 能力 | 每回合你抽到的前 1 张状态牌会被消耗。<br>敲后：前 2 张。 |
| 破釜沉舟 `DetonateStatus` | 2 | 攻击 | 消耗你手中全部状态牌，造成 16 点伤害。<br>敲后：伤害 16→22。 |
| 少女幻想之忆 `TransmuteStatus` | 1 | 技能 | 将你抽牌堆、手牌、弃牌堆的所有状态牌随机变为纯爱幻想或幻想纯爱。消耗。<br>敲后：去掉消耗。 |
| 冰刃连斩 `ExhaustBlast` | 1 | 能力 | 每当你消耗一张牌，对所有敌人造成 3 点伤害。<br>敲后：伤害 3→4。 |
| 凯旋之路 `StatusDraw` | 2 | 能力 | 当你消耗一张状态牌时，抽一张牌。<br>敲后：费用 2→1。 |
| 身先士卒 `SharedFocus` | 1 | 能力 | 所有玩家获得 1 点敏捷。<br>敲后：费用 1→0。 ※ 联机专属。 |
| 先知的援助 `GiftOfTime` | 3 | 技能 | 选择一名其他角色。该角色本回合结束时，获得一个额外回合。 结束你的回合。 消耗。<br>敲后：费用 3→2。 ※ 联机专属。 |
| 回应愿景之心 `SharedMight` | 1 | 能力 | 选择一名队友。本场战斗中，当你获得力量或敏捷时（不因此牌），其获得等量的力量或敏捷。<br>敲后：固有。 ※ 联机专属。 |

**金（Rare），24 张**

| 卡 | 费 | 类型 | 效果 |
|---|---|---|---|
| 运筹帷幄 `TestSkill` | 0 | 技能 | 将你的所有手牌置于抽牌堆顶，预见 8，然后抽取等量的牌。 保留、消耗。<br>敲后：预见 8→10。 |
| 未雨绸缪 `PropheticStudy` | 2 | 能力 | 每当你预见时，抽 1 张牌。<br>敲后：费用 2→1。 |
| 积厚成势 `FatedVitality` | 1 | 技能 | 打出时，获得卡面上显示的数字点生命上限（基础 2）。 先知：只把卡面数字抬高 2（不给血上限），本场最多累计到 8。 消耗。<br>敲后：基础 2→3；先知增量 +2→+3，上限 8→12。 |
| 殚精竭虑 `CycleOfProphecy` | 0 | 能力 | 获得 2 点能量。预见 2。抽 2 张牌。 下个回合开始时，将一张晕眩加入你的弃牌堆。<br>敲后：能量 2→3，预见 2→3，抽牌 2→3。 |
| 背水一战 `GrandProphecy` | 2 | 技能 | 预见 6。消耗因此被弃置的牌，并触发它们的先知效果。抽取剩下的牌。<br>敲后：预见 6→8。 |
| 请君入瓮 `TestAttack` | 1 | 攻击 | 造成 12 点伤害。 先知：对随机目标打出此牌，然后此牌伤害翻倍。<br>敲后：伤害 12→16。 |
| 重整旗鼓 `Regroup` | 1 | 技能 | 消耗你抽牌堆、弃牌堆和手牌中的所有状态牌。<br>敲后：费用 1→0。 |
| 全力进攻 `AllOutAttack` | 1 | 技能 | 你手牌中所有牌的耗能降低 1 点，直到它被打出。<br>敲后：这张牌自己的费用不变（仍为 1 费），获得「保留」。 |
| 冰刃轮舞 `ShuffleReplay` | 2 | 攻击 | 对所有敌人造成 5 点伤害，4 次。 本场战斗中你每洗牌一次，这张牌获得重放 1。<br>敲后：次数 4→5。 |
| 因果切断 `FatalInsight` | 2 | 攻击 | 造成 13 点伤害。如果击杀目标，永久升级你打出的上一张牌。 消耗。<br>敲后：伤害 13→16。 |
| 夹击之势 `EmpoweredVolley` | X | 攻击 | 重复 X 次：获得 1 点力量，对随机敌人造成 10 点伤害。<br>敲后：伤害 10→14。 |
| 星光破晓之刻 `Judgement` | 1 | 能力 | 拥有易伤的敌人受到的伤害增加 25%。拥有虚弱的敌人造成的伤害减少 15%。<br>敲后：固有。 |
| 纯爱药丸 `PureLovePill` | 1 | 技能 | 获得 10 点格挡，获得 1 层人工制品。消耗。<br>敲后：格挡 10→14。 |
| 纯爱形态 `PureLoveForm` | 2 | 能力 | 本场战斗中，当你从抽牌堆弃置非先知牌时，使其耗能变为 0，直到你下次打出它。<br>敲后：费用 2→1。 |
| 长驱直入 `Settlement` | 1 | 攻击 | 对所有敌人造成 11 点伤害。敌人身上每有一种负面状态，伤害+4。<br>敲后：伤害 11→15，加成 4→5。 |
| 她眼中的世界 `Insight` | 2 | 能力 | 每回合第一次打出攻击牌时，获得 1 点能量；第一次打出技能牌时，抽 1 张牌；第一次打出能力牌时，预见 2。 虚无。<br>敲后：去掉虚无。 |
| 剑之所指 `FreeStatus` | 1 | 能力 | 你可以免费打出你的纯爱幻想和幻想纯爱。<br>敲后：固有。 |
| 心之所向 `DoubleStatus` | 1 | 能力 | 你的纯爱幻想和幻想纯爱造成的伤害、获得的格挡翻倍。<br>敲后：固有。 |
| 纵冰横霜 `MassStrikeStrike` | 1 | 攻击 | 造成 18 点伤害，将两张纯爱幻想加入你的手牌。<br>敲后：伤害 18→23。 |
| 凛冽冰轮 `MassDefendDefend` | 2 | 攻击 | 对全体敌人造成 21 点伤害，将两张幻想纯爱加入你的弃牌堆。<br>敲后：伤害 21→28。 |
| 先知的指引 `GuidanceOfTheProphet` | 1 | 技能 | 从三张随机能力牌中选择一张加入手牌，本回合免费打出。 将此牌放入随机一名队友的弃牌堆。<br>敲后：那三张能力牌是已升级的。 ※ 联机专属。 |
| 归途终尽之景 `EmberBoon` | 1 | 技能 | 选择一名队友。本场战斗中，该角色每消耗一张牌，随机生成一张牌加入其手牌。此效果不可叠加。 消耗。<br>敲后：生成的是已升级的牌。 ※ 联机专属。 |
| 回溯 `Retrospect` | X | 技能 | 随机打出你弃牌堆的 X 张牌。<br>敲后：X → X+1。 |
| 星痕化 `StarscarForm` | 2 | 技能 | 下个回合，获得 1 层无实体。消耗。<br>敲后：费用 2→1。 |

**状态（Status），2 张**

| 卡 | 费 | 类型 | 效果 |
|---|---|---|---|
| 纯爱幻想 `StrikeStrike` | 1 | 状态 | 当此牌被消耗时，对随机敌人造成 6 点伤害，然后抽 1 张牌。消耗。 |
| 幻想纯爱 `DefendDefend` | 1 | 状态 | 当此牌被消耗时，获得 4 点格挡，然后抽 1 张牌。消耗。 |

> 不列入上表的记录项（已删除，仅作存档）：试探打击（已删除）。
<!-- END CARD TABLE -->

## 开发文档与历史

- 面向开发者的构建、踩坑、内部机制笔记，以及**项目历史（原 README 的全文）**：
  [`docs/DEVELOPMENT.md`](docs/DEVELOPMENT.md)。
  那份文件里的数字是写下当时的状态，不代表当前版本；当前数值以本文与代码为准。
- 卡表生成脚本：`.tools/cards-xlsx.js`；打包脚本：`.tools/package-mod.ps1`。
