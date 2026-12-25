# Private production and delivery

The [brief](../README.md) sets the creative standard. This is the file guide for `pilot.py`. Run commands from the repository root with Python 3.9+ and FFmpeg/FFprobe with libx264 and AAC.

## Setup and recovery

Check authorized access, narration, rendering and storage early. Test saving and restoring a small file in owner-accessible private storage. Resume verified work and back up projects, dependencies, evidence and exports there. Keep unverified recovery open. Continue work you can preserve safely.

```sh
python3 pilot.py plan FULL9
python3 pilot.py status FULL9
mkdir -p private shared work deliver
cp -n tracking/claims-template.csv shared/claims.csv
cp -n tracking/rights-template.csv shared/rights.csv
cp -n tracking/references-template.csv shared/references.csv
```

Use the [matrix](../tracking/matrix.csv) for IDs. FULL9 pairs each O1–O3 opening with each N1–N3 narrative. P1–P3 are shared across films. Only an explicit FULL3 request limits the set to A (O1N1), B (O2N3) and C (O3N2). Substitute FULL3 in each command then. Keep scope, cutoff and conclusions consistent. Share assets freely and adapt each edit to its story.

| Private location | Contents |
|---|---|
| `work/`, `PROGRESS.md` | Editable projects, assets, dependencies, render and recovery instructions, backup location, milestones, time, cost and gaps. |
| `shared/` | Common decisions and cutoff in `brief.md`, [claims and deductions](RESEARCH.md), rights and reference viewing records in the three CSVs. |
| `deliver/ID/` | `film.mp4` with one H.264 picture and one AAC soundtrack, 16:9 square pixels, 1080p or higher. Timed English `en.srt`, `description.md` with chapters, sources, credits and disclosures, plus `review.md`. |
| `deliver/packages/P1/` through `P3/` | Distinct `title.txt` files, one line up to 100 characters. Original phone-legible `thumbnail.jpg` files, 16:9 at least 1280 × 720. |
| `deliver/HANDOFF.md` | Decisions on every film and pairing, strongest film and why, tradeoffs, reuse, risks and private retrieval instructions. |

For each asset, record rights, credit and disclosure. Use CLEARED only with verified `proof_path` under `private/`, `shared/` or `work/`. Complete all fields.

Record each reference once across production. Include the viewer, source, coverage, HH:MM:SS moment, picture and sound, effect and lesson. If no authorized copy is accessible, use a comparable film by the same creator outside the list. Keep the ID, update `source` and document the original URL and reason in `substitution`. Reserve FULL_AV for complete audiovisual viewing. If incomplete, disclose the gap, keep treatments provisional and continue research.

## Review records

Save the strongest cut before replacing files. Run `python3 pilot.py prepare FULL9` before screenings and after edits. It preserves unchanged decisions and archives superseded review text only. Missing inputs leave preparation incomplete. A changed export, description or caption reopens the film. Package changes reopen the joint decision. Recheck affected pairings, including fresh screenings where comprehension may change.

Collect nine separate reports per film from non-authors before discussion. Ask each for a whole-film reaction at normal speed, timestamps and the most valuable improvement. Each column below corresponds to a numbered field in the generated draft.

| Field | 1 | 2 | 3 | Evidence |
|---|---|---|---|---|
| SCIENCE | Subject expert | Adversarial fact-checker | Independent verifier | Check sources, reasoning and every use of a claim, including diagrams, captions, description and packaging. Settle disputes with evidence. |
| CLARITY | Newcomer | Curious viewer | Educator | Give each only the same title, thumbnail and film in fresh context. Record retelling and a new example before revealing the brief. Check stakes, shared information, divisibility, a step toward π and limits. Investigate even one misconception. |
| CRAFT | Director | Art and animation director | Editing and sound specialist | Compare a moment with a reference serving the same purpose. Cite both timestamps. Check curiosity, payoff, originality, motion, continuity, mix and phone readability. |

Blindly compare finalists to their closest alternative and substantial revisions to the strongest prior cut. Hide authorship and chronology. Vary viewing order. Record three independent X/Y/tie votes with reasons before revealing identities. Investigate regressions. The producer explains the choice, especially any departure from the majority. Agent votes cannot predict audience results.

Keep hashes and initial concerns intact. Only the producer combines reports. Example syntax follows.

```text
SCIENCE_1=<reviewer ID> | FULL_AV | PASS | <evidence or private report>
CLARITY_2=<reviewer ID> | FULL_AV | CONCERN | <objection and location>
RECHECK_CLARITY_2=RESOLVED | <different independent reviewer ID> | <verified resolution>
```

Keep incomplete reports OPEN and track unresolved objections across versions. Record `SOURCE=work/...` for the editable project. Keep all three comparisons and summarize one as `COMPARE=QUANTA@00:01:00 CUT@00:02:08` with actual recorded times and rationale. Each dimension stays OPEN until assessed, BLOCKED for a material failure, PASS only after verification. Set VERDICT to NEEDS_REVISION, BLOCKED or READY accordingly.

## Handoff

Use aggregate decisions in the handoff. Verify all requested films and pairings. Reopen an editable project from backup with dependencies before setting `RECOVERY=VERIFIED`. Run `python3 pilot.py check FULL9 --decode` on the stable delivery. It checks files and records. Only independent review can assess the film. Keep everything private.
