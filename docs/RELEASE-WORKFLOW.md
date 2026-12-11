# Release workflow

The exact sequence for shipping a version of this mod. It exists because every step below has, at least
once, failed *silently* and shipped something wrong — a build that reported success while the project had
not actually loaded, a `.gitignore` whose rules were all inert, a debug symbol record leaking the
builder's home directory into the published binary. Each step therefore ends in an **observation**, not
in a command that "ran fine".

Nothing here is optional except where it says so.

> **Agent entry point (read this before touching a release).** `AGENTS.md` at the repository root points
> here. If you are an automated agent asked to update, fix or release this mod, read this whole file
> first and follow it step by step — the rules below are the ones that have already been broken once:
>
> 1. the shipped card table must carry **both** balance drafts (原版 / 东尼测试版) — see §6.1;
> 2. before an upload, an **independent subagent** runs the in-game QA sweep — see §7.1;
> 3. QA and screenshots must be **program-driven** (PrintWindow captures, minimal-window restores);
>    never take over the user's mouse or keyboard, see §7.2;
> 4. the git/GitHub upload goes through the **security and privacy gate** (§8) and the README that ships
>    is written **for users**, not for the implementer (§8.3);
> 5. **clean the workspace afterwards** — temporary screenshots, copied profiles, debug dumps are
>    deleted before the task is reported done, see §11.

---

## 0. Where things live

| | |
|---|---|
| Mod source | `Yetannia/` |
| Packed art | `.tools/pckproject/` → `Yetannia/build/Yetannia.pck` |
| Tester readme (ships in the zip) | `.tools/mod-readme.txt` |
| Visitor-facing readme (GitHub) | `README.md` |
| Tools | `.tools/*.ps1`, `.tools/*.py`, `.tools/*.js` |
| QA evidence | `.tools/qa/` |
| Workshop workspace | `.tools/uploader/win/YetanniaWorkshop/` (`content/` holds the files that get uploaded) |

Paths in this document are relative to the repository root, and are written with placeholders where a
machine-specific path would be a privacy leak. **This file is published on GitHub: do not put a local
user name, an absolute path containing one, a Steam account id, or any credential in it.**

---

## 0.1 Supported game branches — public + beta, one build

This mod supports **both** game branches, and every update must keep that true:

| Branch | Current target | Build role |
|---|---|---|
| `public` (正式版) | **v0.111.1** | **reference build** — the shipped DLL is compiled against this branch's assemblies |
| `public-beta` (测试版) | **v0.114.0** | **forward-compatibility check** — must load/run the same shipped DLL |

Rules:

* **The zip/Workshop build is compiled against the public/stable branch** (`Sts2DataDir` + BaseLib
  3.4.7), so it never hard-links to a beta-only method. Beta-only members are reached through
  reflection/compatibility shims (see `Yetannia/Code/Compat/GameCompat.cs`); a direct beta-only API
  reference is a build/QA failure, not an accepted shortcut.
* Build the same source against the beta reference too as a compile check (BaseLib 3.4.8). This is a
  check, **not** a second artifact — the public-built DLL is the one that ships and the one tested on
  both branches.
* One zip, one Workshop item, **no branch restriction**. The Workshop item's branch setting on the
  web page must be cleared/allowed for public and public-beta; the form/default in
  `.tools/make-workshop.py` must not restrict the branch.
* `Yetannia/Yetannia.json` states the **lowest** supported version (`min_game_version` 0.111.1) and
  the lowest compatible BaseLib (3.4.7); beta users may have newer versions.
* A release is not done until **QA has passed on both branches**, the update video is published
  (§10.1), and the **QQ group announcement has been sent to 1135190898** (§10.2). If one branch cannot be
  tested, say so explicitly and do not call the release complete.

---


## 1. Freeze the change set

Know what changed, because steps 4 and 5 depend on it:

* **code changed?** → rebuild, and the `.dll` is a new artifact.
* **anything under `.tools/pckproject/` changed?** → the `.pck` **must** be re-exported (§4).
  `.tools/package-mod.ps1` does **not** re-export it; it packages whatever `.pck` is already on disk.
  Forgetting this ships old art with new code, and the zip looks perfectly fine.
* **either changed?** → a version bump (§5) and a full QA round (§7).

---

## 2. Build — public reference first, beta compile-check second

The release artifact is compiled against the **public/stable** game assemblies, not whatever branch the
developer's Steam client happens to be on. Set two paths before building (replace the placeholders with
the installed `data_sts2_windows_x86_64` folders):

```powershell
$publicData = "<Steam library>\steamapps\common\Slay the Spire 2\data_sts2_windows_x86_64"   # v0.111.1
$betaData   = "<beta install>\data_sts2_windows_x86_64"                                     # v0.114.0
```

Reference build (the DLL that ships):

