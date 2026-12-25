# ATG Documentary Lab

**What could the cost of multiplying matrices possibly have to do with π?**

This is a production plan for an English-language YouTube documentary about **arithmetic tensor geometry (ATG)**. It also describes an experiment in science storytelling. Can a first-time viewer follow a discovery across fields, enjoy the journey and explain the connection a week later?

**Status · 25 December 2026** — Research and production briefs prepared. Nine full-length edits planned. No films rendered, uploads made, audience tests run or winners declared. The production plan ends with a private handoff to the channel owner.

## Where to start

The owner launches one session with the prompt below. The rest of this README explains the editorial strategy and release options. The producer assigns each role the material it needs.

| Who | What to use |
|---|---|
| Executive producer | [Mandate and boundaries](AGENTS.md), [mission](MISSION.md), [assignments](CREATIVE_BRIEF.md) and [acceptance criteria](ACCEPTANCE.md) |
| Filmmakers | [Viewer promise](MISSION.md) and [experimental identities](CREATIVE_BRIEF.md). Choose your own creative direction. |
| Researchers and scientific reviewers | [Research foundation and evidence records](RESEARCH.md). Verify the sources and welcome valid original deductions. |
| Independent reviewers | [Role-specific instructions](REVIEWERS.md). Preserve a fresh first viewing for the clarity reviewer. |
| Owner after handoff | [Possible pairings](tracking/matrix.csv) and [organic YouTube test plan](EXPERIMENTS.md) |

## Creative freedom and scientific trust

The director chooses the treatment. All suggested scenes, analogies, timing and visual devices are optional. Challenge the assumptions behind the brief. Each film should earn curiosity, let the viewer discover something and deliver on the promise that earned the click. A forgettable film needs revision even if a fact-checker finds no errors.

**Intellectual autonomy is part of the commission.** Seek original connections and reason beyond the literature. A film may explain a conclusion no source states explicitly when a reviewer can verify the premises and reproduce the deduction. Preserve conditions, distinguish interpretations and hypotheses, and credit sources precisely. See the [worked example about π + e](RESEARCH.md).

**Scientific rigor is a release requirement.** Independently check the evidence and reasoning in the final films and their packaging. A fabricated detail, unsupported assertion or misleading implication blocks the affected work until corrected and rechecked. A reported finding can be explained with its uncertainty intact. The [review criteria](ACCEPTANCE.md) and [claim register](tracking/claims-template.csv) distinguish what was established from what is being claimed.

**Clarity has equal weight.** Our [Feynman standard](ACCEPTANCE.md) assumes zero prior subject knowledge and permits zero unexplained jargon. A newcomer should be able to teach the central idea to a friend in plain language, use it in a simple case and say where its limits lie.

**Cinematic craft also needs an independent pass.** The story, composition, animation where used, editing and sound should work together so the audience can see an idea unfold. All three standards apply to the films and their packaging.

## Why this project exists

A viewer clicks because something surprising just happened. Six months later, what might they still remember?

Our ambition is for each film to give that viewer a mental map. The viewer should understand a question, know enough history and theory to appreciate its answer and see a second problem differently because of a connection. Revisit that connection when the next discovery happens. A newcomer can start anywhere. A returning viewer recognizes more of the map every time.

The original plan explored four channels, with 156 candidate briefs organized into 24 viewing paths. The same editorial principle takes a different form in each one.

| Channel | A question a newcomer might ask | What the film connects | Commercial idea to test |
|---|---|---|---|
| AI economics | If I spend a dollar on AI, who keeps it? | Customer price, inference cost, chip suppliers, electricity and financing. Separate measured costs from estimates. | A sourced cost model readers can update |
| AI for science | Why would a computer scientist and a number theorist need the same geometry? | A discovery, its mathematical intuition, independent checks and uses in another field | Reader-supported explainers and annotated diagrams |
| Entrepreneurship in the age of AI | Will anyone pay before the product exists? | A customer problem, a manual service, automation, margins and the second purchase | Practical operating guides based on observed experiments |
| Content creation in the age of AI | How did the same letter end up back in the wrong hand after a cut? | A failed scene, continuity, a repair and the cost of getting a usable result | Production tools and templates demonstrated on real work |

The science pilot comes first. The portfolio and commercial ideas are hypotheses for later work. This repository contains the ATG pilot materials and a summary of the broader plan.

## How the editorial plan evolved

