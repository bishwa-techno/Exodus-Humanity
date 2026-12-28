# Science feasibility foundation - PREP

The declarative [manifest](manifest.json) advertises only the legacy01B orbit/host fixture and available test suites. [Synthetic registration](fixtures/registration.json) and its HTML endpoint are test-only. The [container recipe](container/Dockerfile) and [profile](container/profile.json) are qualified for local PREP legacy-fixture compatibility after the user started/authorized Docker Desktop. See the [Docker report](../../docs/genesis/technical-research/PREP_Docker_Profile_Report.md).

Use the common [launcher runbook](../../scripts/feasibility/science/README.md). Do not add independent lifecycle wrappers for subsequent science modules. New scientific services, contracts, models and the Test Bench require their staged review gates. Source algorithms and earlier reference fixtures remain in their original prototype paths; production src is unchanged.
