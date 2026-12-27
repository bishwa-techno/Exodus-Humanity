using System.Diagnostics;
using System.Globalization;
using System.Runtime.InteropServices;
using System.Text;
using System.Text.Json;
namespace GenesisProbe;
sealed class Settings
{
    public const int InputCap = 4096, OutputCap = 16384;
    public int Port { get; } = Number("GENESIS_PORT", 5087, 1024, 65535);
    public int Concurrency { get; } = Number("GENESIS_CONCURRENCY", 2, 1, 8);
    public int QueueCap { get; } = Number("GENESIS_QUEUE_CAP", 8, 1, 64);
    public int Retention { get; } = Number("GENESIS_RETENTION", 16, 1, 64);
    public int DeadlineMs { get; } = Number("GENESIS_DEADLINE_MS", 2000, 100, 10000);
    public int QueueWaitMs { get; } = Number("GENESIS_QUEUE_WAIT_MS", 3000, 100, 10000);
    public bool Fixtures { get; } = Environment.GetEnvironmentVariable("GENESIS_FEASIBILITY_FIXTURES") == "1";
    public string Worker { get; } = Environment.GetEnvironmentVariable("GENESIS_SMOKE_WORKER") ?? "";
    public string Python { get; } = Environment.GetEnvironmentVariable("GENESIS_TEST_PYTHON") ?? "";
    public string FixturePath { get; } = Environment.GetEnvironmentVariable("GENESIS_TEST_FIXTURE") ?? "";
    static int Number(string name, int fallback, int min, int max) => int.TryParse(Environment.GetEnvironmentVariable(name), out var n) && n >= min && n <= max ? n : fallback;
}
sealed record Outcome(string Kind, int HttpStatus, string Output, double ElapsedMs, double? CpuMs, int Pid, bool Cleaned);
sealed class WorkerRunner(Settings settings)
{
    int active, maximum, started, cleanupFailures;
    readonly SemaphoreSlim slots = new(settings.Concurrency);
    public object Diagnostics() => new { active, maximum, started, cleanupFailures };
    static readonly HashSet<string> Allowed = ["valid", "sleep", "tree", "stdout", "stderr", "crash", "malformed", "nonfinite", "slowstdin", "near-exit"];
    static bool Executable(string path) => Path.IsPathFullyQualified(path) && File.Exists(path);
    static async Task<string> Drain(Stream stream, string label, CancellationTokenSource stop)
    {
        using var output = new MemoryStream(); var buffer = new byte[1024];
        while (true)
        {
            var count = await stream.ReadAsync(buffer, stop.Token); if (count == 0) break;
            if (output.Length + count > Settings.OutputCap) { stop.Cancel(); throw new InvalidDataException(label + " quota"); }
            output.Write(buffer, 0, count);
        }
        return new UTF8Encoding(false, true).GetString(output.ToArray());
    }
    static bool ValidResponse(string text, byte[] input)
    {
        try
        {
            using var doc = JsonDocument.Parse(text); using var req = JsonDocument.Parse(input);
            var root = doc.RootElement; var state = root.GetProperty("state");
            if (state.GetProperty("steps").GetUInt32() != req.RootElement.GetProperty("steps").GetUInt32() || state.GetProperty("seed").GetUInt32() != req.RootElement.GetProperty("seed").GetUInt32()) return false;
            foreach (var key in new[] { "period_s", "position_error_relative", "period_error_relative", "max_energy_drift_relative", "max_angular_momentum_drift_relative" })
                if (!double.IsFinite(state.GetProperty(key).GetDouble())) return false;
            foreach (var key in new[] { "position_m", "velocity_m_s" })
            {
                var a = state.GetProperty(key); if (a.GetArrayLength() != 2 || a.EnumerateArray().Any(v => !double.IsFinite(v.GetDouble()))) return false;
            }
            return double.IsFinite(root.GetProperty("runtime_ms").GetDouble());
        }
        catch (Exception e) when (e is JsonException or KeyNotFoundException or InvalidOperationException or FormatException or OverflowException) { return false; }
    }
    public async Task<Outcome> Run(byte[] body, string? fixture, bool delayed, CancellationToken cancellation)
    {
        if (cancellation.IsCancellationRequested) return new("Cancelled", 499, "", 0, 0, 0, true);
        if (!Executable(settings.Worker)) return new("Unavailable", 503, "", 0, 0, 0, true);
        if (fixture is not null && (!settings.Fixtures || !Allowed.Contains(fixture) || !Executable(settings.Python) || !Executable(settings.FixturePath))) return new("InvalidFixture", 400, "", 0, 0, 0, true);
        var start = Stopwatch.GetTimestamp(); using var deadline = CancellationTokenSource.CreateLinkedTokenSource(cancellation); deadline.CancelAfter(settings.DeadlineMs);
        var info = new ProcessStartInfo { UseShellExecute = false, RedirectStandardInput = true, RedirectStandardOutput = true, RedirectStandardError = true, CreateNoWindow = true, WorkingDirectory = Path.GetDirectoryName(settings.Worker)! };
        info.Environment.Clear(); info.Environment["PATH"] = OperatingSystem.IsLinux() ? "/usr/bin:/bin" : Environment.GetEnvironmentVariable("PATH");
        info.Environment["LANG"] = "C.UTF-8";
        if (settings.Fixtures && fixture is not null && Environment.GetEnvironmentVariable("GENESIS_PID_LEDGER") is { } ledger && Path.IsPathFullyQualified(ledger)) info.Environment["GENESIS_PID_LEDGER"] = ledger;
        var executable = fixture is null ? settings.Worker : settings.Python;
        info.FileName = OperatingSystem.IsLinux() ? "/usr/bin/setsid" : executable;
        if (OperatingSystem.IsLinux())
        {
            info.ArgumentList.Add("/usr/bin/time"); info.ArgumentList.Add("-f");
            info.ArgumentList.Add("GENESIS_RESOURCE %U %S"); info.ArgumentList.Add("--"); info.ArgumentList.Add(executable);
        }
        if (fixture is not null) { info.ArgumentList.Add(settings.FixturePath); info.ArgumentList.Add(fixture); }
        else if (delayed) info.ArgumentList.Add("--delay-test");
        using var process = new Process { StartInfo = info }; Task<string>? stdout = null, stderr = null;
        string kind = "Failed", text = ""; int http = 502, pid = 0; double? cpu = null; bool cleaned = true, acquired = false;
        try
        {
            await slots.WaitAsync(deadline.Token); acquired = true; cancellation.ThrowIfCancellationRequested(); process.Start(); pid = process.Id; Interlocked.Increment(ref started);
            var count = Interlocked.Increment(ref active); int prior;
            do { prior = maximum; if (count <= prior) break; } while (Interlocked.CompareExchange(ref maximum, count, prior) != prior);
            stdout = Drain(process.StandardOutput.BaseStream, "stdout", deadline); stderr = Drain(process.StandardError.BaseStream, "stderr", deadline);
            await process.StandardInput.BaseStream.WriteAsync(body, deadline.Token); process.StandardInput.Close();
            await process.WaitForExitAsync(deadline.Token); text = await stdout; var errors = await stderr;
            if (OperatingSystem.IsLinux())
            {
                var resource = errors.Split('\n').LastOrDefault(line => line.StartsWith("GENESIS_RESOURCE ", StringComparison.Ordinal));
                var parts = resource?.Split(' ');
                if (parts is { Length: 3 } && double.TryParse(parts[1], CultureInfo.InvariantCulture, out var user) && double.TryParse(parts[2], CultureInfo.InvariantCulture, out var system)) cpu = (user + system) * 1000;
            }
            else { try { cpu = process.TotalProcessorTime.TotalMilliseconds; } catch (InvalidOperationException) { } }
            if (process.ExitCode != 0) { kind = process.ExitCode == 2 && fixture is null ? "Rejected" : "WorkerExit"; http = kind == "Rejected" ? 400 : 502; }
            else if (!ValidResponse(text, body)) { kind = "InvalidResult"; http = 502; }
            else { kind = "Completed"; http = 200; }
        }
        catch (OperationCanceledException) { kind = cancellation.IsCancellationRequested ? "Cancelled" : "TimedOut"; http = kind == "Cancelled" ? 499 : 504; }
        catch (InvalidDataException) { kind = "OutputQuota"; http = 502; }
        catch (Exception e) { kind = "WorkerFailure"; http = 502; Console.Error.WriteLine("worker failure type: " + e.GetType().Name); }
        finally
        {
            if (pid != 0) { cleaned = await LinuxOwnership.Cleanup(process); if (!cleaned) Interlocked.Increment(ref cleanupFailures); Interlocked.Decrement(ref active); }
            foreach (var task in new[] { stdout, stderr })
            {
                if (task is null) continue;
                try { await task.WaitAsync(TimeSpan.FromSeconds(2)); }
                catch (InvalidDataException) { kind = "OutputQuota"; http = 502; }
                catch (Exception) { }
            }
        }
        if (acquired) slots.Release();
        if (!cleaned) { kind = "CleanupFailure"; http = 502; }
        if (cancellation.IsCancellationRequested) { kind = "Cancelled"; http = 499; }
        return new(kind, http, kind == "Completed" ? text : "", Stopwatch.GetElapsedTime(start).TotalMilliseconds, cpu, pid, cleaned);
    }
}
static class LinuxOwnership
{
    [DllImport("libc", SetLastError = true)] static extern int kill(int pid, int signal);
    [DllImport("libc", SetLastError = true)] static extern int prctl(int option, ulong value, ulong a, ulong b, ulong c);
    [DllImport("libc", SetLastError = true)] static extern int waitpid(int pid, out int status, int options);
    public static void Initialize() { if (OperatingSystem.IsLinux() && prctl(36, 1, 0, 0, 0) != 0) throw new InvalidOperationException("subreaper setup failed"); }
    static List<int> Members(int group)
    {
        var result = new List<int>();
        foreach (var dir in Directory.EnumerateDirectories("/proc"))
        {
            if (!int.TryParse(Path.GetFileName(dir), out var pid)) continue;
            try { var stat = File.ReadAllText(Path.Combine(dir, "stat")); var fields = stat[(stat.LastIndexOf(')') + 2)..].Split(' '); if (int.Parse(fields[2]) == group && int.Parse(fields[3]) == group) result.Add(pid); }
            catch (Exception e) when (e is IOException or UnauthorizedAccessException) { }
        }
        return result;
    }
    public static async Task<bool> Cleanup(Process process)
    {
        var group = process.Id;
        if (OperatingSystem.IsLinux() && Members(group).Count != 0) _ = kill(-group, 9);
        if (!process.HasExited) { try { process.Kill(entireProcessTree: true); } catch (InvalidOperationException) { } }
        try { await process.WaitForExitAsync().WaitAsync(TimeSpan.FromSeconds(2)); } catch (TimeoutException) { return false; }
        if (!OperatingSystem.IsLinux()) return process.HasExited;
        var start = Stopwatch.GetTimestamp();
        while (Stopwatch.GetElapsedTime(start).TotalSeconds < 2)
        {
            while (waitpid(-group, out _, 1) > 0) { }
            if (Members(group).Count == 0) return true;
            _ = kill(-group, 9); await Task.Delay(10);
        }
        return false;
    }
}
