# make-workshop.py — fill in the Steam Workshop workspace for the official uploader.
#
# The uploader (`ModUploader.exe` from megacrit/sts2-mod-uploader) expects, in its workspace:
#   content/     the mod files that get uploaded (this root becomes the mod's folder on Steam)
#   workshop.json  title / description / visibility / branch range / ...
#   image.png    the workshop preview, MUST be under 1 MB
#
# The item now supports both the public branch (v0.113.1) and the beta branch (v0.114.0), so it must
# have NO branch restriction. The uploader's own README documents `minBranch` / `maxBranch`, but warns
# those two "seem to have weird behavior ... prefer updating them on the web instead" — so the branch
# setting is cleared/verified on the Workshop web page, and dual-branch support is stated in the
# description text, which is always visible.
#
# usage: python .tools/make-workshop.py
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
WS = os.path.join(HERE, "uploader", "win", "YetanniaWorkshop")
DESC = os.path.join(HERE, "workshop-description.txt")
BG = os.path.join(HERE, "pckproject", "Yetannia", "images", "charui", "char_select_yetannia_bg.png")

with open(DESC, encoding="utf-8") as fh:
    description = fh.read()

# BLOCKING CHECK -- the v1.0.6 incident: the Chinese half's 更新记录 sat at the very end of the Chinese
# section, so the Chinese description looked like it had no update notes while the English half clearly
# had a Changelog. BOTH languages must lead with their changelog, and the whole text must stay under
# Steam's ~8 KB limit. See .tools/verify-workshop-desc.py (also usable with --live after an upload).
import importlib.util  # noqa: E402

_spec = importlib.util.spec_from_file_location(
    "wsdesc", os.path.join(HERE, "verify-workshop-desc.py"))
_wsdesc = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_wsdesc)
_problems = _wsdesc.check(description, "workshop-description.txt")
if _problems:
    raise SystemExit("*** workshop description check failed ***\n  " + "\n  ".join(_problems))

# Steam Workshop descriptions are localized fields, not one bilingual blob.
# ModUploader only writes the default field (English / language 0), so give it
# English-only text; .tools/update-workshop-localized.ps1 then writes
# English-only to language 0 and Chinese-only to language 6 through Steamworks.
if "[h1]English[/h1]" not in description:
    raise SystemExit("*** [h1]English[/h1] not found for localized upload ***")
upload_description = description.split("[h1]English[/h1]", 1)[1].strip()

cfg = {
    "title": "耶坦尼娅 Yetannia",
    "description": upload_description,
    # Public: the user asked for the workshop item to be published openly. (The earlier "don't make
    # it public" referred to the *voice assets* on GitHub, not to this item's visibility.)
    "visibility": "public",
    "changeNote": "v1.2.1：同时支持《杀戮尖塔 2》正式版 v0.113.1 与 beta 分支 v0.114.0，同一个构建 / 创意工坊条目；不再限制 beta 分支。\n",
    "tags": [],
    # 3737335127 is BaseLib's Workshop item id -- not a guess: the uploader itself resolves the mod's
    # declared BaseLib dependency to exactly this id and prints "Removed dependency on 3737335127" when
    # this list is empty, which is how it was identified. Keeping it here means the Workshop page shows
    # the requirement to subscribers instead of the uploader silently dropping it on every update.
    # (Yetannia.json still declares the same dependency, which is what the game actually enforces.)
    "dependencies": [3737335127],
    "contentDescriptors": [],
    # minBranch / maxBranch are DELIBERATELY ABSENT. They were "public-beta" / "public-beta" and every
    # upload attempt that sent them failed at the commit step -- three times with k_EResultTimeout and
    # once, after a retry, with k_EResultFail. Removing just these two keys made the very next upload
    # commit successfully. The uploader's own README already warns that these two "seem to have weird
    # behavior ... prefer updating them on the web instead", so that is what has to happen: the item's
    # branch settings on the Workshop web page must be cleared (or set to allow both public and
    # public-beta), because this build supports both branches. It is also stated unconditionally in the
    # description text (see workshop-description.txt, first line), which is visible regardless of what
    # the branch fields say.
}

out = os.path.join(WS, "workshop.json")
with open(out, "w", encoding="utf-8") as fh:
    json.dump(cfg, fh, ensure_ascii=False, indent=2)
print("wrote", out, os.path.getsize(out), "bytes")
print("  title      :", cfg["title"])
print("  visibility :", cfg["visibility"])
print("  branch     : no restriction (public + beta); verify on the Workshop web page")
print("  deps       :", cfg["dependencies"])
print("  description:", len(description), "chars, first line:", description.splitlines()[0])

from PIL import Image  # noqa: E402

# Steam rejects a preview >= 1 MB, so shrink until it fits instead of guessing one size. The
# backdrop is a wide painting, so a 16:9-ish crop reads better than squashing it.
#
# 1008 comes before 1024 on purpose. MEASURED: Steam keys an item's "last updated" timestamp on its
# CONTENT, not on its metadata -- three uploads that changed only the description and the change note
# left `time_updated` pinned at the previous content upload, even though the stored description did
# change. A new preview image IS a content change, so it is what makes Steam re-publish the item (and
# therefore what makes an edited description visible instead of a cached copy). 1008x472 is the same
# crop and framing as 1024x480, so this is invisible; it exists so that a description-only update can
# be forced through when Steam's caches are serving the old render.
LIMIT = 1024 * 1024
src = Image.open(BG).convert("RGB")
img = os.path.join(WS, "image.png")
chosen = None
for w in (1280, 1008, 1024, 960, 800, 640, 512):
    h = round(w * 600 / 1280)          # keep the 1280x600 framing
    cand = src.resize((w, h), Image.LANCZOS)
    cand.save(img, "PNG", optimize=True)
    size = os.path.getsize(img)
    print(f"  try {w}x{h}: {size:,} bytes" + ("  <- fits" if size < LIMIT else "  (over)"))
    if size < LIMIT:
        chosen = (w, h, size)
        break
if chosen is None:
    raise SystemExit("*** could not get the preview under 1 MB ***")
print("wrote", img, chosen[2], "bytes  OK (limit 1,048,576)")

print("\nworkspace tree:")
for dp, dn, fn in os.walk(WS):
    for f in sorted(fn):
        p = os.path.join(dp, f)
        print("   {:>10,}  {}".format(os.path.getsize(p), os.path.relpath(p, WS)))
