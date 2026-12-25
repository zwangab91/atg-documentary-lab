# Private production and handoff

The [quality standards](ACCEPTANCE.md) govern creative decisions. This guide covers files, review records and recovery. Use the commissioned mode in every command.

## Start and resume safely

Check narration, sound, rendering, storage and authorized access early. Test a small save and restore in an owner-accessible private location. Back up the editable work, dependencies, evidence, progress and exports there. A public checkout cannot restore production. If recovery is uncertain, keep it open, report the gap and continue work you can preserve safely.

For a new project, initialize the private registers without overwriting existing work.

```sh
mkdir -p private shared work deliver
cp -n tracking/claims-template.csv shared/claims.csv
cp -n tracking/rights-template.csv shared/rights.csv
cp -n tracking/references-template.csv shared/references.csv
```

| Private location | Contents |
|---|---|
| `work/`, `PROGRESS.md` | Editable projects, assets, dependencies, reproducible render instructions, milestones, backup location, reopen steps and gaps. Record total time and cost across all cuts, including unused work. Mark unknowns honestly. |
| `shared/` | Common decisions and evidence cutoff in `brief.md`, plus [claims](RESEARCH.md), [rights](tracking/rights-template.csv) and [viewing records](README.md) in the three CSVs. |
| `deliver/ID/` | Complete `film.mp4` with one H.264 picture and one AAC soundtrack, 16:9 square pixels, 1080p or higher. Timed English `en.srt`, `description.md` with chapters, sources, credits and disclosures, and `review.md`. Use the [assigned IDs](CREATIVE_BRIEF.md). |
| `deliver/packages/P1/` through `P3/` | Distinct `title.txt` files with one line up to 100 characters each. Original `thumbnail.jpg` files at 16:9, at least 1280 × 720. |
| `deliver/HANDOFF.md` | Joint decision on the requested films and packages, findings, remaining risks and private retrieval instructions. |

Check every asset’s rights, credit and disclosure. Complete every field, using “none required” where justified. Point `proof_path` to a project-relative file in `private/`, `shared/` or `work/`. Keep `clearance` OPEN or BLOCKED until verified, then use CLEARED.

## Before screening

```sh
python3 pilot.py prepare FULL9
```

Run this before independent review and again after changing viewer-facing files. It creates OPEN drafts for available films, records durations and hashes, and prepares the handoff once all cuts and packages are present. Missing inputs return a nonzero exit. Treat any previous handoff as stale until preparation and checks succeed. Unchanged reviews survive. A superseded draft is saved beside its replacement as `*-previous-*.md`. Keep those records private and separate from current decisions.

Back up the strongest export and its reports before replacing files. `prepare` archives review text only. A changed master, caption file or description reopens that cut and the joint decision. A changed title or thumbnail reopens the joint decision. Recheck affected pairings and repeat fresh clarity screenings if the promise could change comprehension. Changing scope reopens the joint decision while preserving unchanged film reviews. The command never grants approval. Keep generated metadata intact.

## Screen and decide

For each export, collect [nine independent reports](REVIEWERS.md) privately before combining them in that cut’s `review.md`. Only the producer edits the combined record. Check pronunciation, levels, visual continuity, phone legibility and muted caption timing. Reject duplicate masters, watermarks, internal labels and incomplete coverage.

### Individual findings

`prepare` creates three numbered lines each for `SCIENCE`, `CLARITY` and `CRAFT`, in the order of perspectives in the reviewer prompts. Use distinct subagent IDs within the film. Leave incomplete reports OPEN. Replace the placeholders below with real findings.

```text
SCIENCE_1=<reviewer ID> | FULL_AV | PASS | <evidence or private report reference>
CLARITY_2=<reviewer ID> | FULL_AV | CONCERN | <specific objection and location>
RECHECK_CLARITY_2=RESOLVED | <independent reviewer ID> | <resolution and supporting evidence>
```

Use `FULL_AV` only for complete audiovisual screening. Preserve initial concerns. Add a matching `RECHECK_` line only after a different independent reviewer verifies the resolution. Another panel member can do this. Keep creative preferences in the comparison notes. Record dated reports, evidence, overall reactions, fixes and rechecks in prose or linked private records.

After collecting fresh blind reports, revisit open objections from prior versions. Trace each to a verified resolution in the current review before approval.

### Decisions

- Fill `SOURCE=work/...` with a nonempty editable project or build script. Shared projects are welcome.
- Keep all three craft comparisons. Summarize one as `COMPARE=QUANTA@00:01:00 CUT@00:02:08` using actual HH:MM:SS positions, a recorded reference moment and an explanation. For blind comparisons, retain individual preferences, ties, reasons, regressions and the producer’s decision.
- Apply the [decision rules](ACCEPTANCE.md). Each dimension has one aggregate line, OPEN while incomplete, BLOCKED for an unresolved material failure and PASS only after successful checks. Set `VERDICT` to NEEDS_REVISION for creative shortcomings, BLOCKED for unresolved barriers or READY only when all requirements pass. Reopen affected decisions when new evidence warrants it.

The handoff uses aggregate decisions only. Cover all requested films and every package pairing. Include versions, reuse, comparison limits, disclosure decisions and owner test options. Explain why the strongest eligible film beats its closest rival. Verify retrieval from backup and reopen an editable project with its dependencies before setting `RECOVERY=VERIFIED`. Keep the full set open until every cut is ready.

## Final check

```sh
python3 pilot.py check FULL9 --decode
```

Check a stable copy while edits are paused. The read-only check validates file versions, timestamps, decoding, distinct reviewer IDs and recorded resolutions. Reviewers remain responsible for actual viewing, independence, evidence, rights, recovery and the viewer experience. Stop before release.

**Older work.** Archive the previous private study. Carry forward verified observations only for matching IDs and sources in the current template. Revisit comparisons using retired entries. Update older claims and rights registers to the current headers. Run `prepare` to archive earlier review formats and open fresh drafts. Complete the nine reviews before approving a film.
