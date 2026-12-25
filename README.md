# ATG Documentary Lab

**What could the cost of multiplying matrices possibly have to do with π?**

This English-language YouTube pilot explores arithmetic tensor geometry (ATG). The ambition is a film a newcomer would finish, share and remember six months later. Can someone who arrived for the news explain the connection between two discoveries to a friend?

**25 December 2026** · Production brief ready. No films rendered, uploads made, audience tests run or winners declared. Production ends at private handoff.

## Where to start

### Persistent Mode starting prompt

Start one [Persistent Mode](https://learn.chatgpt.com/docs/long-running-work) session in the cloud environment with the latest `main` checkout. The producer delegates to [parallel subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents). No attachments or separate sessions are needed.

```text
Read AGENTS.md and execute FULL9 as executive producer.

Exercise full creative and intellectual autonomy.
Coordinate parallel subagents and relentlessly pursue excellence.

Resume from verified work where available.
Deliver privately.

Create something extraordinary.
```

**FULL9** commissions nine complete films and three title–thumbnail pairs. Three openings cross three narrative approaches. All films have equal standing. A, B and C label optional comparison arms. Use **FULL3** only to commission those three instead. Verified work can carry forward into FULL9.

| Role | What to read |
|---|---|
| Executive producer | [Mandate and boundaries](AGENTS.md). Read the [enduring mission](MISSION.md) first, then the [ATG commission](CREATIVE_BRIEF.md) and [quality standards](ACCEPTANCE.md). |
| Director | [Channel philosophy](MISSION.md) and [ATG story and assignments](CREATIVE_BRIEF.md). Challenge our framing and choose your own approach. |
| Research team | [Research foundation](RESEARCH.md), including source limits and a worked example of original deduction |
| Producer assigning independent reviews | [Nine reviewer perspectives](REVIEWERS.md) and [decision rules](ACCEPTANCE.md). Protect first-time viewers from spoilers. |
| Production team | [Private setup, recovery, delivery and checks](DELIVERY.md) |
| Owner after handoff | [Possible pairings](tracking/matrix.csv) and [organic audience experiments](EXPERIMENTS.md) |

## Why this project exists

Our [editorial mission](MISSION.md) spans all four channels. Use a timely discovery to draw viewers in and a memorable connection to deepen their understanding over time. In each film, distinguish a shared method, a logical implication, a historical influence and an analogy.

A cluster of discoveries can support a single extraordinary film. This pilot puts the shared framework at the center of every treatment. A side story deserves its own episode when it can reward someone who never saw the original.

The broader plan explored 156 candidate briefs across 24 viewing paths. Science comes first. These commercial ideas remain hypotheses.

| Channel | A question a newcomer might ask | What the film connects | Commercial idea to test |
|---|---|---|---|
| AI economics | If I spend a dollar on AI, who keeps it? | Customer price, inference cost, chip suppliers, electricity and financing. Separate measured costs from estimates. | A sourced cost model readers can update |
| AI for science | How did a geometric idea connect computation with π? | A discovery, its mathematical intuition, independent checks and uses in another field | Reader-supported explainers and annotated diagrams |
| Entrepreneurship in the age of AI | Will anyone pay before the product exists? | A customer problem, a manual service, automation, margins and the second purchase | Practical operating guides based on observed experiments |
| Content creation in the age of AI | How did the same letter end up back in the wrong hand after a cut? | A failed scene, continuity, a repair and the cost of getting a usable result | Production tools and templates demonstrated on real work |

## The pilot in one picture

The [research chronology](https://github.com/openai/math/blob/main/history.md) traces how a geometry for tensors developed into tools for arithmetic. The matrix multiplication result and the results about π are separate applications. This map illustrates the reported connections. The [research notes](RESEARCH.md) explain what was checked and what still needs verification.

```mermaid
flowchart TD
    G["Euclidean tensor geometry"] -->|prices shared information| M["Bounds for matrix multiplication"]
    G -->|adds arithmetic constraints| A["Arithmetic tensor geometry"]
    A -->|compares local measures| L["Bounds across different measures of size"]
    L -->|helps constrain| P["Relations among integrals"]
    P -->|used in| S["Schanuel's conjecture"]
    S -->|implies| E["Algebraic independence of e and π"]
    A -->|different arithmetic construction| B["The abc problem"]
```

The director can replace every suggested device, from the triangle to the two rulers. The audience should come away understanding how the framework connects the problems and where the explanation stops. Original deductions are welcome when an independent reviewer can verify the premises and reproduce the reasoning.

## The storytelling references

**Pre-production.** The executive producer must **watch and analyze all 11 films end to end with picture and sound** once across the production. Research and explore approaches in parallel. Complete the study before committing to the story or visual direction of any cut. Study how Quanta connects discoveries and how 3Blue1Brown makes reasoning visible. The questions below are invitations. Every technique is optional.

| ID | Film | Question to investigate |
|---|---|---|
| QUANTA | Quanta · [The Biggest Project in Modern Mathematics](https://www.youtube.com/watch?v=_bJeKUosqoY) | How can a viewer see why mathematicians in two fields need the same idea? |
| QUANTA_RIEMANN | Quanta · [The Riemann Hypothesis, Explained](https://www.youtube.com/watch?v=zlm1aajH6gY) | How does a question about primes give a newcomer a reason to care about the zeros of a function? |
| QUANTA_2026 | Quanta · [The Year Mathematics Changed Forever](https://www.youtube.com/watch?v=PFJg8_-cTds) | What question carries the viewer from one news event to the next? Which details earn the time they take? |
| QUANTA_KAKEYA | Quanta · [A Once-in-a-Century Proof: The Kakeya Conjecture](https://www.youtube.com/watch?v=5J3tYU_-IZI) | How far can the image of a turning needle take us toward a problem about waves? Where does the explanation need something new? |
| QUANTA_MATRIX | Quanta · [How AI Discovered a Faster Matrix Multiplication Algorithm](https://www.youtube.com/watch?v=fDAPJ7rvcUw) | What can a viewer count for themselves? Can they tell which cost went down and what that says about speed? |
| 3B1B_RIEMANN | 3Blue1Brown · [But what is the Riemann hypothesis?](https://www.youtube.com/watch?v=sD0NjbwqlYw) | What can a viewer predict from the moving picture of the zeta function? Where does the visual intuition stop? |
| 3B1B_SPIRALS | 3Blue1Brown · [Why do prime numbers make these spirals?](https://www.youtube.com/watch?v=EK32jo7i5LQ) | When does a striking pattern become a question the viewer knows how to investigate? |
| 3B1B_HAMMING | 3Blue1Brown · [But what are Hamming codes? The origin of error correction](https://www.youtube.com/watch?v=X8jsijhllIA) | How can the viewer discover a way to locate an error before learning the name of the method? |
| 3B1B_NETWORK | 3Blue1Brown · [But what is a neural network?](https://www.youtube.com/watch?v=aircAruvnKk) | When the view expands from one neuron to an entire network, what keeps the small example understandable? |
| 3B1B_TRANSFORMERS | 3Blue1Brown · [Transformers, the tech behind LLMs](https://www.youtube.com/watch?v=wjZofJX0v4M) | How do motion and visual continuity help us follow a word as its representation changes? |
| 3B1B_BITCOIN | 3Blue1Brown · [But how does bitcoin actually work?](https://www.youtube.com/watch?v=bBC-nXj3Ng4) | How does a problem with the simplest version of a system motivate the next design choice? |

**A useful comparison.** Both creators tackle the Riemann hypothesis. When could a newcomer first explain the question in their own words in each film? What made that possible?

In the private copy of the [viewing template](tracking/references-template.csv), record the actual source, viewer, coverage and at least one revealing moment per film. Use space-separated HH:MM:SS positions. Describe what was visible and audible, why it worked and what you might adapt or deliberately change.

Use `FULL_AV` only after complete audiovisual viewing. Disclose partial access. Transcripts, summaries, stills and metadata alone never qualify. Try an authorized copy of the same film first. If unavailable, choose a comparable film by the same creator outside the current study. Keep the ID, update `source` and record the original link, limitation and reason in `substitution`. If coverage remains incomplete, report the gap, keep creative choices provisional and continue research and experiments. Never invent observations or timestamps.

**Creative development and production.** Before settling on a treatment, share relevant moments and their effects with each creative subagent. For example, a writer might study how a question builds suspense. An animator might examine how a shape stays recognizable through a transformation. An editor might notice how a pause lets viewers predict the next step. Revisit sequences when useful and adapt the principles in original work. Script reviews, storyboards and animatics are optional ways to test ideas early.

**Final evaluation.** Each film gets nine [independent full-film reviews](REVIEWERS.md), three each for science, clarity and cinematic craft. That means 81 screenings per FULL9 round or 27 for FULL3. Run in waves as needed. Each craft reviewer compares the film directly with reference sequences. Keep all reference material out of the three unaided clarity screenings.

Collect every report before discussing results. Use evidence for scientific disputes, demonstrated comprehension for clarity and blind comparisons for artistic choices. Compare significant revisions with the strongest earlier cut. Resolve material objections and recheck. Editorial preferences and actual [audience results](EXPERIMENTS.md) are separate.

Optional background includes Quanta’s films on [biology](https://www.youtube.com/watch?v=LOCBfZJY0f8), [physics](https://www.youtube.com/watch?v=qM_x2I6Bxm8), [quantum computers](https://www.youtube.com/watch?v=jHoEjvuPoB8) and [four dimensions](https://www.youtube.com/watch?v=MURzTFRRuJQ). Use original expression and properly licensed assets.

## Local checks

Use Python 3.9+ and FFprobe/FFmpeg with libx264 and AAC for media tests. From a local checkout or the cloud environment, the following commands run tests, show the commission and inventory the files.

```sh
python3 -m unittest discover -s tests -v
python3 pilot.py plan FULL9
python3 pilot.py status FULL9
```

See [delivery](DELIVERY.md) before preparing reviews or resuming older work. Only `prepare` writes review drafts. The final check will fail on a fresh checkout because production files and evidence are private. Keep a separate, tested backup.

## After private handoff

**Organic YouTube traffic is the default.** The owner chooses what to publish. The [27 candidate pairings](tracking/matrix.csv) need only nine renders. Select the strongest eligible film before seeing traffic. A separate public upload should reward someone who already watched another version.

Use the [experiment plan](EXPERIMENTS.md) to choose among whole-film comparisons, packaging tests and separate releases. Compare like-aged uploads and disclose differences in audience and exposure. Look at first-week reach, retention through the difficult idea, subscribers per 1,000 views and whether viewers can explain the connection a week later. Revisit revenue, total production cost and time at 28 and 90 days.

[Organic-Tracker.html](Organic-Tracker.html) runs locally. Save results as JSON before closing. Keep exports and working copies of [production](tracking/production.csv) and [results](tracking/results.csv) in `private/`. The public files are blank templates.

Possible extensions include a Chinese RedNote carousel, a localized full film and a Substack essay with sources, examples and corrections. Test a promising storytelling choice on another discovery before adopting it across a channel.