```powershell
.tools\dotnet\dotnet.exe restore Yetannia\Yetannia.csproj -p:BaseLibVersion=3.4.7
.tools\dotnet\dotnet.exe build Yetannia\Yetannia.csproj -c Release --no-restore `
  -p:Sts2DataDir="$publicData" -p:BaseLibVersion=3.4.7
```

Beta compile-check (same source, not shipped):

```powershell
.tools\dotnet\dotnet.exe restore Yetannia\Yetannia.csproj -p:BaseLibVersion=3.4.8
.tools\dotnet\dotnet.exe build Yetannia\Yetannia.csproj -c Release --no-restore `
  -p:Sts2DataDir="$betaData" -p:BaseLibVersion=3.4.8
```

**Do not trust the build output.** `dotnet build` has already reported `0 个错误` in this project while
the project had in fact failed to load (an XML comment containing `--` is illegal, and the failure is
not surfaced as a compile error). The observation that proves the build happened is the artifact:

```powershell
Get-Item Yetannia\bin\Release\Yetannia.dll | Select-Object Length, LastWriteTime
Get-FileHash Yetannia\bin\Release\Yetannia.dll -Algorithm SHA256
```

The timestamp must be now **and** the size must differ from the previous build if the source changed.
Note also that the output path is `Yetannia\bin\Release\`, **not** `bin\Release\net9.0\`
(`AppendTargetFrameworkToOutputPath` is false).

**The beta compile-check must not leave the beta-built DLL in `bin\Release` when packaging.** Rebuild the
public reference after the beta check (or keep a copy of the public build and restore it) so §6 packages
the public-built artifact.

A `.dll` hash that changed is **not** evidence of a code change: these builds are not reproducible, and
an identical source tree still produces a `.dll` differing by ~70 bytes of PE timestamp/MVID. Byte
identity of the IL has to be measured with a metadata reader (see `.tools/qa/QA-RETEST47.md`), not
inferred from the file hash.

### 2.1 Compatibility shims

Members that exist on only one branch, or whose signature changed, must not be called directly from mod
code. Put the reflection/dual-signature handling in `Yetannia/Code/Compat/GameCompat.cs` and add a
comment naming both branches. Known current cases:

* `EventModel.IsShared` — beta-only; missing on public means "not a shared event".
* `CharacterModel.ShortTitle` — beta-only; missing on public is logged as unsupported, not a failure.
* `CardModel.UpgradeInternal` — `UpgradeInternal()` on public, `UpgradeInternal(bool silent = false)` on
  beta; call `GameCompat.UpgradeCard(card)` instead of the method directly.

A direct call to a beta-only member compiles against the beta check but makes the shipped public-built
DLL fail at runtime with `MissingMethodException` on the other branch. That is the exact class of bug
the dual-branch QA exists to catch.


---

## 3. Install for testing

Deploy the four shipped files into the game's `mods\Yetannia\`:

```
Yetannia.json   Yetannia.dll   Yetannia.pck   README.txt
```

The folder must contain **exactly** those four files — in particular **no `Yetannia.pdb`**. Release
builds set `DebugType=none`, and `.tools/package-mod.ps1` defaults `-IncludePdb` to `$false`; a stale
`.pdb` left behind by an older run is both a privacy leak and a lie about what was tested.

The QA runners (`.tools/qa/rt*-run.py`) do this deployment themselves, hash-gated: they refuse to launch
unless all four workspace files match the hashes they expect.

### 3.1 A local `mods\Yetannia` build shadows the Workshop copy

The game loads Workshop mods **and** `mods\` at the same time. If a local build with the same mod ID is
still parked in `mods\Yetannia`, the game logs

```
[WARN] Mod with ID Yetannia and version v1.1.1 is loaded both via Steam and local mods directory.
       Disabling the Steam workshop version.
```

and then runs the **local** DLL, not the one subscribers actually get. On 2026-11-24 the author's machine
reported "mod fails to load here, works on other machines" for exactly this reason: the stale local
`mods\Yetannia\Yetannia.dll` (329,728 B) still patched
`NCharacterSelectScreen.SelectCharacter` with the pre-v0.113 parameter name, so its initializer threw

```
[ERROR] Exception thrown when calling mod initializer of type Yetannia.YetanniaCode.MainFile:
        HarmonyException: Patching exception in method ... SelectCharacter(NCharacterSelectButton charSelectButton)
        ---> System.Exception: Parameter "characterModel" not found ...
