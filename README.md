# ATG Documentary Lab

**What could the cost of multiplying matrices possibly have to do with π?**

This is a production plan for an English-language YouTube documentary about **arithmetic tensor geometry (ATG)**. It also describes an experiment in science storytelling. Can a first-time viewer follow a discovery across fields, enjoy the journey and explain the connection a week later?

**Status · 25 December 2026** — Research and production briefs prepared. Nine full-length edits planned. No films rendered, uploads made, audience tests run or winners declared. The production plan ends with a private handoff to the channel owner.

[Research foundation](RESEARCH.md) · [Creative brief](CREATIVE_BRIEF.md) · [Production instructions](AGENTS.md) · [Acceptance criteria](ACCEPTANCE.md) · [Experiment matrix](tracking/matrix.csv) · [YouTube test plan](EXPERIMENTS.md)

## Why this project exists

A viewer clicks because something surprising just happened. Six months later, what might they still remember?

Our ambition is for each film to give that viewer a mental map. Start with one question the viewer can understand, show the smallest amount of history and theory needed to answer it, then reveal a connection that changes how they see a second problem. Revisit that connection when the next discovery happens. A newcomer can start anywhere. A returning viewer recognizes more of the map every time.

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
3. **Choose a film around a payoff.** Early proposals split ATG into many short lessons and later into seven separate documentary subjects. Neither gave the shared framework enough room. The current film uses one memorable mystery to introduce that framework. A side story gets its own film only if it can reward a viewer who never saw this one.
4. **Let the news earn the first minute.** Show why this matters now before introducing terminology. The earlier 12–16 minute single-puzzle treatment remains useful for a follow-up. The synthesis film aims for about 25 minutes, ordinarily 22–28. Each cut has to earn its runtime.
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

Three moments make the story concrete.

- **The triangle.** In the paper’s mathematical model, one bit shared at the corners of a 3–4–5 triangle has a price of six, half its perimeter. What could such a price tell us about the cost of building something?
- **The second ruler.** Which is closer to zero, 3 or 1,024? A ruler based on factors of two reverses the familiar ranking. One simple constraint survives. Every nonzero integer divisible by 1,024 has ordinary magnitude at least 1,024.
- **The apparent contradiction.** A polynomial could detect a simple relationship such as one number being twice another. Euler’s identity puts π in an exponent. That difference gives the audience a way to understand what algebraic independence means.

