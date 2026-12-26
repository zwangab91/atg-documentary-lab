# Arithmetic Tensor Geometry

**Research snapshot · 25 December 2026**

These notes summarize the cited manuscripts and verification reports. The dates and commit IDs identify the versions under discussion. Later corrections may change the picture. The underlying proofs have not been independently reviewed for these notes.

## What connects matrix multiplication and π?

[OpenAI’s research history](https://github.com/openai/math/blob/main/history.md) traces two uses of the same geometric idea. One concerns the cost of performing a computation. The other adds arithmetic constraints and, with further results about integrals, leads to questions about relations between numbers. The matrix multiplication result alone does **not** imply Schanuel’s conjecture.

The arrows show how the authors relate these ideas. Only the last step from Schanuel’s conjecture to the statement about e and π is labeled as a direct implication.

```mermaid
flowchart TD
    G["Euclidean tensor geometry"] -->|measures computational cost| M["Matrix multiplication bounds"]
    G -->|adds arithmetic constraints| A["Arithmetic tensor geometry"]
    A -->|compares measures of size| L["Bounds across different measures"]
    L -->|help constrain| P["Relations among integrals"]
    P -->|used in the argument for| S["Schanuel’s conjecture"]
    S -->|implies| E["Algebraic independence of e and π"]
    A -->|separate arithmetic construction| B["The abc conjecture"]
```

## Research chronology and evidence

| Date in 2026 | Source and reported result | Scope |
|---|---|---|
| Nov 24 | OpenAI’s [Euclidean tensor geometry manuscript](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/README.md) and [matrix multiplication application](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/README.md) | The reported 9/4 exponent describes how mathematical cost scales with problem size. It gives no direct timing for a laptop or GPU. |
| Dec 11–12 | The [arithmetic tensor geometry manuscript](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/README.md) is dated Dec 11. The [Dec 12 release notes](https://github.com/openai/math/blob/main/history.md) describe the move from Euclidean geometry to arithmetic and transcendence. | The notes acknowledge parallel work by Levent Alpöge and a colleague on some other problems. The dates alone cannot settle priority. |
| Dec 15 | [Andrew Sutherland’s abc report](https://math.mit.edu/~drew/abc/index.html) records passing formal challenges at commit `d8a83e95f278`. | The report covers the specific definitions and formal statements tested. |
| Dec 19 | [Sutherland’s Schanuel report](https://math.mit.edu/~drew/schanuel/) records passing challenges for Schanuel and the pair e, π at commit `0a7d702ba75d`. | Sutherland reports using Claude Code. Of two supplementary replays of the whole build, one ran out of memory and another passed. These are separate from the individual challenges. |

[OpenAI’s collection](https://github.com/openai/math/blob/main/README.md) describes research at varying stages of verification. A successful check of a formal statement leaves a separate question about how closely that statement captures the manuscript’s claims. Sutherland’s affiliation alone does not establish institutional endorsement of the work.

## Mathematical background

### The geometric cost of sharing information

Three sites share a single bit. The possible patterns are 000 and 111. In a table with one index per site, those two entries have value 1 and the other six have value 0. This table gives the tensor’s coordinates in a chosen basis.

In the [Euclidean manuscript, Theorem 1.1](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/README.md), the cost of sharing a bit between two sites equals the distance between them. For three sites it equals half the perimeter of the triangle. Sites at (0, 0), (3, 0) and (0, 4) give side lengths 3, 4 and 5, so the cost is 6. That number measures a resource in the model. It has no direct interpretation in seconds or as the length of a shortest cable network.

A cost compatible with the allowed operations can rule out a proposed construction that uses too few resources. Matrix multiplication is a separate application of this approach. The [formal scope of family 379](https://github.com/openai/math/blob/main/lean/docs/379.md) distinguishes finite-dimensional results from the extension to infinite-dimensional Hilbert spaces. An [independent mathematical discussion](https://arxiv.org/abs/2612.34058) gives additional context.

### Ordinary size and divisibility

Ordinary distance puts 3 closer to zero than 1,024. The 2-adic distance reverses that order. For a nonzero integer n, let v₂(n) count how many times n can be divided by 2 while remaining an integer. Its 2-adic distance from zero is 2 raised to the power −v₂(n).

| Integer | Factors of 2, counted with repetition | 2-adic distance from zero |
|---|---|---|
| 3 | 0 | 1 |
| 12 | 2 | 1/4 |
| 1,024 | 10 | 1/1024 |

The two measurements constrain each other. For example, a nonzero integer divisible by 1,024 has ordinary magnitude at least 1,024.

### What arithmetic tensor geometry adds

The [ATG manuscript](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/README.md) allows two distinct error terms. One is small in ordinary Euclidean size. The other is divisible by a high power of two. The authors report a geometric lower bound as the problem grows. For a binary shared index at three planar sites, the half-perimeter factor reappears.

The integer example illustrates the tension between two measurements. It cannot establish the uniform bounds needed as tensors grow. An [independent exposition, sections 1 and 9](https://arxiv.org/html/2612.39031v1) compares approaches and applications.

### From geometric bounds to exponentials

Three additional mathematical steps appear in the authors’ account.

- **Comparison across measures.** The [comparison manuscript](https://github.com/openai/math/blob/main/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/README.md) uses ATG to bound a sum of local discrepancies in terms of a global measure. For individual numbers it recovers a balance of sizes known as the product formula.
- **Relations among integrals.** In the [manuscript on periods](https://github.com/openai/math/blob/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/README.md), the relevant numbers arise from integrating algebraic expressions over suitable paths or domains. The authors use comparison estimates to constrain polynomial relations among these numbers.
- **Exponentials.** The [Schanuel manuscript, introduction and Theorem 1.1](https://github.com/openai/math/tree/main/preprints/Schanuels-conjecture-December-11-2026) studies z as the integral of du/u along the path u = exp(sz), with s running from 0 to 1. For z = iπ the path follows the upper half-circle from 1 to −1. Along that path du/u = z ds, so the integral equals z. This calculation explains where exponentials enter. The full argument requires further results.

### What would follow for e and π?

Two numbers are algebraically independent over the rationals if no nonzero polynomial in two variables with rational coefficients vanishes at the pair.

Applied to the rationally independent arguments 1 and iπ, the complex Schanuel conjecture would require at least two algebraically independent numbers among 1, iπ and their exponentials e and −1. Since 1 and −1 are rational and i is algebraic, this would imply that e and π are algebraically independent.

**A conditional deduction.** If e and π are algebraically independent, their sum must be transcendental. Otherwise a nonzero polynomial Q with rational coefficients would vanish at their sum, making Q(X + Y) a forbidden relation. The rational case is especially simple. If π + e = r for rational r, the polynomial X + Y − r would vanish. Euler’s identity involves an exponential and supplies no such polynomial relation.

[Family 382](https://github.com/openai/math/blob/main/lean/docs/382.md) lists the formal challenges and excludes several general intermediate theorems. [Sutherland’s report](https://math.mit.edu/~drew/schanuel/) includes a separate check for the pair e and π.

### The separate connection to abc

For 1 + 8 = 9, the product 1 × 8 × 9 is 72. Multiplying its distinct prime factors once each gives 2 × 3 = 6, called the radical. This example already shows why the simple inequality $c \leq \operatorname{rad}(abc)$ fails.

The abc conjecture allows both a constant factor and a slightly larger exponent. For every $\varepsilon>0$, there is a constant $K_{\varepsilon}$ such that all coprime positive integers satisfying $a+b=c$ obey

$$
c \leq K_{\varepsilon} \operatorname{rad}(abc)^{1+\varepsilon}.
$$

The [abc manuscript](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/README.md) follows a different route from the argument about periods. A [comparison of proofs](https://arxiv.org/html/2612.39031v1) identifies a shared type of inequality used with different arithmetic constructions. This connection supplies no direct implication from Schanuel to abc. [Family 383](https://github.com/openai/math/blob/main/lean/docs/383.md) and [Sutherland’s checks](https://math.mit.edu/~drew/abc/index.html) describe the scope of the formal evidence.
