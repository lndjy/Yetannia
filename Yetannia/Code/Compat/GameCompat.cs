using System;
using System.Reflection;
using MegaCrit.Sts2.Core.Models;

namespace Yetannia.YetanniaCode.Compat;

/// <summary>
/// Small compatibility shims for members whose signature changed between the public
/// (v0.113.1) and beta (v0.114.0) branches. Keeping these in one place means one assembly can be
/// built against the public reference and still run on beta, instead of hard-linking to either
/// branch's exact overload.
/// </summary>
internal static class GameCompat
{
    private static readonly MethodInfo UpgradeInternalMethod =
        typeof(CardModel).GetMethod(
            "UpgradeInternal",
            BindingFlags.Public | BindingFlags.NonPublic | BindingFlags.Instance);

    /// <summary>
    /// v0.113.1: <c>UpgradeInternal()</c>; v0.114.0 added an optional
    /// <c>bool silent = false</c> parameter, which is still a one-parameter method for reflection.
    /// </summary>
    public static void UpgradeCard(CardModel card)
    {
        if (UpgradeInternalMethod == null)
        {
            throw new MissingMethodException(typeof(CardModel).FullName, "UpgradeInternal");
        }

        var parameters = UpgradeInternalMethod.GetParameters();
        UpgradeInternalMethod.Invoke(card, parameters.Length == 0 ? null : new object[] { false });
    }
}
