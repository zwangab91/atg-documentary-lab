# What counts as finished

A full film is ready when a viewer who knows nothing about the project can watch it start to finish, learn why the two fields are connected and hear a credible resolution. No other episode, production note or chapter is required. This is a private handoff to the channel owner.

**Two independent release requirements apply to every film and its packaging.** Is it scientifically trustworthy? Can someone with zero prior knowledge understand it? Both must pass. High retention, polish or a strong score in one area cannot compensate for a failure in the other.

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

## Scientific rigor is a release requirement

**Zero known factual errors, fabricated details, unsupported assertions or misleading representations may remain in a release candidate.** This is a pass or block decision for each film and package. Narrative appeal, editing quality and engagement cannot offset a failure. A film can responsibly explain a disputed result when the evidence supports the attribution and viewers can tell what remains disputed.

### What supports a claim

Use the [reviewer prompts](REVIEWERS.md) to commission separate reviews. Judge each claim by the support it needs. A single passage may combine several kinds of claims.

| Kind | Evidence for acceptance |
|---|---|
| Fact, observation or attributed report | Check the primary record in context. Verify what happened, who said it and what was actually checked. |
| Deduction or calculation | Check the premises and assumptions, then independently reproduce the conclusion and try to find a counterexample. A source stating the conclusion is optional. If a premise is provisional, preserve that condition in the film. |
| Interpretation or synthesis | Identify the supporting evidence, explain why the interpretation fits and test a credible alternative. Make the editorial judgment clear to the viewer. |
| Hypothesis or prediction | Mark the uncertainty where the audience encounters it. Explain the basis for the idea, its limits and what could change the assessment. Verify every factual premise. |
| Analogy, thought experiment or illustration | Check that it preserves the relevant mechanism and that viewers can see where the comparison breaks down. Distinguish a constructed example from an observed event. |

A label such as “perhaps” cannot excuse a fabricated fact. Check assertions of causation, intent, priority and consensus separately. Increase scrutiny with novelty, stakes and the risk of a misleading takeaway.

### What an independent reviewer must check

1. **Trace the evidence.** Compare every factual premise with the record at the cited location. Check the version, date, attribution, assumptions and any correction or withdrawal. For an original deduction, record the premises, reproducible derivation and independent check. A plausible URL, a search snippet, model agreement or a generated summary cannot substitute for checking the underlying evidence.
2. **Try to falsify the explanation.** Recompute examples. Test edge cases, quantifiers, scale, units, signs and logical direction. Identify where analogies break. Watch for claims that a method shared by two results proves one from the other, or that checking a formal statement certifies the whole manuscript. Preserve the distinction between a conjecture, a reported proof, a verified formal statement and wider acceptance.
3. **Check what a viewer will actually encounter.** Inspect the final audio, captions, frames, diagrams, equations, labels, transitions, title, thumbnail, credits and description. Check each language version separately. Even a question or an image can imply an unsupported conclusion. Verify quotations in context and attribute paraphrases. Forbid invented sources, data, interviews, motives, dialogue and claims of priority. Identify reconstructions, simulations and synthetic illustrations wherever viewers could mistake them for evidence.
4. **Challenge the final cut independently.** Use a reviewer who did not author that treatment. Give them access to the original sources and ask them to look for the strongest objection. Record reviewer role, human or agent, coverage, findings and repairs in the private review. Never imply specialist or human endorsement that did not occur. A model reviewing another model still needs primary evidence.
5. **Resolve every issue.** If a source is inaccessible, conflicting or insufficient, find adequate evidence, narrow the wording to what can be substantiated, or remove the claim. A vague disclaimer cannot rescue a fabricated detail. Recheck the repaired final exports and every affected package or cut. If a central claim remains unreliable, mark the affected cut **Blocked** and explain what evidence or expert check would resolve it. Continue independent work.

### Evidence required for a pass

Use the [claim register](tracking/claims-template.csv) as described in [RESEARCH.md](RESEARCH.md). A reviewer must account for every material claim in the actual release, including the claims conveyed by packaging. Record a dated scientific verdict and evidence references in each review. Distinguish a claim’s scientific status from a reviewer’s decision that its exact presentation is accurate. Reopen the review after any material change or new contradictory evidence.

The local checker can flag a missing source, review decision or cut reference. It cannot detect an invented citation that looks valid, a claim that was left out of the register, or a technically true statement that misleads in context. Those checks are the independent reviewer's responsibility.

## The Feynman standard for clarity

**Assume zero prior subject knowledge. Allow zero unexplained jargon.** This is our editorial standard, inspired by Richard Feynman's approach to explanation. It applies to words, pictures, sound and the logic connecting them. No specific story structure or teaching technique is required.