```

while the Workshop build (399,872 B, patched by button) loaded fine. "Everybody else is fine" is the tell.

Rules:

* to verify a **published** build, `mods\Yetannia` must not exist — delete or rename it first;
* to verify a **local** build, do not also install the Workshop copy into `mods\`;
* after any launch of the build you are testing, `godot.log` must contain
  `Finished mod initialization for 'Yetannia'` and must not contain
  `Exception thrown when calling mod initializer of type Yetannia`;
* `YetanniaQA` / `MultiplayerBrainhole` are harness mods: they may be deployed for a QA round, but they are
  not part of a published install and need BaseLib to load.

---

## 4. Re-export the packed art (if anything under `.tools/pckproject/` changed)

```powershell
.tools\export-pck.ps1
```

It imports through a script-free Godot project and writes `Yetannia/build/Yetannia.pck`. The observation:
the `.pck` timestamp and size changed, and the entry count is what you expect. A silently-empty or
unchanged `.pck` is the failure mode this step guards against.

**If the creature atlas was re-rendered, the two dependent scenes must be rebuilt in the same breath.**
`.tools/build-alt-scenes.py` generates `scenes/rest_site/yetannia_rest_site.tscn` and
`scenes/merchant/yetannia_merchant.tscn` *from* `scenes/creature_visuals/yetannia.tscn`: they reuse its
AtlasTexture regions and now read its sprite placement instead of hard-coded constants.
`.tools/apply-creature-anim.ps1` runs that generator automatically, so the order cannot be forgotten —
but if you apply the atlas by hand, run it yourself before `export-pck.ps1`.

Two gates now catch this class of bug without relying on memory:

```powershell
python .tools/verify-scene-slicing.py   # campfire/shop slice the SAME frames at the SAME scale as combat
```

`package-mod.ps1` runs it and refuses to build the archive when it fails. It is structural, so it also
catches a stale scene that no one happens to open in game.

Why it is mandatory: v1.0.6 re-rendered the atlas from a 378x359 frame canvas to 570x580, and the
campfire/shop scenes kept the old frame rects. In combat she looked fine; at a campfire or a shop the
model was a sliced, mispositioned mess. The in-game QA of that release only covered combat, so it
shipped. **When a change touches how art is sliced, the regression sweep must visit every scene that
draws the character — combat, campfire, shop, and the character-select figure — not just combat.**

---

## 5. Version bump

```powershell
.tools\bump-version.ps1 v1.0.1
```

Updates the version in `Yetannia/Yetannia.json` (the manifest the game reads) and on the first line of
`.tools/mod-readme.txt`, then regenerates the card table. The script is deliberately ASCII-only and
writes BOM-less UTF-8: a UTF-8 BOM in `Yetannia.json` makes the manifest unparseable for both the game
and the card-table generator.

Also update the Workshop change note in `.tools/make-workshop.py` (`changeNote`) so the Workshop entry
says what changed. The author field lives in `Yetannia/Yetannia.json` (`"author"`).

---

## 6. Package

```powershell
.tools\package-mod.ps1 -SkipBuild -Out Yetannia-v1.0.1.zip
```

`-SkipBuild` because §2 already built it. The zip's top level must be exactly `Yetannia/`, with no
directory entries, so that extracting it into `mods\` produces `mods\Yetannia\`.

`package-mod.ps1` builds with `--no-restore` and **aborts the package when the build fails** (a stale
dll must never be shipped). That means restore must be done once beforehand with the machine cache:

```powershell
.tools\dotnet\dotnet.exe restore Yetannia\Yetannia.csproj --source https://api.nuget.org/v3/index.json
```

Do not run package with `NUGET_PACKAGES` pointed at `.tools\nuget`: the assets file then records that
folder, while the workspace NuGet source is a local proxy that is usually not running, and the next build
attempt fails with `NU1301` (observed v1.1.0: `Yetannia/obj/project.assets.json` had
`packageFolders: { .tools\nuget }`, and even `--no-restore` builds started failing; re-running the
restore above fixed it).

### 6.1 The card table must carry **both** balance drafts

`Yetannia-卡牌表.xlsx` is generated by `.tools/cards-xlsx.js` and refreshed by `package-mod.ps1`. The mod
ships two drafts of its numbers (设置 → 卡牌数值: `原版` / `东尼测试版`), so the table has to show them
**side by side**: Sheet 1 carries 「效果（原版）」and「效果（东尼测试版）」columns, and every card that
branches on `CardBalance.IsTony` must have its own `effectTony` entry. Cards that are identical in both
drafts say 「同原版」 in the Tony column.

The generator refuses to run when a source file under `Yetannia/Code/Cards/` branches on
`CardBalance.IsTony` but the table has no `effectTony` for it — that is the gate that stops the table
from silently drifting one draft behind the code again (the v1.0.7 table only showed the 原版 numbers,
which is what the author reported as "表格不对").

---

## 7. Test — both branches, one single-player + one multiplayer run each

### 7.0 Branch matrix (blocking)

The **exact same shipped DLL** must be tested on both branches:

| Branch | Game version tested | Required runs |
|---|---|---|
| `public` (正式版) | **v0.111.1** | 1 × single-player + 1 × multiplayer |
| `public-beta` (测试版) | **v0.114.0** | 1 × single-player + 1 × multiplayer |

For each branch: switch Steam to that branch, let Steam finish, then verify the game binary before
running anything:

```powershell
Get-Item "<game>\data_sts2_windows_x86_64\sts2.dll" | Select-Object Length,LastWriteTime
Get-FileHash "Yetannia\bin\Release\Yetannia.dll" -Algorithm SHA256
```

The DLL hash must be identical for both runs. If the branch cannot be installed/tested, write that down
as an explicit **not tested** limitation; do not substitute one branch's run for the other and do not
mark the release complete.

The video in §10.1 must also be captured from real gameplay (at minimum on the public branch; show beta
footage when the feature is beta-only).

### 7.1 An independent subagent runs the in-game sweep

Before any upload, spawn a **separate QA subagent** (not the agent that made the change) and give it the
build under test plus the scenario list and this branch matrix. Independence is the point: the author
agent has already decided the change is correct, and a fresh agent re-derives that from the screen. Its
report — PASS/FAIL per scenario with screenshot paths — is part of the release evidence.

Every QA sweep must cover **every scene that draws the character**, not just combat. v1.0.6 shipped a
campfire/shop model bug that was invisible in combat; the fix round's sweep was therefore
combat + campfire + shop (+ character select when the change touches it). A sweep that only looks at
combat must be reported as incomplete, not as PASS.

### 7.2 QA input is program-driven — never the user's mouse or keyboard

Automation that moves the real cursor, clicks, or forces the game window to the front is forbidden: it
takes the machine away from the person using it. Use instead:

* `PrintWindow(PW_RENDERFULLCONTENT)` captures through `.tools/qa/qa-quiet.ps1`'s `Shot-PW`, after
  restoring the window with `SW_SHOWNOACTIVATE` (and minimising it again afterwards);
* `PostMessage`-based clicks for the rare case where a click is unavoidable, targeting the window handle,
  not the global cursor;
* the game's own drivers (`--autoslay`, the QA harnesses) to reach the scenario, instead of steering UI.

---

The protocol below covers what one pass of each mode must exercise.

> **Protocol change.** Earlier rounds tested single-player twice. A second single-player run re-covers
> what the first already covered and leaves the multiplayer-only paths (map drawing and pings, the
> rock-paper-scissors relic minigame, remote targeting lines, the multiplayer-only cards, and netcode
> timing) completely untested. The protocol is now **1 × single-player + 1 × multiplayer per branch**,
> and the branch pair is mandatory: public v0.111.1 and beta v0.114.0.

Single-player run:

```powershell
python .tools\qa\rt<NN>-run.py --tag rt<NN>-a
```

Multiplayer run: **this is possible on one machine without a second Steam account**, using the game's
own Steam-free networking path. The full mechanism, the line-by-line code evidence, the preconditions
and the side effects are in `docs/MULTIPLAYER-TESTING.md`; the runnable form is:

```powershell
python .tools\qa\rt48-mp.py stage                 # stage BaseLib locally (Steam off means no Workshop scan)
python .tools\qa\rt48-mp.py run --seconds 180     # host + client, 127.0.0.1:33771
python .tools\qa\rt48-mp.py unstage               # put the mods folder back
```

Three things must not be got wrong, and they are why this is a script rather than a remembered command:
`--force-steam=off` on **both** instances (with Steam on, the two peers see different gameplay mod sets
and the handshake refuses), a locally staged `BaseLib` (with Steam off the Workshop folder is not
scanned), and `--clientId=1000` on the client (without it the client's platform id defaults to 1 and it
writes into the *host's* save scope). With Steam off the game writes only under
`%APPDATA%\SlayTheSpire2\default\<id>\`, so the author's real Steam profile and `mod_configs` are not
touched.

If a multiplayer mechanism is genuinely unavailable, record that explicitly in the QA report — do
**not** silently substitute a second single-player run, and do not report the round as "multiplayer
tested".

New content needs its own forced scenarios, because random events are not reachable reliably from a
blind autoslay run. `YetanniaQA` grows one `--qav110=<case>` case per checkable behaviour of the release
under test (v1.1.0: `event-memory-gain`, `event-memory-pray`, `event-ritual-order`, `event-ritual-chaos`,
`relic-xinans`, `gate-events`, `scry-skip`; events are forced with `--bootstrap --qaevent=memory|ritual`;
`scry-skip` needs `--autoslay` so the bot wins a fight and the rig can raise a scry inside the real
`IsOverOrEnding` window, then watches 320s to prove the skipped scry does not trip the watchdog). The cases log a single
`[v110] RESULT` line so QA can assert exact before/after values, and save engine screenshots under
`user://qa-v110/`. Two traps worth remembering:

