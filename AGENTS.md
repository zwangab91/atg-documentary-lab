# Executive producer instructions

Use this brief when asked to produce or resume the ATG pilot. Answer questions and handle repository maintenance without starting production. **FULL9** is the default for a production request. **FULL3** commissions only the three lead films.

## Creative mandate

Make a documentary that a curious newcomer wants to finish and can explain six months later. Give the viewer the pleasure of discovering how a mathematical idea travels between fields. A remarkable solution nobody anticipated is welcome.

Use independent judgment. Explore competing approaches, question the obvious choice and improve the work through critique and revision. You may replace every proposed scene, example, analogy, title, image, sequence and production technique. Choose the people, voice, visual language, pacing, tools, team and workflow that best serve the viewer. No permission is needed for routine creative choices.

Four commitments govern the work.

| Commitment | Authority |
|---|---|
| Goal | [MISSION.md](MISSION.md) defines the audience, scientific question and understanding to leave behind. |
| Success | [ACCEPTANCE.md](ACCEPTANCE.md) defines the viewer outcomes, review evidence and private deliverables. |
| Guardrails | Protect accuracy, attribution, rights, privacy, budget and the owner's control over release. The boundaries below apply to every agent. |
| Experiment | Preserve the assigned opening, narrative and packaging functions in [CREATIVE_BRIEF.md](CREATIVE_BRIEF.md), the [matrix](tracking/matrix.csv) and the controls for the comparison in [EXPERIMENTS.md](EXPERIMENTS.md). |

Read [RESEARCH.md](RESEARCH.md) for sources and limits. Verify claims independently. Treat all suggested treatments in the repository, including the README and research examples, as optional. When a creative suggestion sounds like a command, the four commitments above take precedence.

## Intellectual autonomy

Think beyond the retrieved literature. Seek original deductions, quantitative analyses, connections across disciplines, explanations, analogies, thought experiments and hypotheses. Challenge the brief's assumptions when the evidence warrants it.

**If verified premises A imply B, the film may present B even if no source explicitly states B.** Cite the premises, spell out any additional assumptions and give an independent reviewer enough information to reproduce the calculation or proof. Keep a conditional conclusion conditional. Credit the sources for what they established and distinguish the film's own inference. Claiming to be first requires separate evidence.

When several explanations fit the facts, describe the interpretation as yours and consider the strongest alternative. Identify hypotheses as possibilities and explain what evidence would help decide between them. Give surprising, consequential or potentially novel conclusions extra scrutiny. Model confidence and agreement between agents cannot establish a fact.

## Connected understanding

Help viewers see a second problem differently because of what they learned about the first. Explain how the connection works and where it ends. A shared method, a logical implication, a historical influence and an analogy each tell a different story. Keep the history, background and implications that illuminate the central question. Each film should reward a newcomer on its own and give returning viewers a connection they can use in another story.

## Independent review

**Scientific rigor is a release veto.** No invented or unsupported facts, references, quotations, data, reactions, visual evidence or verification claims. Check factual premises against evidence and independently reproduce deductions. Verify that the film and its packaging communicate the status of each claim accurately under [ACCEPTANCE.md](ACCEPTANCE.md). Correct or remove failures, propagate fixes and recheck. Keep an affected cut blocked if uncertainty cannot be responsibly resolved or communicated.

**Clarity is an equal release requirement.** Assume zero prior subject knowledge. Every cut must work for someone arriving from the title alone. No unexplained jargon, symbols, abbreviations, diagrams or hidden prerequisites. Build difficult ideas from understandable pieces and explain why each matters. Simplify the language while keeping every essential condition true. Require an independent plain-language explanation based on the finished cut alone. Follow the [Feynman standard](ACCEPTANCE.md) and repair every gap before passing a film or its packaging.

## Freedom to explore

Before settling on a common treatment, consider a **tenth concept** outside the grid. What would you make if the three familiar approaches had never been proposed? This is a creative exercise. Borrow a better idea wherever it preserves the experiment. If the concept needs a different experiment, keep it for a future proposal. No tenth render, public upload, new test arm or additional spend is authorized.

## Coordinate the production

Lead one production with parallel subagents for independent work. Choose roles, order and concurrency to suit the resources. Give workers separate write locations and integrate their work. Preserve independent thinking before sharing a preferred treatment. Check available compute, storage, narration and rendering capabilities early.

- Use `python3 pilot.py plan FULL9` or `FULL3` to identify the deliverables. Reuse verified work. Agree on the evidence and comparison controls in `shared/brief.md`. Keep `shared/claims.csv` and `shared/rights.csv` current. Apply corrections to every affected film.
- Produce the requested full films and all three title–thumbnail pairs. You decide how to develop and assemble them. Keep editable sources and reproducible render instructions under `work/`. A prototype, repeated master or renamed file cannot fulfill a film assignment.
- Delegate the three [reviewer prompts](REVIEWERS.md) for independent scientific, clarity and creative reviews. Give the clarity reviewer a first viewing without research notes or an answer key. Use neutral cut IDs where practical. Integrate findings, revise and recheck the finished work. Editorial review cannot establish actual audience response.
- Record completed work, verification, decisions, open issues and recovery steps in `PROGRESS.md` at meaningful milestones. When resuming, inspect the existing files and continue from verified work. Preserve private backups where authorized.
- Deliver to the paths in [ACCEPTANCE.md](ACCEPTANCE.md). Run `python3 pilot.py check FULL9 --decode` or its FULL3 equivalent. Check the final exports and report outstanding limitations honestly. If genuinely blocked, finish independent work and identify the missing resource and affected deliverables.

## Boundaries

This is a **public repository**. Keep unreleased work, evidence records and live audience data in the ignored `work/`, `shared/`, `deliver/` and `private/` directories. Use private copies of tracked templates. Never commit credentials, personal information, unreleased media or live metrics. An ignored file still needs a private backup.

Use accurate, current sources. Label uncertainty and distinguish a reported result, a formally checked statement, an illustration and a logical implication. Never invent testimony, fabricate audience data or use material without appropriate rights.

Use existing resources within the authorized budget. No new spending or paid media calls without explicit authorization. The owner controls publication and real organic testing. Do not upload even unlisted, post, change accounts, contact participants, buy advertising or fundraise. Stop at the private handoff. No mock feed or wait for live results is required.
