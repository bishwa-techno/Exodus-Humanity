# 01B Linux environment setup

27 December 2026 (Asia/Calcutta). User-authorized experimental setup; [manifest](evidence/runs/01b-20261227T132802Z/manifest.json). Initial repository clean at `6c53a5eb4c8f152da91ec9dd11fcd97ac3b72580`; remote main/iOS tips verified at that same commit, superseding the older tip in the prompt. Working branch `feasibility/01b-linux`. No commits, merge or push in this workstream.

## Selected test platform

| Item | Actual environment |
|---|---|
| Distro | Dedicated `ExodusFeasibility`, Ubuntu 24.04.5 LTS, x86-64, WSL2 |
| WSL / kernel | WSL 2.6.3.0;6.6.87.2-microsoft-standard-WSL2 |
| CPU | AMD Ryzen 7 7435HS exposed to WSL;6 logical CPUs |
| Memory | WSL MemTotal6068968 KiB, approximately5.79 GiB; Windows physical memory16591540 KiB, approximately15.82 GiB |
| Linux user / source | Unprivileged experimental user `genesis`; `~/projects/Exodus-Humanity` on Linux native filesystem |
| Independent reproduction | `~/projects/Exodus-Humanity-repro`; initially clean checkout, then exact reviewed patch snapshot |
| Native tools | GCC 13.3;Git 2.43;Python 3.12.3;GNU time;systemd PID1;cgroupv2 |
| Rust |1.91.1, rustfmt/clippy; explicit version selection for every measurement |
| .NET | SDK 10.0.401 exactly as global.json; net10.0; runtime 10.0.12 |
| Python packages | Existing requirements-lock.txt retained: NumPy2.4.6,SciPy1.17.1,pytest8.4.2 plus locked dependencies; isolated venv |

The previous `RoboticsBrain` Ubuntu 22.04.5 and Docker distributions remain separate and unchanged. Default distro remains outside this experiment. WSL global memory/CPU settings, Windows features, firewall and antivirus configuration were not changed. No AWS access, credentials, provisioned servers or graphics SDKs were used. The former EC2 removal is a user-supplied prerequisite, not a cloud failure.

## Approval, downloads and licenses

User approved a new dedicated distro and tool setup up to4GB downloaded/15GB disk. Official Ubuntu 24.04.5 WSL image:388975696 bytes; published SHA256 verified. Official .NET archive:240059572 bytes; Microsoft release-metadata SHA512 verified. Rustup binary:21372136 bytes; official SHA256 verified. [Download provenance](evidence/runs/01b-20261227T132802Z/tool-downloads.json), [initial import attempt](evidence/runs/01b-20261227T132802Z/distro-import.json). That import attempt failed on a missing parent directory; retry after creating only the ignored parent succeeded.

These three measured archives total650407404 bytes. Apt/Rust components/Cargo/pip also downloaded data; exact total network bytes were not metered and are not invented. The recorded archive sizes and measured install footprint fit the approved budget. At inspection the VHDX was5076156416 bytes; Rust toolchains1.2 GiB, .NET624 MiB, project trees714 MiB, pip cache53 MiB. These are overlapping filesystem/VHD measurements, not quantities to sum. About8.2 GiB remained free on D: after the main tests. No large artifacts are tracked in Git.

Ubuntu packages came from its signed official apt sources. New-distro packages:build-essential,Git,CA certificates,curl,Python/venv,time and .NET prerequisites libicu74/libssl3t64/zlib1g. No unrelated distro upgrade. SDK/Rust archive installation was user-local with no shell-profile edits; rustup binary was verified before execution. The legacy run.py `+stable` guard unexpectedly caused installation of stable 1.101.0 inside this isolated distro before rejecting the version. It is retained but unused; default/measurement compiler is1.91.1. This failure and other setup ownership/NTFS-copy issues are retained in the manifest.

Ubuntu packages carry their individual open-source licenses; copyright/license files remain in the distro. Rust/tooling and .NET include their license/third-party notices. Rust smoke crates retain Cargo.lock and their MIT/Apache notices; scientific wheels retain their package license files (including NumPy/SciPy BSD and pytest MIT). This records experimental prerequisites, not a completed future redistribution audit. No commercial subscriptions or new account credentials were needed.

## Reproduction workflow

The Linux checkout was created from a local Git bundle of the reviewed branch, avoiding a Git ownership exception on `/mnt/d`. The initial Linux clone was clean. The first legacy runner stopped at its stable-version guard; no claim that it passed is made. The portable runner pins1.91.1 and transfers only the explicit host/science/runner snapshot. File hashes are verified against Windows. The second independent checkout was also initially clean, then received the exact reviewed changes; new Cargo output and a new venv were built with shared package/download caches. These are clean-start source reproductions with a reviewed dirty patch, **not** clean-OS or fully uncached dependency runs. [Clean-start evidence](evidence/runs/01b-20261227T132802Z/reproduction/clean-start.json).

