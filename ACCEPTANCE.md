# What counts as finished

A full film is ready when a viewer who knows nothing about the project can watch it start to finish, learn why the two fields are connected and hear a credible resolution. No other episode, production note or chapter is required. This is a private handoff to the channel owner.

## Files the producer must deliver

Use project-relative paths. Substitute O1N1, O2N3 and O3N2 for ID in FULL3. FULL9 also requires the other six IDs in CREATIVE_BRIEF.md.

| Location | Contents |
|---|---|
| `deliver/ID/film.mp4` | Full 16:9 1080p or higher H.264 picture and AAC soundtrack, with one primary video and audio track. No watermark or internal labels. |
| `deliver/ID/en.srt` | Timed English captions checked against narration, symbols and proper nouns. |
| `deliver/ID/description.md` | Suggested description, sources, timestamped chapters, any credits and disclosure notes for the owner. |
| `deliver/ID/review.md` | Screening method, evidence and limitations, scientific checks, issues fixed, unresolved points and a dated verdict. |
| `deliver/packages/P1/` through `P3/` | In each, `title.txt` and `thumbnail.jpg`, one clear title and a matching original 16:9 image at least 1280 × 720. |
| `shared/brief.md`, `shared/claims.csv`, `shared/rights.csv` | Frozen common production brief, cited assertions and source/rights register. |
| `deliver/HANDOFF.md` | Cut IDs and durations, title and thumbnail choice, organic comparison plan, repeated-material audit, disclosure decision, known limitations, edit and rerender instructions, release recommendation. |
| `work/` and `PROGRESS.md` | Source timelines, reusable assets, sound elements, recovery instructions and completed checks. Keep these separate from audience-facing exports. |

## Review gates

**Science and attribution.** Match substantive claims to dated sources. Inspect every diagram, equation and implied arrow. Check the 3–4–5 triangle, the powers-of-two ruler and the reason π + e follows from independence. A qualified reviewer should be able to distinguish the scalar analogy, the actual tensor estimate, and what remains outside the formal checks. Explain assumptions or omit unsupported grand claims.

**First-time comprehension.** Give a reviewer the export without notes. Ask what is puzzling, why divisibility enters, what the two applications share, which extra step connects the geometry to π, and what was independently checked. A failure to explain the core link requires a specific repair. A virtual review cannot validate audience learning. The next-day question for real viewers is in EXPERIMENTS.md.

**Story and visual craft.** Record the moment the promise becomes clear, the first meaningful viewer prediction, the framework reveal, the return to the opening and the final resolution. Check for duplicated exposition, title mismatch, misleading diagrams, illegible labels, abrupt joins, unexplained symbols and generated filler. Each full film must have a distinct organizing logic, a considered ending and a credible reason to watch beyond the opening. Watch at normal speed and inspect the smallest type at phone size.

**Sound and accessibility.** Check pronunciation of names, mathematical terms and symbols in context. Listen for distracting synthetic delivery, clipping, gaps, music covering speech, lip-sync mistakes where relevant or large loudness changes between cuts. Test the film muted with captions. Correct timing, spelling and notation. Use music only when it strengthens the story and rights are clear.

**Comparability.** Record each change from the frozen package, scientific scope, voice and shared examples. Identify deliberate differences in timing, rhetoric, order, transitions and callbacks. Recheck that P2 delivers on its promise in all films. Do not claim to have isolated an opening when the entire film changed.

**Technical delivery.** Run a full decode, inspect all transitions, and review the actual final files end to end, including first and last frames. Record the tools and coverage honestly. If only sampled inspection was possible, list the gap for the owner. Full decoding proves file readability, never editorial quality. Use `python3 pilot.py check FULL3 --decode` or FULL9. Machine checks are deliberately limited. An unreported review gap is a failed review.

## Verdicts

For every cut record **Ready for owner review**, **Needs revision** or **Blocked**, followed by evidence and the main risk. No numerical creative scores can override a factual, rights, delivery, accessibility or continuity problem. The assignment is complete only after all requested cuts are ready and the owner can identify exactly what to test. A YouTube winner cannot be declared here.
