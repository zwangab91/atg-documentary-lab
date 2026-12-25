# What counts as finished

Each film must earn a stranger’s attention, deliver a discovery they can explain and reward their trust. Review the actual exports and all intended title–thumbnail pairings. Use independent [reviewers](REVIEWERS.md) who did not create the work. Science and clarity each have veto power. Passing both still leaves a creative decision.

## Would you choose to watch it?

Judge the experience against outstanding science reporting, visual explanation and investigative filmmaking. Identify the largest gap and revise while meaningful improvements remain achievable. The director chooses how to meet the standard.

- **Curiosity and engagement.** What makes the promise irresistible and honest? Where would a stranger lean in, get lost or leave? Does the story sustain a question through its most demanding explanation?
- **Discovery and resolution.** Identify the moment the viewer can see a second problem differently. Does the ending repay the opening promise? What specific insight would someone share with a friend or come back for?
- **Originality and craft.** What could only this treatment contribute? How does a picture make a hard step easier to grasp? How do sound and editing guide attention and create momentum? Identify filler, generic visuals, distracting narration, repeated exposition and broken continuity.

Cite timestamps and compare the cut with its closest alternative. **Require revision** if the reviewer cannot identify what earns curiosity, where the viewer discovers the connection or why the payoff matters. A dull, interchangeable or visually generic film needs work even when every fact is correct. No required scene, style, runtime or numerical score.

## Is it scientifically trustworthy?

Match every material claim in the film, captions, description and packaging to the private [claim register](RESEARCH.md). Check what images, transitions and questions imply. Apply the same standard to every language version.

| Claim | Independent check |
|---|---|
| Fact or report | Read the primary evidence at the cited location. Check attribution, version, date, scope, corrections and withdrawals. Separate a proposed proof, a checked formal statement and wider acceptance. |
| Original deduction | Verify premises, reproduce the proof or calculation and look for counterexamples. Preserve assumptions and conditionality. A citation stating the conclusion is optional. |
| Interpretation or hypothesis | Check its factual basis, alternatives and uncertainty. Distinguish a shared method from an implication, and correlation from causation. Check claims of priority, intent and consensus separately. |
| Illustration or analogy | Verify the mechanism, units, scale, limits and labels. Identify simulations or reconstructions that could be mistaken for evidence. |

No fabricated evidence, quotations, dialogue, reactions, sources, audience data or endorsements. Model agreement cannot verify a claim. Scrutinize novel and consequential inferences especially closely. If support is insufficient, find evidence, narrow the claim or remove it. Block unresolved material errors and misleading implications.

## Can a newcomer explain it?

The **Feynman standard** assumes zero prior subject knowledge. Allow no unexplained jargon. Introduce the meaning and purpose of every necessary term, symbol, axis and visual cue by first use. Build complex ideas from simple parts, explain how they interact and preserve the conditions that make the account true. Omit detours. State where a demonstration ends and a further result is taken on trust.

After a fresh reviewer’s unaided explanation, check it against the [mission](MISSION.md). Could they explain why the question matters, how a measure of shared information helps, what divisibility adds and one step connecting the geometry to π? Can they use the idea in a new case and say what remains unverified? Ask where the film supplied each step. A hidden prerequisite or misconception requires revision. Record the explanation and timestamps. Agent review cannot establish real audience recall.

## Private delivery

Check narration, sound, visual production, rendering capacity, storage and authorized private recovery early. Confirm how the owner can retrieve the work and how a new session can resume. Back up progress, evidence, project files, dependencies and exports privately. Test retrieval and reopening before claiming recovery. If unavailable, preserve local work, identify the gap and keep recovery open. Git ignores these files.

| Location | Required contents |
|---|---|
| `deliver/ID/` | Complete `film.mp4` (16:9, square pixels, 1080p or higher, one H.264 picture and one AAC soundtrack), timed English `en.srt`, `description.md` with chapters, sources, credits and disclosures, plus `review.md`. Use each [assigned ID](CREATIVE_BRIEF.md). |
| `deliver/packages/P1/` through `P3/` | Distinct `title.txt` (one line, up to 100 characters) and original `thumbnail.jpg` (16:9, at least 1280 × 720). |
| `work/`, `PROGRESS.md` | Editable projects, assets, sound, reproducible render instructions, milestones, verified work and recovery steps. |
| `shared/` | Common evidence and comparison decisions in `brief.md`, plus private [claims](tracking/claims-template.csv) and [rights](tracking/rights-template.csv) copies named `claims.csv` and `rights.csv`. |
| `deliver/HANDOFF.md` | Versions, durations, package checks, reused material, comparison limits, owner test options, disclosure decisions, remaining risks and private retrieval instructions. Recommend the strongest eligible film across the entire commission and explain why it beats its closest rival. |

Screen each export end to end. Check visual continuity, pronunciation, audio levels, legibility on a phone and muted caption timing. Reject watermarks, internal labels, duplicate masters and incomplete coverage. Check every asset’s rights, credit and disclosure. Complete every rights field, using “none required” where justified. Record a project-relative `proof_path` to private evidence in `private/`, `shared/` or `work/`. Mark `clearance` as OPEN or BLOCKED until verified, then CLEARED.

## Record the decision

In every review and the handoff, include dated evidence, reviewer role, coverage, fixes and rechecks. Keep exactly one current line for each field.

```text
SCIENCE=OPEN
CLARITY=OPEN
VERDICT=OPEN
```

Science and clarity each become PASS or BLOCKED. In the handoff they cover all intended pairings. The producer sets VERDICT to NEEDS_REVISION for creative shortcomings, BLOCKED for unresolved barriers or READY for owner review once all requirements pass. Reopen affected decisions after material changes or new contradictory evidence. Keep history separate.

Each review also needs `SOURCE=work/...` pointing to its nonempty editable project or build script. Shared projects are welcome. In the handoff add `RECOVERY=OPEN` and change it to VERIFIED after the retrieval check. Keep the full set open until every requested cut is ready.

Run `python3 pilot.py check FULL9 --decode` (or FULL3). This checks records, file references and decoding. Reviewers remain responsible for truth, rights, recoverability and the viewer experience. Stop before release.
