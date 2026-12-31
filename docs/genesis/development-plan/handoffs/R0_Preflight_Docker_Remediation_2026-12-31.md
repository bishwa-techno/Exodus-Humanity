# R0 preflight evidence remediation â€” 31 December 2026

Branch `feasibility/science-r0`, base `15c8ca7d4edc530014ecf6d3c6e9fb80e9ae69fd`. No commit, merge or push performed. This checkpoint precedes R0 implementation.

## Result

**PASS.** Source fingerprint `f248f047a4a60b3e80ded9c6699394ff0537c7adbb35a04629a181b9a2ef4e76`. Evidence: `docs/genesis/technical-research/evidence/runs/r0-evidence-remediation-20261231T130810Z/gate-result.json` and its seven command logs. All seven commands exited zero: Windows publisher tests (8), WSL publisher tests (8), three consecutive Docker reference runs (22 checks each), WSL all, Docker all. Docker all executed 60 delegated WSL unit checks, 22 direct reference checks, 21 direct integration checks, 2 delegated regression checks and 8 direct recovery checks. Delegation is explicit, not container execution.

## Change and diagnosis

The prior WinError 5 occurred while publishing evidence, not during the numerical calculation. A controlled Windows sharing-handle experiment reproduced replacement failure: the old writer passed ordinary writes but failed all ten concurrent-reader trials and the controlled deny-delete handle trial. The scoped publisher passed 20 ordinary replacements, ten concurrent-reader replacements and the controlled handle trial. This establishes a reproducible sharing mechanism, **not the identity of the historical lock owner**; antivirus attribution remains unknown.

`scripts/feasibility/science/evidence.py` creates exclusive same-directory temporary files, flushes and closes complete JSON, and retries only Windows replacement errors 5/32/33. Six attempts have a maximum cumulative sleep of 1.55 seconds. It preserves the previous complete destination and the new complete temporary file on persistent failure, emits bounded diagnostics and fails closed. Symlink/reparse and parent identity guards remain enforced. The shared lifecycle/state writer is unchanged. Docker tests distinguish publication failure, reference NOT RUN and unexecuted checks; no scientific work is retried to obtain a lucky PASS.

The first publisher unit run exposed an incomplete fake Docker HostConfig in the new test fixture; adding the missing fixture fields corrected it. Final Windows and WSL tests pass. Historical failed evidence, including `prep-docker-20261231T125126Z-e009ee/checks.json` and `checks.json.tmp-42380`, is preserved; before/after hashes are in `windows-before.json` and `windows-after.json`.

## Reproduction

From the repository root:

```powershell
python -m unittest discover -s scripts/feasibility/science -p test_evidence.py -v
.\scripts\feasibility\science\science-doctor.bat --sync
.\scripts\feasibility\science\science-docker.bat test --suite reference
.\scripts\feasibility\science\science-wsl.bat test --suite all
.\scripts\feasibility\science\science-docker.bat test --suite all
```

Original failed-run files must remain historical. Kubernetes TLS interception remains blocked; no trust/antivirus changes. Existing user instance metadata and unrelated containers are preserved. The current user expressly requested remediation **then R0**, so this successful gate permits that next work without an additional approval stop; it does not authorize R1, R2, production, commits or publishing.

## Concrete pre-R0 evidence identities

The pre-correction isolated reference also passed once: selection `prep-r-container-20261231T130813Z-f10d68`, direct `prep-docker-20261231T130813Z-ed0e36`, source `4b477a6adc5bc4e7238c9ccdef83b5abaedc7534dfe88d154208f2c34a9f0a8e`. A single pass did not resolve the reproduced sharing failure; the controlled before/after probe and explicit correction preceded the three-run closure below.

| Command | Selection/current run | Observed execution |
|---|---|---|
| reference-1 | `prep-r-container-20261231T131242Z-ca5ddf` | direct prep-docker-20261231T131242Z-6fbea9; 22 checks; reference PASS |
| reference-2 | `prep-r-container-20261231T131323Z-1cd292` | direct prep-docker-20261231T131323Z-de4d66; 22 checks; reference PASS |
| reference-3 | `prep-r-container-20261231T131400Z-0c57e4` | direct prep-docker-20261231T131400Z-64d5ee; 22 checks; reference PASS |
| wsl-all | `prep-20261231T131436Z-0bcec0` | 87 native PASS checks |
| docker-all | `prep-r-container-20261231T131527Z-4d4f7d` | 113 Docker-profile PASS checks, direct/delegated explicit |

All post-correction rows above use source `f248f047a4a60b3e80ded9c6699394ff0537c7adbb35a04629a181b9a2ef4e76`. `post-remediation-artifacts.json` in the master evidence folder preserves the original staged Linux artifact hashes and immutable image identity for that source, rather than substituting the later R0 image receipt. The source-scoped context remains ignored local build storage. The final R0 cleanup proof separately confirms no remaining owned containers and preservation of the unrelated exited container and stale historical user metadata. Original failed target/temp hashes were verified unchanged again at the end of R0 in `r0-final-20261231T140959Z/review-proof.json`.