The triangle and rulers are examples. The [research guide](RESEARCH.md) supplies the additional mathematical steps, sources and limits, including the separate route to abc. [Andrew Sutherland’s checks](https://math.mit.edu/~drew/schanuel/) concern specific formal statements. The [formal scope notes](https://github.com/openai/math/blob/main/lean/docs/382.md) identify intermediate results outside those challenges. Recheck manuscript versions and independent evidence before scripting and again before release.

## The storytelling references

| Reference | Creative decision |
|---|---|
| Quanta’s [Langlands film](https://www.youtube.com/watch?v=_bJeKUosqoY) and [Riemann explainer](https://www.youtube.com/watch?v=zlm1aajH6gY) | Return to one image after the explanation. The viewer should now be able to read it differently. |
| 3Blue1Brown’s [colliding blocks](https://www.youtube.com/watch?v=HEfHFsfGXjs) and [Olympiad problem](https://www.youtube.com/watch?v=Nbwv5wHQoj0) | Give the viewer a small example, time for a prediction and the pleasure of seeing why it works. |
| [BBC Horizon on Fermat](https://www.dailymotion.com/video/x223gx8) and [Simon Singh’s account](https://simonsingh.net/books/fermats-last-theorem/fermats-last-theorem-the-tv-documentary/behind-the-scenes/) | Find the person who lived through a reversal. Use documented testimony and let the stakes emerge from the event. |
| [jHan’s Fermat documentary](https://www.youtube.com/watch?v=GY4yN4cROE8) | Research the long history. Retain the turning points that change the viewer’s interpretation of the present. |

The wider reference set includes Quanta’s annual films on [mathematics](https://www.youtube.com/watch?v=PFJg8_-cTds), [biology](https://www.youtube.com/watch?v=LOCBfZJY0f8) and [physics](https://www.youtube.com/watch?v=qM_x2I6Bxm8), its focused films on [quantum computers](https://www.youtube.com/watch?v=jHoEjvuPoB8) and [four dimensions](https://www.youtube.com/watch?v=MURzTFRRuJQ), and [3Blue1Brown’s interviews about AI and the Riemann hypothesis](https://www.youtube.com/watch?v=zqzk43bSdDI). All references inform editorial choices. The films require original expression and properly licensed assets.

## Nine films, three packages, 27 possible combinations

Each row changes how the viewer enters the story. Each column changes how the rest of the film develops. Bold cells mark the three lead cuts.

| Opening ↓ / Story → | N1 · News-driven | N2 · Mystery-driven | N3 · Framework-driven |
|---|---|---|---|
| O1 · A reported discovery | **O1N1 · A** | O1N2 | O1N3 |
| O2 · An invitation to predict | O2N1 | O2N2 | **O2N3 · B** |
| O3 · Two seemingly unrelated problems | O3N1 | **O3N2 · C** | O3N3 |

- **A** opens with the verification news and works backward to the discovery.
- **B** asks the audience to make a prediction, builds the mathematical intuition and lets the viewer apply it.
- **C** follows computation and number theory in parallel until the common method resolves both threads.

Each film can carry one of three title and thumbnail packages. **P1** sells a familiar mystery, **P2** promises an unexpected connection and **P3** foregrounds the unified framework. The [creative brief](CREATIVE_BRIEF.md) gives working titles and image concepts. The [27-row matrix](tracking/matrix.csv) maps each pairing to a master file. Packaging is metadata, so only nine renders are needed.

Keep the narrator, scope, evidence, production values and approximate runtime comparable. Reuse verified graphics where appropriate. Rewrite joins, callbacks and endings so each cut stands on its own. Record any extra changes that could affect attribution.

## How to run the production

Clone this repository and open the directory in Codex. Choose GPT-6.3 Astra with [Persistent mode](https://learn.chatgpt.com/docs/long-running-work) if available. One lead session coordinates [parallel subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents) in waves as capacity allows.

```sh
git clone https://github.com/zwangab91/atg-documentary-lab.git
cd atg-documentary-lab
python3 pilot.py plan FULL9
```

Send this prompt once in the project.

> Read AGENTS.md and execute FULL9 as executive producer. Coordinate parallel subagents. Deliver all nine complete private films, the three title and thumbnail packages, evidence records and quality reviews. Resume from verified work if present. Stop before any upload, public push of production files, external outreach or new spending.

Use **FULL3** instead to commission just A, B and C. A later FULL9 run can build from those three. The lead freezes a common brief, assigns independent directors, coordinates rendering, commissions fresh reviews and records progress for recovery. The [acceptance criteria](ACCEPTANCE.md) require complete audiovisual exports, timed captions, credits, source and rights records, continuity checks and honest review coverage.

### Local checks

Python 3.9+ runs the inventory and tests. Media inspection uses FFprobe and FFmpeg. The media test needs an FFmpeg build with libx264 and AAC. The utility is read-only. It does not generate films or access a channel.

```sh
python3 -m unittest discover -s tests -v
python3 pilot.py status FULL9
# Run after the films and accompanying files have been produced
python3 pilot.py check FULL9 --decode
```

An untouched checkout reports missing deliverables. The final command should fail until production supplies them. File validation cannot judge an explanation, a narrator’s delivery or a misleading visual.

## What to release and how to learn from it

**Organic YouTube traffic is the default.** The owner controls the release. Producing nine edits preserves nine options. There is no commitment to publish all nine.

| Decision | Recommended test | What the evidence supports |
|---|---|---|
| Which complete film works best? | If Studio offers comparable long-form cut testing, run A, B and C together under P2. | A comparison of the complete films. Both the opening and the narrative vary. |
| Does a particular opening help? | Hold N2 and P2 fixed. Compare O1N2, O2N2 and O3N2 with the same body after the handoff. | An opening effect if allocation is randomized and the later content is genuinely identical. |
| Which title and thumbnail work together? | On one selected film, test P2, P1 and P3 using [Studio’s packaging test](https://support.google.com/youtube/answer/16391400?hl=en). | The better-performing pair on that upload, subject to the platform’s uncertainty. |
| How did separate public uploads perform? | Compare the same first 24 hours, 7 days and 28 days for each release. | Actual organic outcomes. Exposure, news timing, audience mix and repeat viewing also vary. |

The [release plan](EXPERIMENTS.md) describes what to do when Studio only offers title and thumbnail testing. The editorial fallback is C if all lead films pass review. That preference has no audience result behind it yet.

A separate upload should give someone who already saw the film a reason to return. If the differences amount to a new opening on the same body, keep the alternatives private. Another way to study the nine approaches is to rotate them across distinct future stories and repeat the comparison. Topic differences still matter. Paid advertising, a mock feed and simulated viewers are outside this pilot.

### What counts as success

1. **Reach.** Use first-week views for real audience reach. Check the source and volume of impressions before attributing a result to the creative choices.
2. **Attention.** Compare retention at 30 seconds, the first difficult idea, the reveal and the ending. Seconds watched per counted impression equals 3,600 times watch hours from those impressions divided by their count.
3. **Understanding.** Ask a viewer later how the story about computers connected to π. Listen for the shared method and its role. A claim that faster matrix multiplication proved something about π reveals a misconception worth fixing.
4. **Loyalty and economics.** Track subscribers gained per 1,000 views, returning viewers and follow-on watching where available. Compare actual revenue with total production costs and hours across all edits, including unused versions. Revisit at 28 and 90 days.

### Keep observations private

Open [Organic-Tracker.html](Organic-Tracker.html) locally from the clone or download it from GitHub. It is a standalone browser file with manual entry. Save results as JSON before closing, then reopen the JSON to resume. No analytics credentials are required.

Keep [production](tracking/production.csv) and [experiment results](tracking/results.csv) as public templates. Put working copies in an ignored directory, alongside private exports from the tracker. Use the [claim](tracking/claims-template.csv) and [rights](tracking/rights-template.csv) templates for the production records.

```sh
mkdir -p private shared
cp -n tracking/production.csv tracking/results.csv private/
cp -n tracking/claims-template.csv shared/claims.csv
cp -n tracking/rights-template.csv shared/rights.csv
```

The working folders, rendered films, local progress log and tracker exports are excluded from normal Git staging. Keep a separate private backup. Review staged files before any push.

## After the pilot

Use the English YouTube film as the main edition. A Chinese RedNote carousel could turn the ruler puzzle or Euler’s identity into a sequence of predictions and reveals. A localized full video is another candidate when movement carries the proof intuition. A Substack companion can preserve the sources, worked examples, corrections and links to adjacent questions. Dedicated publications for each channel remain an option.

The next decision depends on evidence. Which approach attracts newcomers, keeps them through the explanation and leaves them able to describe the connection? Repeat a promising finding on a different discovery before making it a channel convention.
