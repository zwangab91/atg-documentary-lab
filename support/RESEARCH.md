# Research foundation | Arithmetic tensor geometry

**Source review dated 25 December 2026.** This is a reporting guide, not an independent proof review. At production start and picture lock, check the live repository history and the status pages linked below. Save dated versions, material corrections and any changes in attribution. Current evidence takes precedence over this snapshot.

This document is written for the production team. Its technical vocabulary is research shorthand. Before any concept reaches viewers, give it a self-contained explanation that meets the [Feynman standard](../README.md). Omit technical detail that the story can do without.

## The central claim

OpenAI’s history connects its November work on the Euclidean geometry of tensors with December work on arithmetic tensor geometry (ATG). One line of application concerns the resources needed for computation. Another uses an arithmetic extension of the geometry, plus additional mathematics, to study algebraic relations between numbers. Treat these as branches from a common method. The matrix multiplication result itself does **not** imply Schanuel’s conjecture.

This map summarizes the reported connections. Check each arrow against current sources before using it.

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

### Research chronology

| When | What a reporter can show | Limits |
|---|---|---|
| Nov 24 | OpenAI’s Euclidean tensor geometry manuscript and the matrix multiplication application. [History](https://github.com/openai/math/blob/main/history.md) · [geometry](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/README.md) · [application](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/README.md) | The manuscript concerns an asymptotic mathematical cost model. Avoid treating an exponent as a benchmark for a laptop or a GPU. |
| Dec 11–12 | Manuscript editions dated Dec 11, listed in the Dec 12 [release notes](https://github.com/openai/math/blob/main/history.md). OpenAI describes its move from the earlier geometry to ATG and transcendence. | Distinguish an edition date from the release entry. The notes acknowledge parallel work by Levent Alpöge and a colleague on some other problems. Avoid priority claims. |
| Dec 15 | [Andrew Sutherland’s abc checks](https://math.mit.edu/~drew/abc/index.html) report passing formal challenges at commit `d8a83e95f278`. | The report covers specific definitions and formal statements. |
| Dec 19 | [Sutherland’s Schanuel report](https://math.mit.edu/~drew/schanuel/) lists the Schanuel and e,π challenges as passing at commit `0a7d702ba75d`. | Sutherland reports using Claude Code. One supplementary whole-build replay ran out of memory. A different whole-build replay passed. Distinguish those from challenge-level results. |

Use Sutherland’s name and the exact check. His affiliation alone does not imply institutional certification. OpenAI [describes the collection](https://github.com/openai/math/blob/main/README.md) as research material at varying stages of verification. Credit humans, model assistance and independent evaluators separately. A commercial product name, a statement of sole authorship or a human reaction needs its own evidence.

## Optional examples and explanatory routes

These are worked ideas and fact-checking notes. Any of the ideas may be replaced or omitted. The numbered order is for reference. Keep the scientific conditions and evidence limits for any claim you use. Check alternative explanations just as carefully.

### 1 • A price measured in geometry

One possible visual uses three lamps. All show 0 or all show 1. A three-index table marks those two patterns. The entries record which combinations occur. A tensor is the mathematical object being represented, and the table shows it in chosen coordinates. The three index positions can be assigned to points in a plane. Ask how costly it is, within the model, to reproduce the shared bit.

The paper gives a two-site cost equal to distance. With three sites it gives half the perimeter. For instance, put points at (0,0), (3,0), (0,4). The sides are 3, 4, 5, so the price for the shared bit is 6. An animation could halve the displayed perimeter and label the result “mathematical cost.” Six is neither seconds nor the literal length of a shortest cable network.

Why care? Prices compatible with allowed ways of building things can certify that a proposed construction uses too few resources. Matrix multiplication is a separate application of this machinery. If including the reported 9/4 exponent, explain the model and scaling and check the latest version first. It is dispensable to the story.

**Check** [Euclidean manuscript and Theorem 1.1](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/README.md) · [formal scope, family 379](https://github.com/openai/math/blob/main/lean/docs/379.md) · [independent mathematical discussion](https://arxiv.org/abs/2612.34058). The formal scope distinguishes finite-dimensional results from the extension to infinite-dimensional Hilbert spaces.

### 2 • Two rulers for the same integer

For example, compare 3 and 1,024 on a number line. On the ordinary ruler, 3 is closer to zero. For a nonzero integer n, let v₂(n) count how many times it can be divided by 2 while remaining an integer. On a 2-adic ruler its distance to zero is 2 raised to −v₂(n). Three gives 1 and 1,024 gives 1/1,024. Now make a prediction for 12. Two factors of 2 give a distance of 1/4.

The decisive fact is even simpler. A nonzero integer divisible by 1,024 must have ordinary magnitude at least 1,024. The two measurements constrain each other. Images of a line and a nested set of divisibility classes should have different labels. Avoid suggesting there is a single “correct” distance.

### 3 • What ATG adds

The arithmetic manuscript allows two error terms, one small under the ordinary Euclidean norm and a second highly divisible by two. **Those are distinct pieces of error.** The paper still obtains a geometric lower bound in an asymptotic regime. For a binary shared index at three planar sites the familiar half-perimeter factor reappears. A repeated picture could help viewers recognize the shared factor.

For an expert review, check the exact hypotheses, size limits and normalizations in the paper before animating a quantitative claim. The integer example motivates the challenge. It cannot by itself prove uniform bounds as the tensors grow.

**Check** [ATG, introduction and manuscript](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/README.md) · [independent exposition, sections 1 and 9](https://arxiv.org/html/2612.39031v1). The latter compares approaches and applications. It does not certify all manuscripts.

### 4 • The missing steps between a triangle and π

Why can a geometric bound say something about numbers? Why do integrals enter? Where does the exponential function appear?

1. [Comparison across different ways of measuring](https://github.com/openai/math/blob/main/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/README.md). ATG helps bound an aggregate of local discrepancies in terms of a global measure. For single numbers the comparison recovers a familiar balance of sizes called the product formula. The scalar analogy is a guide.
2. [Relations among periods](https://github.com/openai/math/blob/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/README.md). In this part of the story, periods are numbers obtained by integrating algebraic expressions over suitable paths or domains. The authors use comparison estimates to constrain polynomial relations among such numbers. State that there are further theorems here. A single drawing cannot establish them.
3. [Schanuel manuscript, introduction and Theorem 1.1](https://github.com/openai/math/tree/main/preprints/Schanuels-conjecture-December-11-2026). The authors study z as an integral of du/u along the path u = exp(sz), with s running from 0 to 1. The path matters. For z = iπ the point travels along the upper half-circle from 1 to −1. This lets the film show the exponential and the integral in a single moving image. Along that path du/u = z ds, so the accumulated value is z. This is the entrance to the argument, not the whole proof.

### 5 • A payoff a viewer can check

“Algebraically independent over the rationals” means that no nonzero polynomial in two variables with rational coefficients vanishes at the pair. Distinguish this from independence in probability. If π + e were a rational number r, the simple polynomial X + Y − r would vanish. Even if the sum were merely algebraic, a nonzero polynomial Q vanishing at the sum would give a forbidden relation Q(X + Y). The claimed independence thus implies transcendence of the sum. Euler’s identity uses an exponential and does not supply such a polynomial relation.

For the mathematical reviewer, apply complex Schanuel to the rationally independent arguments 1 and iπ. The exponentials are e and −1. The required two independent quantities force independence of e and π, since 1 and −1 are rational and i is algebraic. [Family 382](https://github.com/openai/math/blob/main/lean/docs/382.md) lists the results covered by formal challenges and explicitly excludes several general intermediate theorems. [Sutherland’s challenge results](https://math.mit.edu/~drew/schanuel/) give a separate check for the pair.

**Useful wording** — “Sutherland independently checked formal statements including the one about e and π. Checking that the statements capture every assertion in the papers is a separate task.” Avoid saying that an institution endorsed every step, or that an AI verification score establishes mathematical consensus.

### 6 • A brief second application

Consider 1 + 8 = 9. Multiply 1 × 8 × 9 = 72. Count each distinct prime factor once and multiply them to get 2 × 3 = 6, called the radical. How big can the sum be compared with this compressed record of its factors? The abc conjecture says that for every positive ε there is a constant depending on ε that bounds c divided by rad(abc) to the power 1 + ε for coprime positive a + b = c. It does not claim c ≤ rad(abc).

The [abc manuscript](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/README.md) takes a different route from the periods argument. [This comparison of proofs](https://arxiv.org/html/2612.39031v1) identifies a shared kind of inequality, applied with different arithmetic constructions. [Family 383](https://github.com/openai/math/blob/main/lean/docs/383.md) and [Sutherland’s check](https://math.mit.edu/~drew/abc/index.html) delimit the formal evidence. Use this as a short transfer example if it strengthens the central explanation, consistently across cuts. Never draw an implication arrow from Schanuel to abc.

## Evidence handoff

Copy [the claim template](../tracking/claims-template.csv) to `shared/claims.csv`. Keep it private. Maintain one row for each material assertion, with the exact wording or visual implication and every place that uses it. Include the latest source version available at final review. If an earlier working copy has only nine fields, append `review_status` and `review_evidence` and review each existing row.

| Fields | What to record |
|---|---|
| `claim_id`, `wording` | A unique identifier and the assertion the audience will take away. Split a compound claim if its parts require different evidence. |
| `source_url`, `section_or_theorem`, `version_or_date` | Cite the source, location and version of the factual premise. For a conclusion drawn from multiple sources, identify the supporting premises and their locators in the review. For original evidence, provide a traceable private source reference. |
| `verified_on`, `status`, `limits` | Date actually checked, kind of claim, assumptions and limits. Examples include a report, an independently checked formal statement, a deduction, an interpretation or a hypothesis. |
| `cut_timecodes` | Separate uses with commas. Use an exact ID and MM:SS or HH:MM:SS within that film, e.g. `O1N1@02:08`. Also mark uses such as `O3N2@description`, `O3N2@captions`, `P2@title` or `P2@thumbnail`. Include a timestamp in every film where the claim appears. |
| `review_status`, `review_evidence` | Use OPEN until reviewed, BLOCKED if disputed or unsupported as presented, and PASS only after checking the exact presentation. Record what was verified and how, or link to the relevant evidence in the private review. |

A PASS certifies the reviewer's judgment about the accuracy of the presentation. A carefully attributed report can pass even when the underlying mathematics is still under discussion. Keep removed material and its correction history in the private review, outside the active release register. Reopen affected rows if any wording, imagery or sources change. The release check expects all active rows in the submitted register to pass and all requested films to have timestamped evidence.

### How to record an original deduction

Suppose the film asks what follows **if** π and e are algebraically independent over the rational numbers.

- **Premise A.** Record the precise statement about the pair and the evidence for its status. A report that someone checked a formal statement is a separate factual claim.
- **Conclusion B.** Give “If A holds, π + e is irrational” a separate row with `status` set to `deduction`. Use the premise's source and locator. In `limits`, name A and preserve the condition. No publication needs to state B.
- **Independent check.** If the sum were a rational number r, the nonzero polynomial X + Y − r would have rational coefficients and vanish at the pair, contradicting A. Use `review_evidence` to point to the private calculation or proof and the reviewer's independent check. Confirm that the narration, visuals and packaging preserve the conditional claim.

For an interpretation or hypothesis, cite the observations it draws on, describe the uncertainty in `limits` and record the strongest competing explanation or a test in `review_evidence`. The review passes when the presentation accurately conveys the evidence and its limits. It cannot establish a conjecture by editorial judgment.

**Example of a failed inference.** [The scope notes](https://github.com/openai/math/blob/main/lean/docs/382.md) and [Sutherland’s report](https://math.mit.edu/~drew/schanuel/) support a claim about checks on particular formal statements. They do not justify a headline saying that MIT certified every step of ATG. Fix that implication wherever it appears, including thumbnails and diagrams, before reconsidering the affected cuts.