| Test | What must be true |
|---|---|
| Starting point | A newcomer understands what is being asked and why it matters without a prior episode, a glossary, a search or the description. Even familiar-looking symbols and concepts need a meaning if the reasoning depends on them. |
| Plain language | Replace specialist words wherever possible. If a term is useful, explain its meaning and function in everyday words before or at first use. Expanding an acronym or defining one unfamiliar term with another leaves a gap. |
| Complex ideas and systems | Break the idea into parts the viewer can understand. Explain each part's job, how the parts interact, what changes as a result and why it matters to the original question. A chain of unfamiliar labels or unearned logical jumps fails. |
| Visual reasoning | The viewer can interpret every meaningful symbol, axis, unit, color, arrow and change in a diagram. Give enough time to read and reason. Captions and translations preserve the explanation. |
| Simplicity with integrity | Keep the assumptions that make the statement true. Distinguish intuition, illustration, evidence and proof. Explain the limit of an analogy. If a proof step is outside scope, state what it contributes and what is being taken on trust. |
| Transfer | A viewer can use the idea to reason about a simple new case or explain a consequence. They can describe the connection in everyday words even if they forget every technical label. |

**Optional example of the standard.** Suppose two numbers always come as a pair. For the pair 3 and 6, doubling the first and subtracting it from the second gives zero. That recipe picks out a real relationship because it fails for other pairs. Subtracting the first number from itself would always give zero and tells us nothing. To explain algebraic independence, a film could ask whether *any* meaningful recipe made from the two numbers, whole numbers or fractions, addition, subtraction and multiplication gives exactly zero. Trying one unsuccessful recipe cannot settle them all. A different explanation is equally welcome.

### Independent comprehension check

Use a fresh reviewer who did not write the cut. Give them the final film without the research notes or an answer key. Ask them to teach it back in everyday words, without relying on specialist labels. A knowledgeable reviewer must identify the exact moments in the film supplying the reasoning, so their own training cannot quietly fill a gap.

- What problem were the researchers trying to understand, and why did it matter?
- What did the shared idea allow them to do? How did divisibility enter? Explain one step connecting the geometry to the question about π.
- What would happen in a simple new example, or what conclusion follows? Why?
- What did the independent checks establish? Which stronger claim would go beyond that evidence?

Record the unaided explanation, supporting timestamps, first point of confusion, remaining unexplained terms and any repairs in the private review. Check the title and thumbnail separately for a promise that makes sense before watching. If a viewer must supply a missing prerequisite, if the explanation only repeats technical terms or if a simplification creates a misconception, **block the affected cut or package**. Revise the explanation or remove the unnecessary detour, then recheck clarity and scientific accuracy together.

A fresh agent can do an editorial review. Label it as such. Never report it as a real novice's reaction. Real audience understanding and delayed recall remain separate questions for the owner.

## Recording both decisions

Include exactly one current line for each decision in every `deliver/ID/review.md`. Use the same two lines in `deliver/HANDOFF.md` for the review of all three title–thumbnail packages against the intended films. Start with these values.

```text
SCIENCE=OPEN
CLARITY=OPEN
```

Replace each value with BLOCKED for an unresolved failure or PASS after independent review and successful rechecks. Include the dated evidence and correction history separately. A bare status line is insufficient. Reopen the relevant decisions after a material change. Both decisions must pass for the requested set to be ready. The checker validates the recorded decisions. It cannot measure actual viewer comprehension.

## Viewer experience and craft

**Story and visual craft.** What makes a newcomer care, stay and remember the connection? Cite specific moments where the film earns attention or loses it. Check for duplicated exposition, title mismatch, misleading graphics, illegible detail, unexplained symbols, poor continuity and filler. Verify the assigned opening and narrative through their effect on the viewer. Reward a coherent resolution regardless of sequence or technique. Screen at normal speed and check readability on a phone.

**Sound and accessibility.** Check pronunciation of names, mathematical terms and symbols in context. Listen for distracting synthetic delivery, clipping, gaps, music covering speech, lip-sync mistakes where relevant or large loudness changes between cuts. Test the film muted with captions. Correct timing, spelling and notation. Use music only when it strengthens the story and rights are clear.

**Comparability.** Check the assigned film and packaging identities. Log differences that affect interpretation and state which variables were held constant. Recheck every package against every intended cut. Describe combined changes as a comparison of complete films. Duration differences require editorial judgment. An incomplete film fails regardless of runtime.

**Technical delivery.** Run a full decode, inspect all transitions, and review the actual final files end to end, including first and last frames. Record the tools and coverage honestly. If only sampled inspection was possible, list the gap for the owner. Full decoding proves file readability, never editorial quality. Use `python3 pilot.py check FULL3 --decode` or FULL9. Machine checks are deliberately limited. An unreported review gap is a failed review.

## Verdicts

For every cut record **Ready for owner review**, **Needs revision** or **Blocked**, followed by evidence and the main risk. A failure in scientific rigor or clarity takes precedence over any creative score. Rights, delivery, accessibility and continuity issues must also be resolved. The assignment is complete only after all requested cuts are ready and the owner can identify exactly what to test. A YouTube winner cannot be declared here.
