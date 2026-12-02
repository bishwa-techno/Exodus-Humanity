using System.Diagnostics;
using System.Text;

// Disposable loopback HTTP/process boundary, not a production service.
var builder = WebApplication.CreateBuilder(args);
builder.Logging.ClearProviders();
var app = builder.Build();
app.Urls.Clear();
app.Urls.Add("http://127.0.0.1:5087");
app.MapGet("/health", () => Results.Json(new { status = "ok", smokeOnly = true }));
app.MapPost("/run", async (HttpContext context) =>
{
    var worker = Environment.GetEnvironmentVariable("GENESIS_SMOKE_WORKER");
    if (worker is null || !Path.IsPathFullyQualified(worker) || !File.Exists(worker))
        return Results.Problem("Set GENESIS_SMOKE_WORKER to the built Rust probe", statusCode: 503);
    if (context.Request.ContentLength > 4096) return Results.StatusCode(413);
    using var requestTimeout = CancellationTokenSource.CreateLinkedTokenSource(context.RequestAborted);
    requestTimeout.CancelAfter(TimeSpan.FromSeconds(2));
    using var process = new Process { StartInfo = new ProcessStartInfo(worker) {
        UseShellExecute = false, RedirectStandardInput = true, RedirectStandardOutput = true,
        RedirectStandardError = true, CreateNoWindow = true } };
    // Explicit disposable fixture to exercise forced timeout/cleanup; not a worker feature proposal.
    if (context.Request.Query.ContainsKey("timeoutFixture")) process.StartInfo.ArgumentList.Add("--delay-test");
    var started = false;
    try
    {
        using var reader = new StreamReader(context.Request.Body, Encoding.UTF8);
        var buffer = new char[4097];
        var length = await reader.ReadBlockAsync(buffer.AsMemory(), requestTimeout.Token);
        if (length > 4096) return Results.StatusCode(413);
        process.Start(); started = true;
        var stdout = process.StandardOutput.ReadToEndAsync(requestTimeout.Token);
        var stderr = process.StandardError.ReadToEndAsync(requestTimeout.Token);
        await process.StandardInput.WriteAsync(buffer.AsMemory(0, length), requestTimeout.Token);
        process.StandardInput.Close();
        await process.WaitForExitAsync(requestTimeout.Token);
        var output = await stdout; _ = await stderr;
        return process.ExitCode == 0 ? Results.Text(output, "application/json")
            : Results.Json(new { error = "worker rejected request", workerExitCode = process.ExitCode }, statusCode: 400);
    }
    catch (OperationCanceledException) { return Results.StatusCode(context.RequestAborted.IsCancellationRequested ? 499 : 504); }
    catch (Exception) { return Results.Problem("worker invocation failed", statusCode: 502); }
    finally
    {
        if (started && !process.HasExited) { process.Kill(entireProcessTree: true); await process.WaitForExitAsync(); }
    }
});
app.Run();
