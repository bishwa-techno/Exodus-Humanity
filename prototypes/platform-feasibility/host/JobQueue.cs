using System.Diagnostics;
namespace GenesisProbe;
sealed class Job(byte[] body, string? fixture)
{
    readonly object gate = new();
    public string Id { get; } = Guid.NewGuid().ToString("N");
    public byte[] Body { get; } = body; public string? Fixture { get; } = fixture;
    public CancellationTokenSource Cancellation { get; } = new();
    public long Submitted { get; } = Stopwatch.GetTimestamp();
    string state = "Queued"; Outcome? outcome; double? queueMs, endMs;
    public bool Terminal { get { lock (gate) return IsTerminal(state); } }
    static bool IsTerminal(string s) => s is "Completed" or "Failed" or "TimedOut" or "Cancelled";
    public bool Start(int waitMs)
    {
        lock (gate)
        {
            if (IsTerminal(state)) return false; queueMs = Stopwatch.GetElapsedTime(Submitted).TotalMilliseconds;
            if (queueMs > waitMs) { state = "TimedOut"; endMs = queueMs; return false; }
            state = "Running"; return true;
        }
    }
    public void Expire(int waitMs)
    {
        lock (gate) { if (state == "Queued" && Stopwatch.GetElapsedTime(Submitted).TotalMilliseconds >= waitMs) { state = "TimedOut"; endMs = Stopwatch.GetElapsedTime(Submitted).TotalMilliseconds; } }
    }
    public void Cancel()
    {
        lock (gate)
        {
            if (IsTerminal(state)) return; Cancellation.Cancel();
            if (state == "Queued") { state = "Cancelled"; endMs = Stopwatch.GetElapsedTime(Submitted).TotalMilliseconds; } else state = "CancellationRequested";
        }
    }
    public void Finish(Outcome result)
    {
        lock (gate)
        {
            if (IsTerminal(state)) return;
            outcome = Cancellation.IsCancellationRequested ? result with { Kind = "Cancelled", HttpStatus = 499, Output = "" } : result;
            state = Cancellation.IsCancellationRequested ? "Cancelled" : result.Kind switch { "Completed" => "Completed", "TimedOut" => "TimedOut", "Cancelled" => "Cancelled", _ => "Failed" };
            endMs = Stopwatch.GetElapsedTime(Submitted).TotalMilliseconds;
        }
    }
    public object Snapshot() { lock (gate) return new { id = Id, state, queueMs, endToEndMs = endMs, outcome }; }
}
sealed class JobQueue : IAsyncDisposable
{
    readonly object gate = new(); readonly Queue<Job> queue = new(); readonly Dictionary<string, Job> jobs = new();
    readonly SemaphoreSlim signal = new(0); readonly Settings settings; readonly WorkerRunner runner; readonly Task[] consumers;
    readonly CancellationTokenRegistration stoppingRegistration; readonly CancellationTokenSource sweepStop = new(); readonly Task sweeper; bool stopping;
    public JobQueue(Settings settings, WorkerRunner runner, CancellationToken stopping)
    {
        this.settings = settings; this.runner = runner;
        consumers = Enumerable.Range(0, settings.Concurrency).Select(_ => Consume()).ToArray(); stoppingRegistration = stopping.Register(Stop); sweeper = Sweep();
    }
    void Trim()
    {
        var liveQueued = queue.Where(j => !j.Terminal).ToArray(); queue.Clear(); foreach (var j in liveQueued) queue.Enqueue(j);
        var terminal = jobs.Values.Where(j => j.Terminal).OrderBy(j => j.Submitted).ToList();
        foreach (var j in terminal.Take(Math.Max(0, terminal.Count - settings.Retention))) { jobs.Remove(j.Id); j.Cancellation.Dispose(); }
    }
    public Job? Submit(byte[] body, string? fixture)
    {
        lock (gate) { Trim(); if (stopping || queue.Count >= settings.QueueCap) return null; var job = new Job(body, fixture); jobs.Add(job.Id, job); queue.Enqueue(job); signal.Release(); return job; }
    }
    public Job? Get(string id) { lock (gate) { Trim(); return jobs.GetValueOrDefault(id); } }
    public object Diagnostics() { lock (gate) { Trim(); return new { queued = queue.Count, retained = jobs.Count, terminal = jobs.Values.Count(j => j.Terminal), concurrency = settings.Concurrency, capacity = settings.QueueCap, retention = settings.Retention, stopping }; } }
    async Task Sweep()
    {
        using var timer = new PeriodicTimer(TimeSpan.FromMilliseconds(25));
        try { while (await timer.WaitForNextTickAsync(sweepStop.Token)) { lock (gate) { foreach (var j in jobs.Values) j.Expire(settings.QueueWaitMs); Trim(); } } }
        catch (OperationCanceledException) { }
    }
    async Task Consume()
    {
        while (true)
        {
            await signal.WaitAsync(); Job job;
            lock (gate) { if (queue.Count == 0) { if (stopping) return; continue; } job = queue.Dequeue(); }
            if (!job.Start(settings.QueueWaitMs)) continue;
            var result = await runner.Run(job.Body, job.Fixture, false, job.Cancellation.Token); job.Finish(result);
        }
    }
    void Stop() { lock (gate) { if (stopping) return; stopping = true; foreach (var j in jobs.Values) j.Cancel(); signal.Release(settings.Concurrency); } }
    public async ValueTask DisposeAsync()
    {
        Stop(); sweepStop.Cancel(); await sweeper; sweepStop.Dispose(); await Task.WhenAll(consumers).WaitAsync(TimeSpan.FromSeconds(5)); stoppingRegistration.Dispose(); signal.Dispose(); foreach (var j in jobs.Values) j.Cancellation.Dispose();
    }
}
