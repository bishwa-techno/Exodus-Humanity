# R0-R visual documentation and review context

31 December 2026, Asia/Calcutta. User requested a screenshot document for every visual scenario because the existing graphics/movement context was insufficient for manual calculation verification. This work creates review documentation, not a new simulator or graphics bench. Genesis remains separate from Exodus.

## Deliverables

Open [R0_R_Visual_Test_Atlas.html](../../technical-research/visual-reviews/R0_R_Visual_Review_2026-12-31/R0_R_Visual_Test_Atlas.html) in a browser. It works offline, with search and expandable scenarios. Keep its screenshot/media/data folders alongside it. The portable ZIP contains the whole package; extract before opening.

[R0_R_Visual_Overview.pdf](../../technical-research/visual-reviews/R0_R_Visual_Review_2026-12-31/R0_R_Visual_Overview.pdf) is a 22-page guided overview, with selected actual screenshots, contact sheets and worked examples. It does not replace the complete HTML screenshot catalogue.

The complete atlas covers 225 captured views and 300 original PNGs:

[Portable ZIP](../../technical-research/visual-reviews/R0_R_Visual_Review_2026-12-31.zip): 13,206,562 bytes; SHA256 `ce16082d11fa060dadf2fee190dd05878ca0bf865167898a97f84c2a3395a367`. All 300 original screenshot hashes, downloaded asset bytes, document links, four 17-frame GIFs and ZIP integrity verified. The package and document checks are separate from the retained favicon network failure and pending user acceptance.

| Group | Views |
|---|---:|
| Every selected celestial object | 6 |
| Root/camera-relative frames and exact time | 2 |
| Every circle/ellipse saved sample | 34 |
| Actual step/play/pause/end control sequence | 1 |
| All v2 effect contexts and v1 compatibility cases | 51 |
| Every composite entity selection | 14 |
| Both validation overview modes | 2 |
| Every canonical recorded report row | 113 |
| 1024 px and 390 px resize views | 2 |

These counts describe document views; they are not225 independent new numerical tests. The complete80-input structural/authority corpus is indexed separately in `Corpus_Coverage.csv`. Most malformed transport inputs have no physical scene and are not invented as visual scenarios. Original per-image hashes and source/asset bindings are retained in `capture-manifest.json`.

Four GIFs use the 34 actual trajectory PNG frames: two at the inspector's250 ms/sample cadence, two with display durations proportional to saved scientific-time gaps. The latter scale a cycle to 12 seconds, rounded to 10 ms GIF timing, plus a 1-second end hold. No interpolation, integration or extrapolation was added. GIFs loop the recorded sequence; the actual viewer stops at the final sample. Two contact sheets label samples 0/4/8/12/16 with saved times.

Worked examples explain the 0.25 m camera-relative offset at 10^12 m, exact1 ns/1 ms at one billion Julian years, analytic orbit period/radii/speeds, Gm/r² scalar reference, comparator tolerances and balanced/imbalanced material transfers. Accounting diagrams derive links from actual input descriptors and recorded inclusion/exclusion/rejection output; they are labeled document illustrations, not force vectors or new application functionality.

## Actual source, capture and verification

Branch `feasibility/science-r0-r`, HEAD `1523dd2e8f3eb3f265cac2e995017eba0aa5eea9` (user's `R0 Acceptance` commit). Captured managed source `fb0f1426947663030e89c44ad4c974da0dc7b7481399e2de4d254e9ce92b005d`. The repository was clean before this documentation task. Only documentation/assets were added or updated; application/fixtures/managed executable source and numerical tolerances remain unchanged.

Existing `r0r-visual` on port37921 was reused read-only. Browser automation changed selection/slider/control state, not scientific data. Both recorded report and corpus report hashes were verified before capture. Source, input bytes, selected details, expected/observed results, actual table cells, screenshot hashes and application network events are saved in the package.

Chrome 159.0.8154.113, primary viewport 1400×1100/DPR 1; extra widths1024 and 390 at 844 px height. Used existing Windows Node 24 WebSocket support and existing Pillow; no package/framework/SDK install, trust/firewall/AV/cloud change. Isolated headless Chrome sessions exposed only ephemeral loopback debugging ports and were closed through their own browser connections. The pre-existing viewer was preserved.

The automated capture completed all 225 views and 300 PNGs. Step advanced0→1, Play advanced further, Pause preserved the sample after a wait, and scrub/play at 16 remained at validity end. No JavaScript exceptions, console-error callbacks, failed requests or external application requests were captured. **The strict network gate is FAIL because the automatically requested `/favicon.ico` returned404.** This original result is retained, not rewritten as PASS. It is a missing optional icon, not a fixture or calculation failure.

Offline document verification passed:225 catalogue entries, search/expand behavior, all overview images loaded, no document JavaScript exceptions and PDF export. The PDF has 22 page objects. Four GIFs retain17 frames each. `document-browser-check.json`, `animation-method.json`, captured source copies and original screenshots make the documentation process reviewable. This is not a fresh full post-commit WSL/Docker qualification.

## Review scope and remaining gates

Humans inspect display semantics, source accounting, error visibility and usability. Independent numerical references and automated typed/property tests establish numerical agreement; moving dots cannot establish scientific validity or conservation. User observations are still required for V01–V07; this document does not infer approval from captures. “Insufficient visual context” remains an acceptable review finding.

Visible limitations are explained rather than hidden: moon/planet labels overlap at the wide scale; root view uses an explicitly labeled off-scale placeholder; composite plot includes only the first 11 of 14 entities; long status text wraps; historical v1/unknown/rejected contexts can have blank graphs. No live force resolution, velocity/acceleration overlay, zoom/pan, convergence plots or full scientific animation bench was implemented. Such work belongs to separately approved stage scope.

Matching live commands, from repository root:

```powershell
.\scripts\feasibility\science\science-visual.bat --source fixture --instance r0r-visual
.\scripts\feasibility\science\science-status.bat --instance r0r-visual
.\scripts\feasibility\science\science-stop.bat --instance r0r-visual
```

Use the latest printed loopback URL after a restart. Bare commands target default `user`; `r0-visual` is a different historical instance. Do not stop the older viewer or unrelated processes. Reading the atlas/PDF needs no server at all.

No commit, merge or push performed in this task. R0-R manual/user acceptance, full qualification after the user's commit and any later-stage implementation remain separate pending gates. Read this after `R0_R_Progress_and_Acceptance_2026-12-31.md`; retain that earlier evidence under its original dirty source identity.