1. **Start with a discovery.** “Computational complexity” describes a field. A particular result about matrix multiplication or a question such as VP versus VNP gives a viewer something specific to investigate.
2. **Build a cluster in research.** For every result, collect the news, the question that motivated it, the crucial visual intuition, related discoveries, consequences and independent checks. Label each connection as a shared method, logical implication, historical influence or analogy. Some edges cross disciplines entirely.
3. **Choose a film around a payoff.** Early proposals split ATG into many short lessons and later into seven separate documentary subjects. Neither gave the shared framework enough room. The current pilot makes the shared framework central to each treatment. A side story gets its own film only if it can reward a viewer who never saw this one.
4. **Give the discovery stakes.** A newcomer should understand why it matters now. The earlier 12–16 minute single-puzzle treatment remains useful for a follow-up. About 25 minutes is a planning estimate for a synthesis film. Each cut has to earn its runtime.
5. **Test whole films.** Opening-only prototypes cannot tell us whether the viewer stays for the hard part or understands the ending. The commission now calls for complete films, with different routes through the same evidence.

A possible follow-up asks how Euler’s identity can connect π and e if they are algebraically independent. Another asks what a formal proof checker actually verified. Each should answer its own question and make the earlier film worth revisiting.

## The pilot in one picture

The [November and December research chronology](https://github.com/openai/math/blob/main/history.md) describes how work on a geometry for tensors developed into tools for arithmetic. The diagram distinguishes a method’s lineage from the claims made using it. The matrix multiplication theorem is on a separate branch from the results about π.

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

Three optional examples illustrate the science. A director may replace or omit all three.

- **The triangle.** In the paper’s mathematical model, one bit shared at the corners of a 3–4–5 triangle has a price of six, half its perimeter. What could such a price tell us about the cost of building something?
- **The second ruler.** Which is closer to zero, 3 or 1,024? A ruler based on factors of two reverses the familiar ranking. One simple constraint survives. Every nonzero integer divisible by 1,024 has ordinary magnitude at least 1,024.
- **The apparent contradiction.** A polynomial could detect a simple relationship such as one number being twice another. Euler’s identity puts π in an exponent. That difference gives the audience a way to understand what algebraic independence means.

The triangle and rulers are examples. The [research guide](RESEARCH.md) supplies the additional mathematical steps, sources and limits, including the separate route to abc. [Andrew Sutherland’s checks](https://math.mit.edu/~drew/schanuel/) concern specific formal statements. The [formal scope notes](https://github.com/openai/math/blob/main/lean/docs/382.md) identify intermediate results outside those challenges. Recheck manuscript versions and independent evidence before scripting and again before release.

## The storytelling references

Before judging creative treatments, the executive producer must **watch and analyze all 12 films below end to end with picture and sound**. Complete the study once per production and reuse verified observations across all cuts. The questions suggest what to look for. The director decides what to do with the answers.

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
| HORIZON | BBC Horizon · [Fermat’s Last Theorem](https://www.dailymotion.com/video/x223gx8) | How do framing, pauses and testimony give a mathematical setback human stakes? |

**A useful comparison.** Both Quanta and 3Blue1Brown tackle the Riemann hypothesis. Compare the first point in each film where a newcomer could explain the question in their own words. What made that possible? Look for a similar opportunity in the ATG story.

Copy the [viewing template](tracking/references-template.csv) to `shared/references.csv`. For each film record the actual source, viewer, coverage and at least one revealing moment (HH:MM:SS). Separate additional timestamps with spaces in `timecode`. Describe what was visible and audible at each, why it worked and a principle to adapt or deliberately depart from. Keep the film’s images, wording and sound original.

Use `FULL_AV` only for complete audiovisual viewing. Mark partial or inaccessible coverage honestly. Transcripts, summaries, screenshots and metadata alone never qualify. Try an authorized copy of the same film first. If unavailable, choose a comparable film by the same creator or series that is not already in the study. Keep the ID, update `source` and document the original link, limitation and reason for the substitution in `substitution`. If any entry still lacks full viewing, leave craft open, report the gap and continue independent work. Never invent observations or timestamps.

Before evaluating each cut, the creative reviewer independently watches and listens to the relevant reference passages. Compare equivalent moments in the export and document the decision under [acceptance criteria](ACCEPTANCE.md). The clarity reviewer remains unaware of the reference analysis.

Optional background includes Quanta’s films on [biology](https://www.youtube.com/watch?v=LOCBfZJY0f8), [physics](https://www.youtube.com/watch?v=qM_x2I6Bxm8), [quantum computers](https://www.youtube.com/watch?v=jHoEjvuPoB8) and [four dimensions](https://www.youtube.com/watch?v=MURzTFRRuJQ), plus [Simon Singh’s production account](https://simonsingh.net/books/fermats-last-theorem/fermats-last-theorem-the-tv-documentary/behind-the-scenes/). Use original expression and properly licensed assets.

## Nine films, three packages, 27 possible combinations

Each row changes how the viewer enters the story. Each column changes how the rest of the film develops. Bold cells mark the three lead cuts.

| Opening ↓ / Story → | N1 · News-driven | N2 · Mystery-driven | N3 · Framework-driven |
|---|---|---|---|
| O1 · A reported discovery | **O1N1 · A** | O1N2 | O1N3 |
| O2 · Viewer participation | O2N1 | O2N2 | **O2N3 · B** |
| O3 · Investigation | O3N1 | **O3N2 · C** | O3N3 |

- **A** uses reporting to explain what changed and how we know.
- **B** involves the viewer in developing an intuition for the framework.
- **C** investigates the mystery of a connection across fields.

Each film can carry one of three title and thumbnail packages. **P1** sells a familiar mystery, **P2** promises an unexpected connection and **P3** foregrounds the unified framework. The [creative brief](CREATIVE_BRIEF.md) defines the promises and leaves the titles and artwork open. The [27-row matrix](tracking/matrix.csv) maps each pairing to a master file. Packaging is metadata, so only nine renders are needed.

Keep the evidence and audience promise consistent across films. Make each edit the strongest story it can be. The 27 pairings are options. There is no commitment to publish or test all of them. Preserve identical sections only for a chosen single-variable study. Document other changes and limit conclusions to what the comparison supports.

## How to run the production

In a cloud environment with the repository checked out, use its current project files directly. For a local start, clone the repository and open the directory in Codex. Choose GPT-6.3 Astra with [Persistent mode](https://learn.chatgpt.com/docs/long-running-work) if available. One lead session coordinates [parallel subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents) in waves as capacity allows.

```sh
git clone https://github.com/zwangab91/atg-documentary-lab.git
cd atg-documentary-lab
python3 pilot.py plan FULL9
```

### Persistent Mode starting prompt

Send this once in a single session using the latest `main` checkout. The executive producer delegates the [scientific, clarity and creative reviews](REVIEWERS.md) internally. No attachments or separate sessions are needed.

```text
Read AGENTS.md and execute FULL9 as executive producer.

Exercise full creative and intellectual autonomy within the mission, acceptance criteria and guardrails.

Coordinate parallel subagents and iterate until the work meets the required standard of excellence.

Resume from verified work where available. Deliver privately.

Create something extraordinary.
```

Use **FULL3** instead to commission just A, B and C. A later FULL9 run can build from those three. The lead chooses how to organize the team, keeps common evidence current, coordinates production and commissions independent review. The [acceptance criteria](ACCEPTANCE.md) require complete audiovisual exports, timed captions, credits, source and rights records, continuity checks and honest review coverage.

### Private storage and recovery

Use an existing, authorized private location that the owner can access and a subsequent session can reopen. Check capacity and test a small save and restore before relying on it. A checkout of this public repository contains the instructions and templates only. It cannot restore the private films or production state.

Keep `work/`, `shared/`, `deliver/`, `private/` and `PROGRESS.md` recoverable. Record the private location, checkpoints, dependencies, reopen steps and outstanding gaps in the private progress log. Test recovery from the backup, including an editable project and its dependencies. Give the owner retrieval instructions privately. If access or persistence cannot be verified, keep recovery open and continue work that can be safely preserved. Never put private content or credentials in a public commit.

### Local checks

Python 3.9+ runs the inventory and tests. Media inspection uses FFprobe and FFmpeg. The media test needs an FFmpeg build with libx264 and AAC. The utility is read-only. It does not generate films or access a channel.

```sh
python3 -m unittest discover -s tests -v
python3 pilot.py status FULL9
# Run after the films and accompanying files have been produced
python3 pilot.py check FULL9 --decode
```

An untouched checkout reports missing deliverables. The final command should fail until production supplies them. The checker validates reference study records, timestamp links, decisions, rights records and technical files. It cannot prove that someone watched a film, authenticate evidence, clear rights, assess the story or verify recovery. See [ACCEPTANCE.md](ACCEPTANCE.md) for the required checks and [RESEARCH.md](RESEARCH.md) for evidence fields.

**Resuming an older project?** Archive the previous private study. Start from the current viewing template and carry forward verified observations only for matching IDs and sources. Retire the old standalone `3B1B` entry and revisit any comparisons that used it. Complete the study before reassessing existing cuts. Add `CRAFT` alongside `SCIENCE`, `CLARITY` and `VERDICT` in each review and the handoff. Record `SOURCE` and `COMPARE` in each film review and `RECOVERY` in the handoff. Append `clearance` to older rights registers and recheck every asset. Only record positive decisions after review.

## What to release and how to learn from it

**Organic YouTube traffic is the default.** The owner controls the release. Producing nine edits preserves nine options. There is no commitment to publish all nine.

| Decision | Recommended test | What the evidence supports |
|---|---|---|
| Which complete film works best? | If Studio offers comparable long-form cut testing, run A, B and C together under P2. | A comparison of the complete films. Both the opening and the narrative vary. |
| Does a particular opening help? | Hold N2 and P2 fixed. Compare O1N2, O2N2 and O3N2 with the same body after the handoff. | An opening effect if allocation is randomized and the later content is genuinely identical. |
| Which title and thumbnail work together? | On one selected film, test P2, P1 and P3 using [Studio’s packaging test](https://support.google.com/youtube/answer/16391400?hl=en). | The better-performing pair on that upload, subject to the platform’s uncertainty. |
| How did separate public uploads perform? | Compare the same first 24 hours, 7 days and 28 days for each release. | Actual organic outcomes. Exposure, news timing, audience mix and repeat viewing also vary. |

The [release plan](EXPERIMENTS.md) describes how to choose among available tests. Before viewing any results, select the strongest eligible edit from the full commission. A, B and C are candidates for a specific comparison. Any of the nine can earn the editorial recommendation.

A separate upload should give someone who already saw the film a reason to return. If the differences amount to a new opening on the same body, keep the alternatives private. Another way to study the nine approaches is to rotate them across distinct future stories and repeat the comparison. Topic differences still matter. Paid advertising, a mock feed and simulated viewers are outside this pilot.

### What counts as success

1. **Reach.** Use first-week views for real audience reach. Check the source and volume of impressions before attributing a result to the creative choices.
2. **Attention.** Compare retention at 30 seconds, the first difficult idea, other significant moments and the ending. Seconds watched per counted impression equals 3,600 times watch hours from those impressions divided by their count.
3. **Understanding.** The immediate review checks the explanation. The owner can ask real viewers a week later how the story about computers connected to π. Listen for the shared method and its role. A claim that faster matrix multiplication proved something about π reveals a misconception worth fixing. Six-month recall is the ambition.
4. **Loyalty and economics.** Track subscribers gained per 1,000 views, returning viewers and follow-on watching where available. Compare actual revenue with total production costs and hours across all edits, including unused versions. Revisit at 28 and 90 days.

### Keep observations private

Open [Organic-Tracker.html](Organic-Tracker.html) locally from the clone or download it from GitHub. It is a standalone browser file with manual entry. Save results as JSON before closing, then reopen the JSON to resume. No analytics credentials are required.

Keep [production](tracking/production.csv) and [experiment results](tracking/results.csv) as public templates. Put working copies in an ignored directory, alongside private exports from the tracker. Use the [claim](tracking/claims-template.csv) and [rights](tracking/rights-template.csv) templates for the production records.

```sh
mkdir -p private shared
cp -n tracking/production.csv tracking/results.csv private/
cp -n tracking/claims-template.csv shared/claims.csv
cp -n tracking/rights-template.csv shared/rights.csv
cp -n tracking/references-template.csv shared/references.csv
```

The working folders, rendered films, local progress log and tracker exports are excluded from normal Git staging. Keep a separate private backup. Review staged files before any push.

## After the pilot

Use the English YouTube film as the main edition. A Chinese RedNote carousel could turn the ruler puzzle or Euler’s identity into a sequence of predictions and reveals. A localized full video is another candidate when movement carries the proof intuition. A Substack companion can preserve the sources, worked examples, corrections and links to adjacent questions. Dedicated publications for each channel remain an option.

The next decision depends on evidence. Which approach attracts newcomers, keeps them through the explanation and leaves them able to describe the connection? Repeat a promising finding on a different discovery before making it a channel convention.