* **Do not set `IBootstrapSettings.Language`** in a QA bootstrap class. That makes the game switch locale
  after `ModelDb.Init`, which re-reads the JSON localization tables and drops every entry BaseLib injected
  for mod models — event and card text then renders as the raw key `events.YETANNIA-...` and looks like a
  mod bug. With the default language (null) the same event renders its Chinese title/body correctly.
* A bootstrap combat room needs a concrete `Encounter` (`ModelDb.Encounter<AxebotsNormal>()` is used by the
  current rig); a null encounter makes `Bootstrapper.EnterFirstRoom()` throw a NullReferenceException.

Both runs must be launched with `--autoslay --qacheck`, which drives a full automated run and dumps the
in-game self-check into the log. Then read the log, not the exit code:

```powershell
Select-String -Path "$env:APPDATA\SlayTheSpire2\logs\godot.log" -Pattern 'Yetannia'
```

What has to be true in the captured log:

| check | what to look for |
|---|---|
| the mod booted | `self-check character : registered=True` |
| every Harmony patch landed | `patch self-check:` — `ours=1` on **every** line; a `target method NOT FOUND` is a hard fail |
| voice | `[voice] first play:` for every moment the run should have reached |
| scry diagnostics | `[scry] … BEGIN` / `END` pairs; an unbalanced `STILL PENDING` is a finding |
| card/pool integrity | `self-check card pool`, `portrait ok`, `UNRESOLVED placeholders` |
| multiplayer-only values | `self-check mp colours` |

