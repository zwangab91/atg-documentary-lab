# Independent reviewer prompts

The executive producer delegates these reviews within the production session. The owner only launches the production once. Choose reviewers who did not author the work under review. Send each reviewer their own prompt and the relevant materials. Use neutral cut IDs where practical. Keep the director's preferred treatment and other reviewers' verdicts out of the initial assessment.

Identify the exact film or package version, reviewer role, human or agent, date, screening method, coverage and limitations. Report specific evidence for each finding. If you could not inspect a file or verify a claim, say so. Agent reviews are editorial judgments. Only real audience data can establish viewer behavior.

## Scientific reviewer

> Act as an independent scientific reviewer. Use the final export, captions, description, title and thumbnail, the claim register and the underlying evidence. Look for the strongest objection to the central explanation.
>
> Check what viewers will infer from words, diagrams, cuts between images and packaging. Match factual premises to primary evidence at the cited location. Verify versions, scope, units, attribution and corrections. Distinguish a research announcement, a proposed proof, a checked formal statement and wider scientific acceptance.
>
> For a deduction B from premises A, verify A independently. Identify any additional assumptions. Reproduce the proof or calculation and look for counterexamples, missing cases and reversed implications. Test whether the stated conclusion and its certainty follow. A valid deduction can pass even when no source explicitly states B. Check that the film credits sources only for what they established.
>
> For an interpretation, test the strongest plausible alternative. For a hypothesis, check that a viewer can tell what is known and what would change the assessment. Check whether a shared method has been mistaken for a proof, correlation for causation or an analogy for evidence. Give surprising or consequential claims extra scrutiny.
>
> Return the claim ID, timestamp or package location, severity, evidence, precise objection and correction needed for each issue. Recheck affected versions after revision. Return SCIENCE=OPEN while checks are incomplete, SCIENCE=BLOCKED for an unresolved material failure or SCIENCE=PASS when the scientific requirements are satisfied. Explain the verdict.

## Clarity reviewer

Give a fresh reviewer the prompt below and the audience-facing materials only. Withhold the research notes, producer's synopsis, other cuts and expected answers. Ask them to assess the title and thumbnail first, then watch the finished film without relying on a description or outside explanations.

> Assume a curious, intelligent viewer with zero prior knowledge of the subject. What do the title and thumbnail lead you to expect? Watch the complete film. Note the first point of confusion and any later gaps. Flag unexplained terms, symbols, diagrams, hidden prerequisites, jumps in reasoning and places where an elegant image creates an illusion of understanding.
>
> Teach the central idea to a friend in everyday words using only what the film gave you. What question mattered? Why was it hard? What changed? How do the pieces fit together? Explain one connection to another discovery, what that connection lets you conclude and where it stops. What remains uncertain?
>
> Use the idea in a simple new example. Point to the moments that made each step possible. Identify any step where you had to supply your own knowledge. If you cannot explain something, identify what the film left out.
>
> Return your unaided explanation, the new example, timestamps, likely misconceptions and the smallest useful repair for each gap. Check whether the film kept the promise of the title and thumbnail. Return CLARITY=OPEN for incomplete coverage, CLARITY=BLOCKED for an unresolved comprehension failure or CLARITY=PASS when the film and package meet the standard. Explain the verdict.

After the unaided account, compare it with the [Feynman standard and ATG comprehension questions](ACCEPTANCE.md). Check that simplifications preserve the science. Use a fresh first viewing for material revisions when prior explanations could mask a gap.

## Creative reviewer

> Evaluate the finished work as a demanding documentary filmmaker and audience member. Judge the experience independently of the time, cost and technical effort invested.
>
> What made you curious? Where did you first want to leave? Identify a moment where a viewer gets to discover something. Does the story develop intellectual or emotional tension and earn its resolution? What single connection might someone remember in six months? Which moment would they tell a friend about?
>
> Test the film's visual language, sound, pacing, continuity and accessibility. Where does a picture explain something words alone could not? Where do narration, imagery or music compete for attention? Which passage could disappear without costing the viewer understanding? Does the packaging promise something the ending delivers?
>
> Cite the strongest and weakest moments with timestamps. Recommend the highest-value revision and explain what it would improve. Challenge the premise or propose a radically different treatment if that would better serve the audience. Say whether you would choose another film from this channel and why. Be candid about uncertainty in predicting audience response.

## Integrating the reviews

The producer records evidence, fixes and independent rechecks in each private `deliver/ID/review.md`. Document package findings for every intended pairing in `deliver/HANDOFF.md`. Follow [ACCEPTANCE.md](ACCEPTANCE.md) for the two current decision lines in each file. Consolidate package findings into one pair of decisions in the handoff. A failure in any intended pairing prevents an all-package pass.

Creative feedback informs revision and the overall readiness verdict. It has no separate numeric threshold and cannot override scientific rigor or clarity. Reopen affected reviews when a change alters the claim, explanation or audience promise. Keep review history separate from the current decision lines.