Current prepared environment, Windows repository root:

```powershell
.\scripts\feasibility\linux-server.bat --suite all
.\scripts\feasibility\linux-server.bat --suite science
.\scripts\feasibility\linux-server.bat --suite host
.\scripts\feasibility\linux-server.bat --suite jobs
.\scripts\feasibility\linux-server.bat --suite benchmark
.\scripts\feasibility\linux-server.bat --stop
```

Linux invocation:

```bash
cd ~/projects/Exodus-Humanity
python3 scripts/feasibility/linux_server.py --suite all
# Individual selectors:environment,build,science,host,jobs,benchmark
python3 scripts/feasibility/linux_server.py --stop
```

The Windows wrapper applies only hash-reviewed source files and aborts on unexpected Linux edits or a different base commit. It does not silently reset/update a checkout, install packages or create a distro. After future commits, review/reconcile the Linux checkout with the new commit or create a new clean clone before syncing. Run one suite at a time per checkout. Outputs print their Linux path under `.local/01b/run-*`; browse them through `\\wsl.localhost\ExodusFeasibility\home\genesis\projects\Exodus-Humanity\.local\01b` if needed.

## Rollback and stop

Normal runs stop their owned hosts in finally blocks. `--stop` validates the recorded PID plus Linux start time, then requests graceful stop; it never globally terminates WSL or a distro. Live-stop and Windows-to-WSL localhost were executed successfully. Compiler/build servers were also shut down using the SDK command during final cleanup. No permanent server startup was configured.

For rollback, stop the probes and retain/export results first. Tools, venvs and cloned sources are isolated to this new distro and ignored local storage; retirement/removal can be reviewed separately with a backup. Do not unregister existing distributions or remove shared Windows tools as a cleanup shortcut. No trusted certificates, firewall rules or WSL global settings need reverting for01B.

## Official references checked27 December 2026

- [Microsoft WSL commands](https://learn.microsoft.com/en-us/windows/wsl/basic-commands).
- [WSL filesystem performance guidance](https://learn.microsoft.com/en-us/windows/wsl/setup/environment).
- [Canonical WSL distributions](https://ubuntu.com/wsl/docs/latest/reference/distributions/) and [Ubuntu 24.04 release/checksum files](https://releases.ubuntu.com/24.04/).
- [Microsoft Ubuntu .NET installation compatibility](https://learn.microsoft.com/en-us/dotnet/core/install/linux-ubuntu-install) and [official10.0 release metadata](https://builds.dotnet.microsoft.com/dotnet/release-metadata/10.0/releases.json).
- [Official Rust installation](https://rust-lang.org/install) and [native linker prerequisites](https://doc.rust-lang.org/stable/book/ch01-01-installation.html).

Ubuntu 24.04 is the explicitly tested LTS baseline, chosen for existing lock compatibility and Python 3.12 availability. It is not a claim that no newer LTS exists. Patch/tool updates require repeat qualification before adopting them.


## Recorded bootstrap operations (already performed; installation requires approval)

Windows generated a local baseline bundle and imported the checksum-verified official image into a new ignored storage location:

```powershell
git bundle create .local/01b/source.bundle feasibility/01b-linux
# Only for a new, approved distro name; do not overwrite an existing distro.
wsl --import ExodusFeasibility D:\Exodus\Exodus-Humanity\.local\wsl\ExodusFeasibility D:\Exodus\Exodus-Humanity\.local\01b\ubuntu-24.04.5-wsl-amd64.wsl --version 2
```

Inside only the new distro, root created the experimental user and installed prerequisites:

```bash
useradd -m -s /bin/bash genesis
apt-get update
apt-get install --no-install-recommends build-essential git ca-certificates curl python3 python3-venv time libicu74 libssl3t64 zlib1g
```

As `genesis`, verified archives were extracted to`~/.local/dotnet`and the checksum-verified rustup binary was run with`-y --no-modify-path --profile minimal --default-toolchain 1.91.1`; rustfmt/clippy were added explicitly to1.91.1. No fetched shell script was executed. Export PATH and DOTNET_ROOT only in the current shell when using the tools directly:

```bash
export PATH="$HOME/.cargo/bin:$HOME/.local/dotnet:$PATH"
export DOTNET_ROOT="$HOME/.local/dotnet"
git clone --no-hardlinks --single-branch --branch feasibility/01b-linux /mnt/d/Exodus/Exodus-Humanity/.local/01b/source.bundle ~/projects/Exodus-Humanity
cd ~/projects/Exodus-Humanity
python3 -m venv prototypes/platform-feasibility/science/.venv
prototypes/platform-feasibility/science/.venv/bin/python -m pip install --only-binary=:all: -r prototypes/platform-feasibility/science/requirements-lock.txt
```

Then the Windows wrapper's`--sync-only`transfers the reviewed uncommitted probe patch;`--suite all`runs it. These installation notes do not authorize repeating setup on other distros, changing globalWSL policy or retiring/removing any distro.
