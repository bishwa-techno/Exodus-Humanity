using System.Text.Json;
using GenesisProbe;
// Direct deterministic publication-race check, no server or new test framework.
if (args.Contains("--state-self-test"))
{
    var completed = new Outcome("Completed", 200, "must-not-publish-after-cancel", 1, 0, 0, true);
    var cancelled = new Job([], null); cancelled.Start(3000); cancelled.Cancel(); cancelled.Finish(completed);
    var snapshot = JsonSerializer.SerializeToElement(cancelled.Snapshot());
    if (snapshot.GetProperty("state").GetString() != "Cancelled" || snapshot.GetProperty("outcome").GetProperty("Output").GetString() != "") throw new InvalidOperationException("cancelled result leaked");
    var won = new Job([], null); won.Start(3000); won.Finish(completed); won.Cancel();
    if (JsonSerializer.SerializeToElement(won.Snapshot()).GetProperty("state").GetString() != "Completed") throw new InvalidOperationException("terminal state changed");
    var queued = new Job([], null); queued.Cancel(); queued.Finish(completed);
    if (JsonSerializer.SerializeToElement(queued.Snapshot()).GetProperty("outcome").ValueKind != JsonValueKind.Null) throw new InvalidOperationException("queued cancellation published result");
    Console.WriteLine("3 terminal-publication race assertions PASS"); return;
}
// Disposable loopback experiment, not a production API.
var builder = WebApplication.CreateBuilder(args);
builder.Logging.ClearProviders();
builder.WebHost.ConfigureKestrel(o => { o.Limits.MaxRequestBodySize = null; o.Limits.MaxConcurrentConnections = 32; });
var app = builder.Build();
var settings = new Settings();
// Only the explicitly selected Docker profile may bind its private container interface.
// Host publication is separately constrained to127.0.0.1 by the lifecycle backend.
var containerProfile = Environment.GetEnvironmentVariable("GENESIS_CONTAINER_PROFILE") == "1";
var kubernetesMarker = Environment.GetEnvironmentVariable("GENESIS_KUBERNETES_FEASIBILITY") == "1" && File.Exists("/run/genesis/runtime-profile") && File.ReadAllText("/run/genesis/runtime-profile").Trim() == "local-kubernetes-feasibility";
if (containerProfile && !File.Exists("/.dockerenv") && !kubernetesMarker) throw new InvalidOperationException("Container profile requires explicit runtime marker");
app.Urls.Clear(); app.Urls.Add($"http://{(containerProfile ? "0.0.0.0" : "127.0.0.1")}:{settings.Port}");
LinuxOwnership.Initialize();
var runner = new WorkerRunner(settings);
await using var jobs = new JobQueue(settings, runner, app.Lifetime.ApplicationStopping);
using var syncSlots = new SemaphoreSlim(settings.Concurrency);
app.MapGet("/health", () => Results.Json(new { status = "ok", smokeOnly = true }));
if (Environment.GetEnvironmentVariable("GENESIS_LIFECYCLE_INSTANCE") is { } lifecycleInstance)
    app.MapGet("/identity", () => Results.Json(new {
        instance = lifecycleInstance,
        source = Environment.GetEnvironmentVariable("GENESIS_LIFECYCLE_SOURCE"),
        config = Environment.GetEnvironmentVariable("GENESIS_LIFECYCLE_CONFIG"),
        component = "legacy-orbit-host", stage = "PREP", maturity = "legacy-fixture"
    }));

async Task<(byte[]? Body, IResult? Error)> ReadRequest(HttpContext context)
{
    if (context.Request.ContentLength > Settings.InputCap) return (null, Results.StatusCode(413));
    using var deadline = CancellationTokenSource.CreateLinkedTokenSource(context.RequestAborted, app.Lifetime.ApplicationStopping);
    deadline.CancelAfter(settings.DeadlineMs);
    try
    {
        var bytes = new byte[Settings.InputCap + 1]; var length = 0;
        while (length < bytes.Length)
        {
            var read = await context.Request.Body.ReadAsync(bytes.AsMemory(length), deadline.Token);
            if (read == 0) break; length += read;
        }
        if (length > Settings.InputCap) return (null, Results.StatusCode(413));
        var payload = bytes[..length]; using var doc = JsonDocument.Parse(payload); var value = doc.RootElement;
        if (value.ValueKind != JsonValueKind.Object || value.EnumerateObject().Count() != 2 ||
            !value.TryGetProperty("steps", out var steps) || !steps.TryGetUInt32(out var n) || n < 128 || n > 1_000_000 ||
            !value.TryGetProperty("seed", out var seed) || !seed.TryGetUInt32(out _))
            return (null, Results.Json(new { error = "invalid request" }, statusCode: 400));
        return (payload, null);
    }
    catch (OperationCanceledException) { return (null, Results.StatusCode(context.RequestAborted.IsCancellationRequested ? 499 : 408)); }
    catch (JsonException) { return (null, Results.StatusCode(400)); }
}
string? Fixture(HttpContext c) => settings.Fixtures ? c.Request.Query["fixture"].FirstOrDefault() : null;
app.MapPost("/run", async (HttpContext context) =>
{
    var (body, error) = await ReadRequest(context); if (error is not null) return error;
    if (!await syncSlots.WaitAsync(0)) return Results.StatusCode(429);
    using var cancellation = CancellationTokenSource.CreateLinkedTokenSource(context.RequestAborted, app.Lifetime.ApplicationStopping);
    try
    {
        var result = await runner.Run(body!, Fixture(context), context.Request.Query.ContainsKey("timeoutFixture"), cancellation.Token);
        if (cancellation.IsCancellationRequested) return Results.StatusCode(499);
        return result.Kind == "Completed" ? Results.Text(result.Output, "application/json") : Results.Json(new { error = result.Kind }, statusCode: result.HttpStatus);
    }
    finally { syncSlots.Release(); }
});
app.MapPost("/jobs", async (HttpContext context) =>
{
    var (body, error) = await ReadRequest(context); if (error is not null) return error;
    var job = jobs.Submit(body!, Fixture(context)); return job is null ? Results.StatusCode(429) : Results.Json(job.Snapshot(), statusCode: 202);
});
app.MapGet("/jobs/{id}", (string id) => jobs.Get(id) is { } j ? Results.Json(j.Snapshot()) : Results.StatusCode(404));
app.MapPost("/jobs/{id}/cancel", (string id) =>
{
    var job = jobs.Get(id); if (job is null) return Results.StatusCode(404); job.Cancel(); return Results.Json(job.Snapshot());
});
if (settings.Fixtures) app.MapGet("/diagnostics", () => Results.Json(new { jobs = jobs.Diagnostics(), workers = runner.Diagnostics() }));
await app.RunAsync();