**Every ERROR/WARN line must be attributed** to this mod, to another mod, or to the engine — see
`.tools/qa/QA-RETEST47.md` §⑥ for the method. An unattributed error is an open finding, not a pass.

Then write the round up as `.tools/qa/QA-RETEST<NN>.md`: verdict per priority, the artifacts table with
hashes, the runs table, and an explicit list of what was **not** verified.

---

## 8. Security and privacy gate — **blocking**

Run this **after packaging and before uploading**, and treat a single hit as a blocker. Everything in
this section exists because it has already gone wrong here once.

The whole of §8.1–§8.4 is automated by one script, which scans in ASCII **and** both UTF-16 byte orders,
and whose marker set it derives from this machine at run time (never hard-coded — the script is itself
published):

```powershell
python .tools\privacy-scan.py Yetannia-v1.0.1.zip
```

It exits non-zero on any hit. A `FAIL` line names the artifact, the encoding, and the surrounding
readable text, so the finding can be judged rather than just counted. **Two calibration facts matter
when you trust it:** it reports `PASS` on the published v1.0.0 zip (independently audited clean in
`.tools/qa/QA-RETEST47.md` §①), and it reports `FAIL` on `Yetannia\bin\Debug\Yetannia.dll`, which really
does carry a CodeView debug record and a build `obj` path — so it is known to both pass clean input and
catch the exact leak this project shipped once.

Its limits, stated so they are not mistaken for coverage: it is a **marker** scanner, not a proof. A leak
that resembles neither a debug record, a filesystem path, a SteamID, a machine/user name, nor a
forbidden filename would pass. §8.5 and §8.6 are not automated and must still be done by hand.

### 8.1 The published binary must carry no builder identity

Scan the `.dll` **inside the zip** (not the workspace copy), in **both** ASCII and UTF-16:

* 0 occurrences of a CodeView debug record or of a `.pdb` reference — such a record embeds the absolute
  path of the `.pdb`, which contains the local user name. This is exactly the leak a Release build with
  `DebugType=portable` shipped once.
* 0 occurrences of a drive letter followed by a path, of a Windows profile directory segment, of
  `AppData`, of a build `obj` directory, or of the local user name.
* 0 occurrences in UTF-16LE and UTF-16BE (a UTF-16 string is invisible to a naive ASCII scan).

### 8.2 The packed art must carry no source paths

Scan every entry of the `.pck` for the same markers. The ext-resource container embeds the import path
of each source asset.

### 8.3 The shipped readme

`.tools/mod-readme.txt` → `README.txt` must contain no local path (other than documented `%APPDATA%`
environment-variable references), no user name, no Steam id, no build-machine information.

**Both readmes are written for users, not for the implementer.** `README.md` is the storefront / GitHub front page and `.tools/mod-readme.txt` is what a subscriber sees inside the zip: installation steps, the beta-branch warning, what changed, and how to report a bug — in that order of priority. No build commands, no internal file names, no QA harness flags, no "TODO" / "not yet verified" notes, and no local absolute paths. Anything an implementer needs belongs in `docs/`, which is the only place allowed to link back into `.tools/`.

### 8.4 The zip's shape

* top level exactly `Yetannia/`, no directory entries;
* exactly the intended file set — no `*.pdb`, no `.dll`/`.json`/`README.txt` *inside* the `.pck`, no
  editor or backup files (`*.bak`, `*~`, `*.orig`, `.DS_Store`, `Thumbs.db`);
* the zip's four entries are byte-identical to `.tools/package/Yetannia/`.

### 8.5 The repository staging list — check what you are about to commit

This is the one that nearly published a Steam account id and a `settings.save` backup. Before any
`git add`, list what the ignore rules actually match, and **verify the rules are live**:

```powershell
git status --porcelain=v1 --untracked-files=all
git check-ignore -v .tools\qa\anything.md      # must print a matching rule, not nothing
git check-ignore -v .tools\out\anything        # must print a matching rule, not nothing
```

