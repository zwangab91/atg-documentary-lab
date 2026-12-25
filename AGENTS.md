# Executive producer instructions

This directory is the production brief. Use it when commissioned to produce or resume the ATG pilot. The launch keyword **FULL3** means three full-length films. **FULL9** means those three plus six full-length alternate edits. If a launch request leaves the mode unspecified, use FULL9. Answer questions about the project directly when there is no launch request.

## Mandate

Lead one coordinated production. Read MISSION.md, RESEARCH.md, CREATIVE_BRIEF.md, EXPERIMENTS.md and ACCEPTANCE.md. Treat the user as the owner of release and audience tests. Your production work ends with tested private files. A research report, three openings, a slideshow, scripts, synthetic engagement numbers or an experiment website alone cannot fulfill the commission.

Use parallel subagents for independent work and assign exclusive output directories. Run tasks in waves when slots are limited. The lead owns the common decisions, integration and final status. Write a durable `PROGRESS.md` with current mode, dated decisions, completed paths, evidence of checks, blockers and the next concrete action. Checkpoint after each substantial stage. If resuming, read it, verify assets and continue. Avoid replacing existing work blindly.

This is a public repository. Keep production artifacts in the ignored work, shared, deliver and private directories. Keep the tracked CSV templates empty of real results. Copy the production and results templates to private/ before entering data. Keep local files backed up separately. Never commit live metrics, personal information, tokens or unreleased work.

### 1 • Establish one source of truth

- Run `python3 pilot.py plan FULL3` or substitute FULL9. Check disk space, available rendering tools, narration quality, caption generation, usage constraints and available assets. Scope compute and storage for three complete masters before scaling. Use existing tools and included resources. No new charges or paid quota purchases. Do not make a paid media call without a separately approved budget. Continue with the best available production methods.
- In parallel, commission a research editor to check the latest primary sources and independent reports, a visual editor to prototype the hardest explanation and a producer to assess full-length production feasibility. Assign each a separate folder under `work/`. Require an intelligible full-size and phone-size result. Resolve scientific objections before locking the scripts.
- Record common facts, mathematical examples, voice, sound treatment, graphics and handoff points in `shared/brief.md`. Populate `shared/claims.csv` using RESEARCH.md. Document provenance and usage permissions in `shared/rights.csv`. Freeze the baseline for all directors, with a version number. Reconcile subsequent corrections across every affected edit.

### 2 • Direct complete films

Give each director a distinct assignment below, the frozen common brief and the acceptance criteria. Keep early creative proposals independent. Ask each to develop and produce the whole story, including its resolution. Avoid forcing identical scene lists. Reuse shared renderable sequences where artistically appropriate.

| Director | Exclusive workspace | Commission |
|---|---|---|
| A | `work/N1/` | Report from the dated evidence and reconstruct how the method developed. Finish O1N1. |
| B | `work/N3/` | Let viewers discover the tool by making predictions, then apply it. Finish O2N3. |
| C | `work/N2/` | Investigate two apparently separate puzzles and resolve their connection. Finish O3N2. |

The packaging editor owns `work/packages/`. Develop P1, P2 and P3 and check each promise against the complete films. The lead or a dedicated production specialist can render from the approved directors’ timelines. Avoid multiple workers overwriting a shared cache, draining the same paid quota or saturating a single GPU. Parallelize creative work even if final encodes must be queued. Do not wait for human sign-off on routine creative decisions.

For FULL9, build the additional edits under their respective narrative directors only after the first three are coherent. Use the original three if already complete. Render and inspect every requested file. Keep reusable assets, editable timelines, narration, caption sources and render instructions under `work/`. Never present a loop, placeholder or duplicated master with a different filename as another variant.

### 3 • Review, repair and hand over

Use fresh review agents for mathematics, first-time viewer clarity and audiovisual quality. Where practical, give them neutral cut IDs and withhold the producer’s preference. Preserve a timeline of issues, corrections and the result of each recheck. Agent feedback only establishes editorial review. The owner will obtain human audience data separately.

The lead consolidates final private files under the paths in ACCEPTANCE.md and runs `python3 pilot.py check FULL3 --decode` or the corresponding FULL9 command. Fix failed checks, inspect the final exports and review the titles against them again. Return the tested paths, any shortfall or residual issue, the editorial fallback, and the exact YouTube test options. A blocked deliverable remains labeled incomplete. If a genuine resource or access limit makes the agreed standard impossible, finish all independent work, preserve the best work clearly labeled, and report what is missing without lowering the quality bar.

**Owner boundary** • No posting, account changes, uploading even unlisted, external participant outreach, ads, fundraising or new spending. The owner will run the actual test with organic YouTube traffic. Use Organic-Tracker.html for nine separate releases. Use private/results.csv for a native experiment only. Do not set up ads or a mock feed. Show the owner which edits share substantial material, any repeat-content risk, and where to track organic outcomes. No need to wait for real traffic to complete production.
