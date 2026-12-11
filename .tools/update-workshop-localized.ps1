# Update both Steam Workshop description languages through the Steamworks UGC API.
# Steam's item descriptions are localized fields: language 0 is English, language 6 is
# Simplified Chinese. The old ModUploader config only wrote the default description.
#
# Reads .tools/workshop-description.txt, splits on [h1]English[/h1], and submits
# English-only text to language 0 and Chinese-only text to language 6.
param(
    [string]$SteamApi = "",
    [string]$DescriptionFile = "",
    [int]$AppId = 2868840,
    [long]$PublishedFileId = 3819506337
)
$ErrorActionPreference = 'Stop'
$here = $PSScriptRoot
if (-not $SteamApi) { $SteamApi = Join-Path $here 'uploader\win\steam_api64.dll' }
if (-not $DescriptionFile) { $DescriptionFile = Join-Path $here 'workshop-description.txt' }

$text = [System.IO.File]::ReadAllText((Resolve-Path $DescriptionFile), [System.Text.Encoding]::UTF8)
$parts = $text -split '\[h1\]English\[/h1\]', 2
if ($parts.Count -ne 2) { throw "description must contain [h1]English[/h1]" }
$zh = $parts[0].Trim()
$en = $parts[1].Trim()

$code = @'
using System;
using System.Runtime.InteropServices;
using System.Text;
using System.Threading;

public static class SteamLocalizedWorkshop
{
    const string DLL = @"__DLL__";

    [DllImport(DLL)] static extern int SteamAPI_InitFlat(StringBuilder err);
    [DllImport(DLL)] static extern IntPtr SteamAPI_SteamUGC_v021();
    [DllImport(DLL)] static extern ulong SteamAPI_ISteamUGC_StartItemUpdate(IntPtr ugc, uint appId, ulong itemId);
    [DllImport(DLL)] static extern bool SteamAPI_ISteamUGC_SetItemUpdateLanguage(IntPtr ugc, ulong handle, [MarshalAs(UnmanagedType.LPUTF8Str)] string language);
    [DllImport(DLL)] static extern bool SteamAPI_ISteamUGC_SetItemTitle(IntPtr ugc, ulong handle, [MarshalAs(UnmanagedType.LPUTF8Str)] string title);
    [DllImport(DLL)] static extern bool SteamAPI_ISteamUGC_SetItemDescription(IntPtr ugc, ulong handle, [MarshalAs(UnmanagedType.LPUTF8Str)] string description);
    [DllImport(DLL)] static extern ulong SteamAPI_ISteamUGC_SubmitItemUpdate(IntPtr ugc, ulong handle, [MarshalAs(UnmanagedType.LPUTF8Str)] string changeNote);
    [DllImport(DLL)] static extern int SteamAPI_ISteamUGC_GetItemUpdateProgress(IntPtr ugc, ulong handle, out ulong bytesProcessed, out ulong bytesTotal);
    [DllImport(DLL)] static extern void SteamAPI_RunCallbacks();
    [DllImport(DLL)] static extern void SteamAPI_Shutdown();

    public static void Update(string lang, string title, string description)
    {
        var err = new StringBuilder(1024);
        int init = SteamAPI_InitFlat(err);
        if (init != 0) throw new Exception("SteamAPI_InitFlat failed: " + init + " " + err);
        IntPtr ugc = SteamAPI_SteamUGC_v021();
        if (ugc == IntPtr.Zero) throw new Exception("SteamUGC unavailable");
        ulong h = SteamAPI_ISteamUGC_StartItemUpdate(ugc, __APPID__, __ITEM__);
        if (h == 0) throw new Exception("StartItemUpdate failed");
        if (!SteamAPI_ISteamUGC_SetItemUpdateLanguage(ugc, h, lang)) throw new Exception("SetItemUpdateLanguage failed: " + lang);
        if (!SteamAPI_ISteamUGC_SetItemTitle(ugc, h, title)) throw new Exception("SetItemTitle failed: " + lang);
        if (!SteamAPI_ISteamUGC_SetItemDescription(ugc, h, description)) throw new Exception("SetItemDescription failed: " + lang);
        ulong call = SteamAPI_ISteamUGC_SubmitItemUpdate(ugc, h, "");
        if (call == 0) throw new Exception("SubmitItemUpdate failed: " + lang);
        Console.WriteLine("submitted " + lang + " call=" + call);
        // The progress handle reports Invalid(0) when the submission is finished.
        int last = -1;
        var sw = System.Diagnostics.Stopwatch.StartNew();
        while (sw.ElapsedMilliseconds < 120000)
        {
            ulong done = 0, total = 0;
            int st = SteamAPI_ISteamUGC_GetItemUpdateProgress(ugc, h, out done, out total);
            if (st != last)
            {
                Console.WriteLine("  " + lang + " status=" + st + " " + done + "/" + total);
                last = st;
            }
            if (st == 0) break;
            SteamAPI_RunCallbacks();
            Thread.Sleep(200);
        }
        SteamAPI_RunCallbacks();
        SteamAPI_Shutdown();
        Console.WriteLine("done " + lang);
    }
}
'@

$code = $code.Replace('__DLL__', $SteamApi).Replace('__APPID__', "$AppId").Replace('__ITEM__', "$PublishedFileId" + 'UL')
Add-Type -TypeDefinition $code -Language CSharp
$env:SteamAppId = "$AppId"
# Build the Chinese title from code points so this survives any script-file encoding.
$zhTitle = [string]::Concat([char]0x8036, [char]0x5766, [char]0x5C3C, [char]0x5A05, ' Yetannia')
Push-Location (Join-Path $here 'uploader\win')
try {
    [SteamLocalizedWorkshop]::Update('english', 'Yetannia', $en)
    [SteamLocalizedWorkshop]::Update('schinese', $zhTitle, $zh)
} finally { Pop-Location }


