# Official matching runtime image, locked to linux/amd64 content digest.
FROM mcr.microsoft.com/dotnet/aspnet:10.0.12-noble@sha256:0fa044f682cb7d93a5a90401a00c626c66f7b00b86922be9441f869eae039f80
# setsid/util-linux2.39.3-9ubuntu6.6 is already in this immutable base; install only pinned GNU time.
RUN apt-get update -qq && apt-get install -y --no-install-recommends time=1.9-0.2build1 && rm -rf /var/lib/apt/lists/*
COPY --chmod=0555 host/ /opt/genesis/host/
COPY --chmod=0555 worker /opt/genesis/worker
COPY --chmod=0555 foundation /opt/genesis/foundation
COPY --chmod=0444 foundation-codec/ /opt/genesis/foundation-codec/
COPY --chmod=0444 fixtures/ /opt/genesis/fixtures/
COPY --chmod=0444 schemas/ /opt/genesis/schemas/
COPY --chmod=0444 corpus/ /opt/genesis/corpus/
# Read-only payload files; their containing directories must remain traversable.
RUN chmod 0555 /opt/genesis/foundation-codec /opt/genesis/fixtures /opt/genesis/fixtures/extensions /opt/genesis/schemas /opt/genesis/corpus
ENV HOME=/tmp DOTNET_CLI_TELEMETRY_OPTOUT=1 DOTNET_EnableDiagnostics=0 GENESIS_SMOKE_WORKER=/opt/genesis/worker GENESIS_PORT=5091 GENESIS_CONTAINER_PROFILE=1
USER 10001:10001
WORKDIR /opt/genesis/host
STOPSIGNAL SIGTERM
ENTRYPOINT ["dotnet","/opt/genesis/host/HostSmoke.dll"]