`.gitignore` does **not** support trailing comments — text after a pattern on the same line becomes part
of the pattern and silently disables the rule. Every comment must be on its own line. If
`git check-ignore -v` prints nothing for a path that should be ignored, the rule is broken; fix it
before staging anything.

Then confirm nothing in the staged set is a local-only artifact:

```powershell
git diff --cached --name-only
```

Must contain **no** `.tools/qa/**`, `.tools/out/**`, `.tools/dotnet/**`, `.tools/godot/**`,
`settings.save*`, `mod_configs/**`, `logs/**`, `*.log`, `*.pdb`, `*.dll`, `*.pck`, `*.zip`, `*.xlsx`, or
anything matching the private-directory list.

**Never run `git add -A` on this workspace.** The tree is multi-gigabyte, the add times out and leaves a
stale `.git/index.lock` behind; stage explicit paths.

### 8.5b Scan the repository itself, not just the release zip

The zip is not the only thing that gets published — the repository does too, and it is public. The same
scanner can be pointed at everything git tracks:

```powershell
$git = "$env:ProgramFiles\Git\cmd\git.exe"      # git is not necessarily on PATH
[IO.File]::WriteAllLines("$PWD\.tools\qa\_tracked.txt", (& $git ls-files), [Text.UTF8Encoding]::new($false))
python .tools\privacy-scan.py --files-from .tools\qa\_tracked.txt --quiet-notes
```

`[IO.File]::WriteAllLines` rather than `>` or `Set-Content -Encoding UTF8`, because those write a BOM or
UTF-16 and the first "path" then fails to open.

**This check has found a real leak, so it stays.** The tracked tree used to contain the builder's Windows
user name and a SteamID64 — in `docs/DEVELOPMENT.md` and in two checked-in QA scripts — because those
documents quoted a `settings.save` path verbatim. They now derive the SteamID64 from the active account
at run time instead. Two consequences worth remembering:

* **A history rewrite is the only thing that removes a leak from a public repository.** Fixing the
  working tree fixes `HEAD` and nothing else; the old commit keeps serving the string. If a leak like
  this is found, decide deliberately whether to rewrite history and force-push, and treat it as a
  separate, user-approved operation.
* The scan currently reports a few **accepted, non-identity** findings: the name of the CodeView debug
  record inside a `.csproj` comment that documents it, a JavaScript regex escape that happens to look
  like a package-cache directory, and machine-layout paths such as `C:\temp\art` and a Steam library
  path inside build scripts that need a real path to run. None of them carries a user name, an account
  id, or a credential. Judge each finding; do not silence the check to make the count zero.
* The scanner **skips its own source file**, which necessarily contains its entire marker table — without
  that exception the scanner would report itself on every run and the check would be worthless.

### 8.6 Credentials

No token, cookie, Steam Guard code, or account name may appear in any committed file, in the Workshop
description, in the uploaded readme, or in a chat message. Upload using the already-signed-in Steam
client and the already-authenticated `gh` login; do not paste a credential anywhere.

---

## 9. Upload

### 9.0 Upload gate — no open issues, no upload (added v1.1.1)

Do **not** upload while any known issue or unverified item remains — not the normal release, not a hotfix.
Before §9.1/§9.2, all of the following must be true:

* every defect found this round is fixed **and re-verified on the exact build being uploaded**;
* every item that was listed as "not verified" is either closed with evidence, or explicitly accepted by
  the author (a limitation is not a pass, and must not be reported as one);
* the independent QA in §7 has PASSed the affected scenarios on that same build (byte hash compared)
  **on both the public branch (v0.111.1) and the beta branch (v0.114.0)**;
* §8 privacy/security gate has PASSed on that same zip.

A hotfix follows the same gate as a normal release: fix -> re-run the affected QA on the frozen build ->
package -> §8 -> upload. The version may be a patch bump (v1.1.0 -> v1.1.1) or the same version, but the
tested artifact and the uploaded artifact must be byte-identical.

### 9.1 Workshop

Prerequisites, all mandatory:

1. the Steam **client** is running (the uploader is MegaCrit's official `ModUploader.exe`, which talks to
   the running client through `steam_api64.dll` — there is no `steamcmd` path and no Steam Guard step);
2. the **correct account** is the active one. Verify, do not assume — this machine has more than one
   Steam account that owns the game:
   ```powershell
   reg query HKCU\Software\Valve\Steam\ActiveProcess /v ActiveUser
   ```
3. the **game is closed**. An upload makes Steam open the Workshop page in a browser; doing that while
   the author is mid-run is disruptive.

The Workshop item must have **no branch restriction** so it serves both the public branch (v0.111.1)
and the beta branch (v0.114.0). `.tools/make-workshop.py` deliberately does not send
`minBranch`/`maxBranch` (sending them has failed at the commit step), so after every upload verify the
freshly stored item has no beta-only restriction. If an old restriction remains, clear it on the
Workshop web page and re-check; the item is not done while beta-only. The intent and the current support
statement live in `.tools/make-workshop.py` and `.tools/workshop-description.txt`, whose first line must
name **both** supported branches.

