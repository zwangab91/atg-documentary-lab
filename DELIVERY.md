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

A changed master, caption file or description reopens that cut and the joint decision. A changed title or thumbnail reopens the joint decision. Recheck the affected pairings and repeat the fresh viewing if the promise changes comprehension. Changing scope reopens the joint decision while preserving unchanged film reviews. The command never grants approval. Keep generated metadata intact.

## Screen and decide

Use [independent reviewers](REVIEWERS.md). Screen every export end to end. Check pronunciation, levels, visual continuity, phone legibility and muted caption timing. Reject duplicate masters, watermarks, internal labels and incomplete coverage.

- Record dated evidence, reviewer roles, coverage, fixes and rechecks. In each film review fill `SOURCE=work/...` with a nonempty editable project or build script. Shared projects are welcome.
- Record one principal reference comparison as `COMPARE=QUANTA@00:01:00 CUT@00:02:08`. Replace the example ID and times with actual HH:MM:SS positions. Use a reference time in the viewing register and explain the comparison.
- Keep one current line per decision. `SCIENCE`, `CLARITY` and `CRAFT` start OPEN. Each independent reviewer returns PASS after successful checks or BLOCKED for a material failure. The producer sets `VERDICT` to NEEDS_REVISION for creative shortcomings, BLOCKED for unresolved barriers or READY only when all requirements pass. Reopen affected decisions whenever new evidence or a changed presentation warrants it.

In the handoff, cover all requested films and every package pairing. Include versions, reuse, comparison limits, disclosure decisions and owner test options. Explain why the strongest eligible film beats its closest rival. Verify retrieval from backup and reopen an editable project with its dependencies before setting `RECOVERY=VERIFIED`. Keep the full set open until every cut is ready.

## Final check

```sh
python3 pilot.py check FULL9 --decode
```

Check a stable copy while edits are paused. This read-only check validates records, file versions, timestamps and decoding. Reviewers remain responsible for truth, actual viewing, rights, recoverability and the viewer experience. Stop before release.

**Older work.** Archive the previous private study. Carry forward verified observations only for matching IDs and sources in the current template. Revisit comparisons using retired entries. Update older claims and rights registers to the current headers. Run `prepare` and independently recheck any unversioned decisions before approval.
