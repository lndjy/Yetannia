using System;
using System.Reflection;
using MegaCrit.Sts2.Core.Entities.Players;
using MegaCrit.Sts2.Core.Runs;
using MegaCrit.Sts2.Core.TestSupport;

namespace Yetannia.YetanniaCode.Compat;

/// <summary>
/// Compatibility shims for the diagnostics harness. <c>CardSelectorStack</c> was introduced in the
/// v0.113 line; the public branch still on v0.111.1 does not have it. Diagnostics must keep the same
/// source compiling on both branches, so reach the type/property by reflection and degrade to a
/// no-op scope where the API is absent (a normal run never needs the test selector anyway).
/// </summary>
internal static class DiagnosticsCompat
{
    private const string SelectorStackTypeName = "MegaCrit.Sts2.Core.CardSelection.CardSelectorStack";

    private static readonly Type SelectorStackType =
        typeof(RunManager).Assembly.GetType(SelectorStackTypeName);

    public static IDisposable PushSelector(Player player, object selector)
    {
        try
        {
            var stackProperty = typeof(RunManager).GetProperty(
                "CardSelectorStack", BindingFlags.Public | BindingFlags.Instance);
            var stack = stackProperty?.GetValue(RunManager.Instance);
            var push = SelectorStackType?.GetMethod(
                "PushSelector", BindingFlags.Public | BindingFlags.Instance);
            if (stack == null || push == null)
            {
                return NoOpScope.Instance;
            }

            return push.Invoke(stack, new[] { player, selector }) as IDisposable
                   ?? NoOpScope.Instance;
        }
        catch
        {
            return NoOpScope.Instance;
        }
    }

    public static IDisposable SuspendTestSelector()
    {
        try
        {
            var suspend = SelectorStackType?.GetMethod(
                "SuspendTestSelector", BindingFlags.Public | BindingFlags.Static);
            if (suspend == null)
            {
                return NoOpScope.Instance;
            }

            return suspend.Invoke(null, null) as IDisposable ?? NoOpScope.Instance;
        }
        catch (TargetInvocationException)
        {
            // The real API throws InvalidOperationException when no test selector is installed.
            return NoOpScope.Instance;
        }
        catch
        {
            return NoOpScope.Instance;
        }
    }

    private sealed class NoOpScope : IDisposable
    {
        public static readonly NoOpScope Instance = new();
        public void Dispose() { }
    }
}