**Both languages must lead with their changelog.** `.tools/workshop-description.txt` is one field holding
a Chinese half and an English half (`[h1]English[/h1]` splits them); each half must open with its own
changelog — `[h2]更新记录[/h2]` in the Chinese half, `[h2]Changelog[/h2]` in the English half — right after
the branch-support warning, and each newest version must be listed first. `.tools/make-workshop.py`
enforces this and refuses to build the upload config otherwise:

```powershell
python .tools/verify-workshop-desc.py           # local file
python .tools/verify-workshop-desc.py --live    # also what Steam actually stored, after §9.1
```

**Localized descriptions (language 0 / 6).** Steam stores Workshop descriptions per language, and the
default field is **language 0 = English**. `ModUploader` only writes that default field. After the normal
`ModUploader` upload, run:

```powershell
powershell -NoProfile -File .tools/update-workshop-localized.ps1
```

This reads `.tools/workshop-description.txt`, splits on `[h1]English[/h1]`, and writes **English-only**
text to language 0 and **Chinese-only** text to language 6 through Steamworks UGC. The English half must
not contain Chinese body text, and the Chinese half must not contain the English body. The item's default
fallback keeps working for other languages because language 0 is English.

Why it is a hard gate and not a style preference: in v1.0.6 the Chinese 更新记录 was placed at the *end*
of the Chinese section (below the installation and notes blocks). Readers opening the item page in Chinese
never saw it and reported that "the Chinese description has no update notes, only the English one does",
which is exactly the kind of thing that misleads new subscribers. The same check also keeps the whole
description under Steam's ~8 KB limit, above which the upload fails with `k_EResultInvalidParam`.

Known failures and what they mean:

* `k_ESteamAPIInitResult_NoSteamClient` — Steam is not running, or is running as a different user.
* `k_EResultTimeout` at the commit stage — a Steam-backend timeout. It is **not** fixed by retrying in a
  tight loop; record the attempt and move on. Note that the runs print either
  `No modifications were made to dependencies.` or `Found N dependencies.`; a change on that line
  coincides with the commit step and is worth capturing.

### 9.2 GitHub

```powershell
$env:HTTPS_PROXY='http://127.0.0.1:7890'   # gh is a Go binary and ignores the Windows system proxy
gh auth status
```

Commit with explicit paths (§8.5), push, and confirm the remote commit hash afterwards.

---

## 10. After the upload

1. Confirm the live Workshop item shows the new version, **both-branch support**, and no beta-only
   branch restriction.
2. Confirm the GitHub remote is at the commit you think it is.
3. Upload the required Bilibili update video **privately first** (§10.1), record its BV/private status,
   and keep it private until the owner explicitly approves it for public release.
4. Report honestly: what shipped, the hashes, what was tested on **each branch**, the video link, and —
   explicitly — anything that was **not** verified. A failed upload or an untested path must be stated
   as such, never implied to have succeeded.

### 10.1 Bilibili update video — required for every update

Every update ships with a Bilibili video introducing what changed. This is part of the release, not an
optional nice-to-have.

Hard requirements:

* **全程实机 / all real gameplay** — every shot is captured from the actual running game. Use in-game
  screenshots/clips of the changed cards, relics, events, fights and fixes. **No PPT/Keynote-style
  slides, no card-art render pages, no mockups, no externally composed graphics presented as footage.**
  A short title card/subtitle is fine; the content must be the game.
* **私密上传 → 用户确认后才公开** — every Bilibili video must first be uploaded as **仅自己可见
  (private / `--private`)**. Do not make it public automatically. Wait until the owner has reviewed the
  video on Bilibili and explicitly says to publish it; only then flip visibility to public and verify
  the public page. A video left private is an intentional pending-review state, not a failure, but the
  release report must record it as private/pending owner approval.
* Capture the **release-candidate build**, on the public branch (and beta footage for beta-only or
  branch-sensitive changes). The version shown in the video must match the released version.
* Show the **actual change set**: for a bug fix, show the before/after in-game if reproducible; for new
  content, open it and play it; for balance, show the real card text/numbers in-game.
* Use the existing capture/B站 pipeline (`.tools/video/`, `.tools/tts/`, the B站工作台 plugin) or an
  equivalent — never upload a video made from unrelated/older footage. Do not use autoslay for footage
  that claims to be manual gameplay; if an automated QA harness drives the scene, state that in the
  description, not in a way that pretends it is a normal run.
* Upload to Bilibili after the Workshop/GitHub release (or immediately alongside it), verify the video
  is public/visible, and record the **BV number + URL** in the release notes. Update the Workshop
  changelog/README with the video link when appropriate.
* If the video upload fails, the release task is still **incomplete**; report the failure and retry
  rather than silently omitting the video.

A practical recipe:

1. Build a short script (10–70s) from the actual update: title/version → new/changed content in-game →
   before/after clips → end card with Workshop link.
2. Capture with the game's own QA/real-game path and `PrintWindow`/screen capture (program-driven; do not
   hijack the user's mouse/keyboard).
3. Assemble with the repository's video tooling; keep the source clips and script under `.tools/video/`
   long enough to audit, then follow §11 cleanup.
4. Upload via the B站工作台 **with `--private` (仅自己可见)**; verify `private=true` / `is_only_self=1`,
   keep the BV link in the release report, and ask the owner to preview it. Do **not** make it public
   until the owner explicitly approves; after approval use `bili upload edit` or the creator API/UI to
   set `is_only_self=0`, then verify the public page.

### 10.2 QQ 群公告 — 每次更新必发

Every update also sends a **QQ group announcement** to the official feedback group **1135190898**, using
the currently logged-in desktop QQ client and the keyboard/mouse automation plugin. This is part of the
release, not an optional extra.

Hard requirements:

* Target exactly the group **1135190898**; verify the group name/number in the QQ window before posting.
  Do not send to a private chat, another group, or a selected subset of members.
* Send a **群公告 (group announcement)**, not an ordinary message, containing:
  - the new version (e.g. `v1.2.1`);
  - a short Chinese summary of this update's changes (same facts as the Workshop changelog);
  - Workshop link (and GitHub release link when applicable);
  - the Bilibili update video link/BV from §10.1;
  - supported game branches / minimum requirements when they changed.
* Use the approved desktop keyboard/mouse automation plugin to operate the **current logged-in QQ**.
  Verify the announcement is actually visible in the group after sending (screenshot or group-announcement
  panel), and record the time and the exact text in the release report. Do not include credentials,
  tokens, or unrelated personal data in the announcement.
* If the plugin/QQ client is unavailable or the announcement cannot be verified, the release task is
  **incomplete** — report the failure and retry; do not silently skip it.
* This QQ-announcement step is the one explicitly authorized use of mouse/keyboard automation outside
  the QA capture path. It does **not** relax §7.2 for QA/screenshots; during QA still use program-driven
  captures, not cursor takeover.

Suggested announcement template:

```text
【耶坦尼娅 Yetannia vX.Y.Z 更新】
本次更新：<一句话概括>
改动：
- <改动 1>
- <改动 2>
支持：正式版 v0.111.1 / beta v0.114.0（BaseLib ≥ 3.4.7）
创意工坊：https://steamcommunity.com/sharedfiles/filedetails/?id=3819506337
更新视频：<B站链接 / BV>
```

## 11. Clean the workspace (the task is not done until this is done)

A release round leaves a lot of disposable output behind, and this repository is also the author's working
directory — so every round ends with a sweep:

* delete raw QA bursts after the picked evidence has been extracted (`~1000` full-screen PNGs is about a
  gigabyte per sweep) and keep only the handful of frames quoted in the report;
* delete copied browser/Steam profiles, decrypted-cookie temp files, `/tmp` extraction dirs, exported
  `.ctex`/`.pck` scratch copies, and any `*.bak` produced while editing;
* keep the artefacts the next round actually needs: the release zip, the QA evidence, the logs quoted in
  the report under `.tools/qa/logs/`;
* never `git add -A` — stage explicit paths (§8.5), and check `git status --porcelain --untracked-files=no`
  after committing;
* leave the machine as found: the game closed, the mods folder un-staged (`rt48-mp.py unstage`), the
  settings/`mod_configs` the author had before the round restored, Steam running again if it was running;
* remove (or rename) any local dev build left in `<game>\mods\Yetannia` — it silently shadows the Workshop
  copy on this machine and makes "the published mod is broken" reports impossible to reproduce (§3.1).
  Also delete the local harness mods (`YetanniaQA`, `BrainholeQA`, `MultiplayerBrainhole`) when the round
  did not install them deliberately.

Report what was deleted, so the author can tell cleanup from data loss.

---

## Appendix — shell traps that have cost real time here

* The shell is **Windows PowerShell 5.1**: no `??`; `Select-String` is case-**in**sensitive; native
  commands receive arguments containing spaces split apart; `>` writes **UTF-16**.
* **Never round-trip UTF-8 text through `Get-Content`/`Set-Content`.** PowerShell 5.1 reads UTF-8 as
  ANSI and destroys Chinese text. Use a file-editing tool or Python, and never print Chinese to the
  console — the console codepage mangles it and you will believe the file is corrupt when it is not.
* To write UTF-8 without a BOM from PowerShell, use
  `[IO.File]::WriteAllText($path, $text, [Text.UTF8Encoding]::new($false))`.
* `gh` writes its success message to stderr, so PowerShell may report exit 1 for a command that worked.
  Check the effect, not the exit code.
