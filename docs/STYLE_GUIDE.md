# Mathematical Writing Style Guide

**Version:** 1.0
**Last Updated:** 2025-10-20
**Scope:** Complete reference for formal mathematical writing in LaTeX

---

## Table of Contents

1. [Quick Reference](#quick-reference)
2. [Core Principles](#core-principles)
3. [Encoding Problem Statements](#encoding-problem-statements)
4. [Numbering and Labeling System](#numbering-and-labeling-system)
5. [Definition Format](#definition-format)
6. [Lemma and Theorem Format](#lemma-and-theorem-format)
7. [Proof Structure](#proof-structure)
8. [Equation Justification](#equation-justification)
9. [Symbol Definitions](#symbol-definitions)
10. [External Citations](#external-citations)
11. [Verbal-Mathematical Pairing](#verbal-mathematical-pairing)
12. [Common Pitfalls](#common-pitfalls)
13. [Complete Examples](#complete-examples)
14. [Compliance Status](#compliance-status)

---

## Quick Reference

### Must Do
- Define every symbol before first use
- Justify every equality/inequality with superscript citations
- Use centered BEG/END blocks for all lemmas/theorems
- Pair every verbal statement with mathematical formulation
- Use left-aligned equation numbers with right-aligned labels

### Must Not Do
- Use parenthetical notation like "(Lebesgue)" in definitions
- Quote technical terms; use italics instead
- Save remarks/citations for end of section
- Write generic references like "the GOAL"; be specific
- Duplicate equation numbers on both sides

---

## Core Principles

### Fundamental Requirements

**MUST:**
- Define every symbol before first use
- Justify every equality/inequality with superscript citations
- Use centered BEG/END blocks for all lemmas/theorems
- Pair every verbal statement with mathematical formulation
- Use left-aligned equation numbers with right-aligned labels

**MUST NOT:**
- Use parenthetical notation like "(Lebesgue)" in definitions
- Quote technical terms; use italics instead
- Save remarks/citations for end of section
- Write generic references like "the GOAL"; be specific
- Duplicate equation numbers on both sides

---

## Encoding Problem Statements

### Structure

Every answer begins with systematic encoding:

```latex
\paragraph{Answer.}

\textbf{Encoding the problem statement into mathematical notation.}

The original problem statement reads:

\begin{quote}
``[Verbatim problem text]''
\end{quote}

We now encode this statement precisely by systematically defining every symbol and operation.
```

### Foundation Layer

Always start with foundational sets:

```latex
\textbf{Foundation: Natural numbers and basic set notation.}

\begin{flalign}
\text{(Q1Aa.1)}\qquad & \mathbb{N} := \{1, 2, 3, \ldots\} \quad \text{(set of natural numbers)}, && \text{[DEF--NaturalNumbers]} \notag
\end{flalign}

\begin{flalign}
\text{(Q1Aa.2)}\qquad & N \in \mathbb{N}, \quad N \geq 1 \quad \text{(number of observations)}, && \text{[DEF--NumObservations]} \notag
\end{flalign}
```

### Progression Order

Define in this order:
1. **Base sets** (ℕ, ℝ, etc.)
2. **Domain parameters** (N, K, dimensions)
3. **Index sets** ({1:N}, {1:K})
4. **Vector spaces** (ℝᴷ, products)
5. **Individual elements** (μₖ, σₖ²)
6. **Tuples/collections** (μ₁:ₖ)
7. **Shorthand notation** (μ := μ₁:ₖ)
8. **Logical connectives** (∧, ∀, ⟺)
9. **Probability notation** (p(·), |, PMF)
10. **Technical terms** (complete conditional, etc.)
11. **Goal statement** ([GOAL--...])

---

## Numbering and Labeling System

### Hierarchical Scheme

**Format:** `QnPs.#` where:
- `n` = Question number (1, 2, 3, ...)
- `P` = Part letter (A, B, C, ...)
- `s` = Subquestion letter (a, b, c, ...)
- `#` = Sequential number within that section

**Examples:**
- `Q1Aa.1` = Question 1, Part A, question (a), item 1
- `Q2Bc.15` = Question 2, Part B, question (c), item 15
- `Q1Aa.L3` = Question 1, Part A, question (a), Lemma 3
- `Q1Aa.GOAL` = Question 1, Part A, question (a), goal statement

### Tag Placement

Use `flalign` environment for dual placement:

```latex
\begin{flalign}
\text{(Q1Aa.13)}\qquad & \iff \quad \text{denotes logical equivalence (if and only if)}, && \text{[DEF--LogicalIFF]} \notag
\end{flalign}
```

**Result:**
- **(Q1Aa.13)** appears flush left
- **[DEF--LogicalIFF]** appears flush right
- `\notag` prevents duplicate right-side numbering

### Label Categories

| Prefix | Meaning | Example |
|--------|---------|---------|
| `[DEF--...]` | Definition | `[DEF--NaturalNumbers]` |
| `[LEM--...]` | Lemma | `[LEM--Q1Aa--L1]` |
| `[THM--...]` | Theorem | `[THM--CentralLimit]` |
| `[COR--...]` | Corollary | `[COR--Q1Aa--Normalization]` |
| `[PROP--...]` | Proposition | `[PROP--Positivity]` |
| `[AX--...]` | Axiom (external) | `[AX--RadonNikodym]` |
| `[ASSUMP--...]` | Assumption | `[ASSUMP--ModelSpec]` |
| `[GOAL--...]` | Goal statement | `[GOAL--Q1Aa]` |
| `[RESULT--...]` | Final result | `[RESULT--Q1Aa]` |

---

## Definition Format

### Basic Definition

```latex
\begin{flalign}
\text{(Q1Aa.7)}\qquad & \mathbb{R}^K := \underbrace{\mathbb{R} \times \mathbb{R} \times \cdots \times \mathbb{R}}_{K \text{ times}} \quad \text{(Cartesian product)}, && \text{[DEF--RealVectorSpace]} \notag
\end{flalign}
```

### Definition with Properties

```latex
A PMF on a finite set $\mathcal{S}$ is a function $p: \mathcal{S} \to [0,1]$ satisfying:
\begin{flalign}
\text{(Q1Aa.17)}\qquad & p(s) \geq 0 \, \forall s \in \mathcal{S} \quad \land \quad \sum_{s \in \mathcal{S}} p(s) = 1, && \text{[DEF--PMFProperties]} \notag
\end{flalign}
```

### Conditional Definition

```latex
\begin{flalign}
\text{(Q1Aa.21)}\qquad & p(x_i \mid z_i=k, \mu) := \frac{p(x_i, k \mid \mu)}{p(z_i=k \mid \mu)} \quad (p(z_i=k \mid \mu) > 0), && \text{[DEF--ConditionalLikelihood]} \notag
\end{flalign}
```

### Avoid Parenthetical Notation

**❌ WRONG:**
```latex
\lambda : \mathcal{B}(\mathbb{R}) \to [0,\infty] \quad \text{(Lebesgue)}, \quad \lambda(...) = ...
\{1:N\} := \{1, 2, \ldots, N\} \quad \text{(observation indices)}
```

**✅ CORRECT:**
```latex
\begin{flalign}
\text{(Q1Aa.4)}\qquad & \{1{:}N\} := \{1, 2, \ldots, N\}, && \text{[DEF--IndexSetN]} \notag
\end{flalign}

where $\{1{:}N\}$ represents the set of observation indices.

\begin{flalign}
\text{(Q1Aa.15)}\qquad & \lambda : \mathcal{B}(\mathbb{R}) \to [0, \infty], && \text{[DEF--LebesgueMeasure--Declaration]} \notag
\end{flalign}

\begin{flalign}
\text{(Q1Aa.16)}\qquad & \lambda\Big(\bigsqcup_{n=1}^\infty (a_n, b_n]\Big) = \sum_{n=1}^\infty (b_n - a_n), && \text{[DEF--LebesgueMeasure--Characterization]} \notag
\end{flalign}
```

**Key principle:** Remove inline parentheticals and replace with:
- Connecting text after the definition, OR
- Underbraces for term identification, OR
- Separate labeled definitions

---

## Lemma and Theorem Format

### Complete Lemma Template

```latex
\begin{center}
\textbf{BEG--LEM--Q1Aa--L1}
\end{center}

\begin{flalign}
\text{(Q1Aa.L1)}\qquad &
\boxed{
p(z_i=k\mid x_i,\mu)=\dfrac{p(x_i,k\mid\mu)}{\sum_{h=1}^K p(x_i,h\mid\mu)}
} && \text{[LEM--Q1Aa--L1]} \notag
\end{flalign}

\textit{Proof.} [Proof content with justifications]

\begin{center}
\textbf{END--LEM--Q1Aa--L1} $\square$
\end{center}
```

### Theorem Template

```latex
\begin{center}
\textbf{BEG--THM--RadonNikodym}
\end{center}

\begin{flalign}
\text{(External)}\qquad &
\boxed{
\begin{aligned}
&\text{If } M, N \text{ are $\sigma$-finite measures with } M \ll N,\\
&\text{then } \exists \, f \text{ measurable: } M(A) = \int_A f \, dN \, \forall A.
\end{aligned}
} && \text{[THM--RadonNikodym]} \notag
\end{flalign}

\textbf{External citation:} Rudin, W. (1987), \textit{Real and Complex Analysis}, 3rd ed., Theorem 6.10.

\begin{center}
\textbf{END--THM--RadonNikodym} (external, no proof)
\end{center}
```

### Corollary Template

```latex
\begin{center}
\textbf{BEG--COR--Q1Aa--Normalization}
\end{center}

\begin{flalign}
\text{(Q1Aa.C1)}\qquad &
\boxed{
\sum_{k=1}^K p(z_i = k \mid x_i, \mu) = 1
} && \text{[COR--Q1Aa--Normalization]} \notag
\end{flalign}

\textit{Proof.} [Proof following from previous lemma]

\begin{center}
\textbf{END--COR--Q1Aa--Normalization} $\square$
\end{center}
```

---

## Proof Structure

### Required Elements

Every proof must have:
1. **Opening:** `\textit{Proof.}` followed by strategy statement
2. **Justifications:** Every equality/step cited via superscript
3. **Underbraces:** Key terms identified
4. **Closing:** Centered END block with $\square$

### Proof with Superscript Citations

```latex
\textit{Proof.} We apply the definition of conditional probability. First, define:
\begin{flalign}
\text{(Q1Aa.20)}\qquad & p(x_i \mid \mu) := \sum_{h=1}^K p(x_i, h \mid \mu), && \text{[DEF--MarginalX]} \notag
\end{flalign}

Then:
\begin{align}
p(z_i=k\mid x_i,\mu)
&\stackrel{\text{[DEF--CompleteConditional]}}{=} \frac{p(x_i, z_i=k \mid \mu)}{p(x_i \mid \mu)}\\
&\stackrel{\text{[DEF--MarginalX]}}{=} \frac{p(x_i,k\mid\mu)}{\underbrace{\sum_{h=1}^K p(x_i,h\mid\mu)}_{\text{by [DEF--MarginalX]}}}.
\end{align}
```

### Multi-Step Proof

```latex
\textit{Proof.} The derivation proceeds in three steps.

\textbf{Step 1: Factor the joint.} By [LEM--Q1Aa--L2]:
\begin{align}
p(x_i,k\mid\mu)
&\stackrel{\text{[LEM--Q1Aa--L2]}}{=} p(x_i\mid z_i=k,\mu) \cdot p(z_i=k\mid\mu).
\end{align}

\textbf{Step 2: Apply model assumptions.} By [ASSUMP--ModelSpec]:
\begin{align}
p(x_i\mid z_i=k,\mu)
&\stackrel{\text{[ASSUMP--ModelSpec]}}{=} \underbrace{\phi(x_i; \mu_k, \sigma_k^2)}_{\text{Gaussian likelihood}},\\
p(z_i=k\mid\mu)
&\stackrel{\text{[ASSUMP--ModelSpec]}}{=} \underbrace{\frac{1}{K}}_{\text{uniform prior}}.
\end{align}

\textbf{Step 3: Combine.} Substituting:
\begin{align}
p(x_i,k\mid\mu)
&\stackrel{\text{Steps 1,2}}{=} \phi(x_i; \mu_k, \sigma_k^2) \cdot \frac{1}{K}.
\end{align}
```

### Proof by Cases

```latex
\textit{Proof.} We consider two cases.

\textbf{Case 1:} $N_{k,-i} = 0$ (empty cluster). Then:
\begin{align}
p(x_i \mid D_{k,-i})
&\stackrel{\text{empty product}}{=} \int_{\mathbb{R}} \underbrace{\phi(x_i; \mu_k, \sigma_k^2)}_{\text{likelihood}} \cdot \underbrace{\phi(\mu_k; m_0, \tau_0^2)}_{\text{prior}} \, d\mu_k\\
&\stackrel{\text{[LEM--GaussianConvolution]}}{=} \phi(x_i; m_0, \sigma_k^2 + \tau_0^2).
\end{align}

\textbf{Case 2:} $N_{k,-i} \geq 1$ (nonempty cluster). [Similar derivation]
```

### Avoid After-the-Fact Explanations

**❌ WRONG:**
```latex
\begin{flalign}
\text{(Q1Ab.22)}\qquad & \prod_{i\in I_k}\mathcal{N}(x_i;\mu_k,\sigma_k^2) && \notag \\
& \qquad = \prod_{i\in I_k}(2\pi\sigma_k^2)^{-1/2} \cdot \prod_{i\in I_k}\exp\left(-\frac{(x_i-\mu_k)^2}{2\sigma_k^2}\right) && \notag \\
& \qquad = (2\pi\sigma_k^2)^{-N_k/2} \cdot \exp\left(\sum_{i\in I_k}\left(-\frac{(x_i-\mu_k)^2}{2\sigma_k^2}\right)\right). && \notag
\end{flalign}

The second equality uses $\prod c^{a_i} = c^{\sum a_i}$ and $\prod \exp(b_i) = \exp(\sum b_i)$.
```

**✅ CORRECT:**
```latex
\textit{Proof.} We expand each Gaussian density, separate the product into normalizing constants
and exponentials, then recombine:

\begin{flalign}
\text{(Q1Ab.22)}\qquad & \prod_{i\in I_k}\mathcal{N}(x_i;\mu_k,\sigma_k^2) && \notag \\
& \qquad \stackrel{\text{[DEF--UniNormal]}}{=} \prod_{i\in I_k}\left[(2\pi\sigma_k^2)^{-1/2} \exp\left(-\frac{(x_i-\mu_k)^2}{2\sigma_k^2}\right)\right] && \text{[STEP--ExpandGaussian]} \notag \\
& \qquad \stackrel{\text{[AXIOM--ProdSeparate]}}{=} \prod_{i\in I_k}(2\pi\sigma_k^2)^{-1/2} \cdot \prod_{i\in I_k}\exp\left(-\frac{(x_i-\mu_k)^2}{2\sigma_k^2}\right) && \text{[STEP--SeparateProduct]} \notag \\
& \qquad \stackrel{\text{[AXIOM--ProdPower],[AXIOM--ProdExp]}}{=} (2\pi\sigma_k^2)^{-N_k/2} \cdot \exp\left(\sum_{i\in I_k}\left(-\frac{(x_i-\mu_k)^2}{2\sigma_k^2}\right)\right). && \text{[STEP--CollapseProducts]} \notag
\end{flalign}
```

**Key principle:** Use `\stackrel` to cite axioms/rules *above* each equality, not in afterthought paragraphs.

### Introduce Each Lemma

**Always state what will be proven before the lemma box:**

**❌ WRONG:**
```latex
\begin{center}
\textbf{BEG--LEM--Q1Ab--L2}
\end{center}

\begin{flalign}
\text{(Q1Ab.L2)}\qquad &
\boxed{\prod_{i\in I_k}\mathcal{N}(x_i;\mu_k,\sigma_k^2) = ...} && \text{[LEM--Q1Ab--L2]} \notag
\end{flalign}
```

**✅ CORRECT:**
```latex
To proceed, we express the product of Gaussian likelihoods in a single exponential form
by combining the normalizing constants and exponents:

\begin{center}
\textbf{BEG--LEM--Q1Ab--L2}
\end{center}

\begin{flalign}
\text{(Q1Ab.L2)}\qquad &
\boxed{\prod_{i\in I_k}\mathcal{N}(x_i;\mu_k,\sigma_k^2) = ...} && \text{[LEM--Q1Ab--L2]} \notag
\end{flalign}
```

---

## Equation Justification

### Superscript Citations

**Always use `\stackrel` for justifications:**

```latex
\begin{align}
f(x)
&\stackrel{\text{[DEF--Function]}}{=} g(x) + h(x)\\
&\stackrel{\text{[LEM--Additivity]}}{=} \int_0^x g'(t) \, dt + h(x)\\
&\stackrel{\text{substitute}}{=} F(x) + h(x).
\end{align}
```

### Break Multi-Step Equalities

**Never apply multiple definitions/axioms in a single step:**

**❌ WRONG:**
```latex
\begin{flalign}
\text{(Q1Ab.51)}\qquad & m_k^\star := \frac{b_k}{a_k} \stackrel{\text{[DEF--PrecWeightedMean],[DEF--PostPrecision]}}{=} \frac{\frac{m_0}{\tau_0^2}+\frac{S_k^{(1)}}{\sigma_k^2}}{\frac{1}{\tau_0^2}+\frac{N_k}{\sigma_k^2}}. && \text{[DEF--PostMean]} \notag
\end{flalign}
```

**✅ CORRECT:**
```latex
\begin{flalign}
\text{(Q1Ab.51)}\qquad & m_k^\star := \frac{b_k}{a_k} && \notag \\
& \qquad \stackrel{\text{[DEF--PrecWeightedMean]}}{=} \frac{\frac{m_0}{\tau_0^2}+\frac{S_k^{(1)}}{\sigma_k^2}}{a_k} && \text{[STEP--SubstBk]} \notag \\
& \qquad \stackrel{\text{[DEF--PostPrecision]}}{=} \frac{\frac{m_0}{\tau_0^2}+\frac{S_k^{(1)}}{\sigma_k^2}}{\frac{1}{\tau_0^2}+\frac{N_k}{\sigma_k^2}}. && \text{[DEF--PostMean]} \notag
\end{flalign}
```

### Multiple Justifications (When Unavoidable)

For multiple citations in one step (use sparingly):

```latex
\begin{align}
p(z_i,k\mid\mu)
&\stackrel{\substack{\text{[LEM--L2]}\\[2pt]\text{[ASSUMP--Model]}}}{=} \phi(x_i;\mu_k,\sigma_k^2) \cdot \tfrac{1}{K}.
\end{align}
```

### Underbrace Annotations

**Use underbraces to identify key terms:**

```latex
\begin{align}
p(x_i,k\mid\mu)
= \underbrace{p(x_i\mid z_i=k,\mu)}_{\text{likelihood}} \cdot \underbrace{p(z_i=k\mid\mu)}_{\text{prior}}.
\end{align}
```

**Complex example:**

```latex
\begin{align}
\int_{\mathbb{R}} \phi(x_i; \mu_k, \sigma_k^2) \, \phi(\mu_k; m_0, \tau_0^2) \, d\mu_k
&\stackrel{\text{[LEM--GaussConv]}}{=} \phi\Big(x_i; \underbrace{m_0}_{\text{prior mean}}, \underbrace{\sigma_k^2 + \tau_0^2}_{\text{total variance}}\Big).
\end{align}
```

### Avoid Right-Aligned Citations

**❌ WRONG:**
```latex
\begin{align}
p(z_i=k\mid x_i,\mu) = \frac{p(x_i,k\mid\mu)}{p(x_i\mid\mu)}. \quad\text{by [DEF--X],[DEF--Y]}
\end{align}
```

**✅ CORRECT:**
```latex
\begin{align}
p(z_i=k\mid x_i,\mu)
&\stackrel{\text{[DEF--X]}}{=} \frac{p(x_i,k\mid\mu)}{p(x_i\mid\mu)}\\
&\stackrel{\text{[DEF--Y]}}{=} \frac{p(x_i,k\mid\mu)}{\sum_{h=1}^K p(x_i,h\mid\mu)}.
\end{align}
```

---

## Symbol Definitions

### Universal Requirement

**Every symbol must be defined before first use:**

```latex
\begin{flalign}
\text{(Q1Aa.11)}\qquad & \land \quad \text{denotes logical conjunction (AND)}, && \text{[DEF--LogicalAND]} \notag
\end{flalign}

\begin{flalign}
\text{(Q1Aa.12)}\qquad & \forall \quad \text{denotes universal quantifier (for all)}, && \text{[DEF--UniversalQuantifier]} \notag
\end{flalign}

\begin{flalign}
\text{(Q1Aa.13)}\qquad & \iff \quad \text{denotes logical equivalence (if and only if)}, && \text{[DEF--LogicalIFF]} \notag
\end{flalign}

\begin{flalign}
\text{(Q1Aa.15)}\qquad & \mid \quad \text{denotes conditioning (given that)}, && \text{[DEF--ConditionalBar]} \notag
\end{flalign}
```

### Common Symbols Checklist

| Symbol | Must Define | Example Label |
|--------|-------------|---------------|
| ℕ, ℤ, ℝ, ℂ | ✓ | `[DEF--NaturalNumbers]` |
| ∈, ∉, ⊆, ⊂ | ✓ | `[DEF--ElementOf]` |
| ∧, ∨, ¬, ⟹, ⟺ | ✓ | `[DEF--LogicalAND]` |
| ∀, ∃, ∃! | ✓ | `[DEF--UniversalQuantifier]` |
| ∑, ∏, ∫ | Context | Often implicit, define if used symbolically |
| p(·), E[·], Var[·] | ✓ | `[DEF--ProbabilityNotation]` |
| \|, :, ; | Context | Define when used as operators |
| ×, ⊗, ⊕ | ✓ | `[DEF--CartesianProduct]` |

### Index Notation

```latex
\begin{flalign}
\text{(Q1Aa.4)}\qquad & \{1{:}N\} := \{1, 2, \ldots, N\} \quad \text{(index set notation)}, && \text{[DEF--IndexSetNotation]} \notag
\end{flalign}

\begin{flalign}
\text{(Q1Aa.9)}\qquad & \mu_{1{:}K} := (\mu_1, \mu_2, \ldots, \mu_K) \quad \text{(tuple notation)}, && \text{[DEF--TupleNotation]} \notag
\end{flalign}
```

---

## External Citations

### Inline Citation at First Use

**Cite external theorems immediately when first invoked:**

```latex
\begin{flalign}
\text{(Q1Aa.AX1)}\qquad &
\boxed{
\begin{aligned}
&\text{Given premeasure } \mu_0 \text{ on semiring } \mathcal{S},\\
&\exists! \text{ measure } \mu \text{ on } \sigma(\mathcal{S}) \text{ extending } \mu_0.
\end{aligned}
} && \text{[AX--CaratheodoryExtension]} \notag
\end{flalign}

\textbf{External citation for [AX--CaratheodoryExtension]:} Rudin, W. (1987), \textit{Real and Complex Analysis}, 3rd ed., McGraw-Hill, Theorem 1.14; or Billingsley, P. (1995), \textit{Probability and Measure}, 3rd ed., Wiley, Theorem 11.6.
```

### Citation Format

**Standard format:**
```
AuthorLastName, FirstInitial. (Year), \textit{Title}, Edition, Publisher, Theorem/Section X.Y.
```

**Examples:**
- Rudin, W. (1987), \textit{Real and Complex Analysis}, 3rd ed., McGraw-Hill, Theorem 6.10.
- Billingsley, P. (1995), \textit{Probability and Measure}, 3rd ed., Wiley, Theorem 32.2.
- Murphy, K. (2012), \textit{Machine Learning: A Probabilistic Perspective}, MIT Press, §2.4.

### Never Delay Citations

**❌ WRONG:**
```latex
[Proof uses Radon-Nikodym theorem]
...
[100 lines later]
\textbf{External axioms invoked.} The derivation relies on the Radon-Nikodym theorem...
```

**✅ CORRECT:**
```latex
\textit{Proof.} We apply the Radon-Nikodym theorem:

\begin{flalign}
\text{(External)}\qquad &
\boxed{M \ll N \Rightarrow \exists f: M(A) = \int_A f \, dN} && \text{[AX--RadonNikodym]} \notag
\end{flalign}

\textbf{External citation:} Rudin (1987), Theorem 6.10.

By [AX--RadonNikodym], there exists a density...
```

### Motivate External Axioms

**Always provide motivation before stating external axioms:**

**❌ WRONG:**
```latex
These assumptions define a Gaussian mixture model. The Radon-Nikodym theorem (Rudin 1987)...
```

**✅ CORRECT:**
```latex
These assumptions define a Gaussian mixture model.

\textbf{Foundational justification.} To ensure that the conditional probability densities
$p(z_i=k \mid x_i,\mu)$ are well-defined in a measure-theoretic sense, we invoke the
Radon-Nikodym theorem. This theorem guarantees that when one probability measure is
absolutely continuous with respect to another, a density exists.

\textbf{External axiom.} The Radon-Nikodym theorem (Rudin 1987, Theorem 6.10):

\begin{flalign}
\text{(Q1Aa.AX1)}\qquad &
\boxed{\text{If }\nu \ll \mu\text{ on }(\Omega,\mathcal{F}),\text{ then }\exists f:\Omega\to[0,\infty)} && \text{[AXIOM--RadonNikodym]} \notag
\end{flalign}

This theorem justifies the existence of all conditional densities used in our derivation.
```

### Connect Axiom References to Usage

**When referencing axioms from earlier sections, specify where they will be used:**

**❌ WRONG:**
```latex
\textbf{Basic mathematical axioms.} We reference the fundamental algebraic axioms [AXIOM--ProdSeparate],
[AXIOM--ProdPower], [AXIOM--ProdExp], [AXIOM--Distrib], stated in Question 1(a).
```

**✅ CORRECT:**
```latex
\textbf{Referenced axioms.} This derivation uses the fundamental algebraic and probability axioms
[AXIOM--ProdSeparate], [AXIOM--ProdPower], [AXIOM--ProdExp], [AXIOM--Distrib], [AXIOM--Binomial],
[AXIOM--SumDistrib], [AXIOM--CommutAdd], and [AXIOM--RatioCancellation] stated in Question 1(a),
which are invoked in Lemmas 2, 3, and 5 below to manipulate products and sums of Gaussian densities.
```

**Similarly for notation:**

**❌ WRONG:**
```latex
\textbf{Proportionality notation.} We use $F \propto_{\mu_k} G$ to mean $F$ and $G$ differ
only by a constant independent of $\mu_k$. This formalizes the concept of equality up to normalization.
```

**✅ CORRECT:**
```latex
\textbf{Proportionality notation.} We use $F \propto_{\mu_k} G$ to mean $F$ and $G$ differ
only by a constant independent of $\mu_k$. We use this notation in Lemma 1 to derive the posterior
up to its normalizing constant, which we then compute explicitly in Lemma 7.
```

**Key principle:** Don't make abstract statements about what tools exist. State when and where they'll be applied, creating forward references that help readers understand the narrative structure.

---

## Verbal-Mathematical Pairing

### Core Principle

**Every verbal statement must have an immediate mathematical equivalent.**

**❌ WRONG:**
```latex
This lemma expresses the conditional as a normalized ratio; normalization ensures the probabilities sum to one.
```

**✅ CORRECT:**
```latex
This lemma expresses the conditional as a normalized ratio:
\begin{align}
p(z_i=k\mid x_i,\mu) = \frac{w_k}{\sum_{h=1}^K w_h}.
\end{align}

The normalization ensures the probabilities sum to one:
\begin{align}
\sum_{k=1}^K p(z_i=k\mid x_i,\mu) = 1.
\end{align}
```

### Interpretation Sections

After technical derivations, provide interpretation with mathematical pairing:

```latex
\textbf{Interpretation of [RESULT--Q1Aa].} The conditional probability $p(z_i = k \mid x_i, \mu)$ is proportional to the likelihood:
\begin{align}
p(z_i = k \mid x_i, \mu) \propto \phi(x_i; \mu_k, \sigma_k^2).
\end{align}

The normalization constant:
\begin{align}
Z_i := \sum_{h=1}^K \phi(x_i; \mu_h, \sigma_h^2)
\end{align}
ensures the distribution is valid:
\begin{align}
\sum_{k=1}^K p(z_i = k \mid x_i, \mu) = 1.
\end{align}

Under uniform priors $\pi_k = 1/K$, the posterior is proportional solely to the likelihood ratio, meaning:
\begin{align}
\frac{p(z_i = k \mid x_i, \mu)}{p(z_i = j \mid x_i, \mu)} = \frac{\phi(x_i; \mu_k, \sigma_k^2)}{\phi(x_i; \mu_j, \sigma_j^2)}.
\end{align}
```

### Technical Terms

**Use italics, not quotes:**

**❌ WRONG:**
```latex
The phrase "complete conditional" refers to...
The term "fully normalized categorical distribution" means...
```

**✅ CORRECT:**
```latex
The term \textit{complete conditional} refers to the conditional distribution of one variable given all other variables in the model:
\begin{flalign}
\text{(Q1Aa.18)}\qquad & p(z_i = k \mid x_i, \mu) := \text{conditional PMF of } z_i \text{ given } (x_i, \mu_{1{:}K}), && \text{[DEF--CompleteConditional]} \notag
\end{flalign}

A \textit{fully normalized categorical distribution} on $\{1{:}K\}$ is defined by a PMF satisfying:
\begin{flalign}
\text{(Q1Aa.19)}\qquad & \pi_k \geq 0 \, \forall k \in \{1{:}K\} \land \sum_{k=1}^K \pi_k = 1, && \text{[DEF--CategoricalDistribution]} \notag
\end{flalign}
```

---

## Common Pitfalls

### Ambiguous References

**❌ WRONG:**
```latex
With these definitions, we state the **GOAL**:
\textbf{Final Result.} Combining the lemmas, we have established:
```

**✅ CORRECT:**
```latex
\textbf{Statement of \textup{[GOAL--Q1Aa]}.}
\textbf{Final result for Question 1, Part A, question (a).}
```

### Missing Definitions

**❌ WRONG:**
```latex
Let $\mu \in \mathbb{R}^K$ be the parameter vector.
```

**✅ CORRECT:**
```latex
\begin{flalign}
\text{(Q1Aa.6)}\qquad & \mathbb{R} := \text{set of real numbers}, && \text{[DEF--RealNumbers]} \notag
\end{flalign}

\begin{flalign}
\text{(Q1Aa.7)}\qquad & \mathbb{R}^K := \underbrace{\mathbb{R} \times \cdots \times \mathbb{R}}_{K \text{ times}}, && \text{[DEF--RealVectorSpace]} \notag
\end{flalign}

\begin{flalign}
\text{(Q1Aa.10)}\qquad & \mu := (\mu_1, \ldots, \mu_K) \in \mathbb{R}^K \quad \text{(parameter vector)}, && \text{[DEF--ParameterVector]} \notag
\end{flalign}
```

### Unjustified Steps

**❌ WRONG:**
```latex
\begin{align}
p(x,y) &= p(x)p(y\mid x)\\
       &= p(x)p(y)
\end{align}
```

**✅ CORRECT:**
```latex
\begin{align}
p(x,y)
&\stackrel{\text{[DEF--ChainRule]}}{=} p(x)p(y\mid x)\\
&\stackrel{\text{[ASSUMP--Independence]}}{=} p(x)p(y).
\end{align}
```

### Overfull Hbox

**Long equations must be broken:**

**❌ WRONG:**
```latex
\begin{align}
p(x_i \mid D_{k,-i}) = (2\pi\sigma_k^2)^{-N_k/2}\Big(\frac{\sigma_k^2}{N_k\tau_0^2+\sigma_k^2}\Big)^{1/2}\exp\Big(-\frac{Q_k}{2\sigma_k^2}-\frac{N_k(\bar{x}_k-m_0)^2}{2(\sigma_k^2+N_k\tau_0^2)}\Big)
\end{align}
```

**✅ CORRECT:**
```latex
\begin{align}
p(x_i \mid D_{k,-i})
&= (2\pi\sigma_k^2)^{-N_k/2}\Big(\frac{\sigma_k^2}{N_k\tau_0^2+\sigma_k^2}\Big)^{1/2}\\
&\quad \times \exp\Big(-\frac{Q_k}{2\sigma_k^2}-\frac{N_k(\bar{x}_k-m_0)^2}{2(\sigma_k^2+N_k\tau_0^2)}\Big).
\end{align}
```

### Inconsistent Notation

**Maintain consistency throughout:**

**❌ WRONG:**
```latex
% Sometimes:
\mu_{1:K}
% Other times:
\mu^{(1:K)}
% Or:
\boldsymbol{\mu}
```

**✅ CORRECT:**
```latex
% Pick one and stick with it:
\mu_{1:K}  % everywhere
```

---

## Complete Examples

### Full Encoding Section

```latex
\paragraph{Answer.}

\textbf{Encoding the problem statement into mathematical notation.}

The original problem statement reads:

\begin{quote}
``Derive the posterior distribution $p(\theta \mid \mathcal{D})$ and write it in closed form.''
\end{quote}

We encode this systematically by defining every symbol.

\textbf{Foundation: Parameter and data spaces.}

\begin{flalign}
\text{(Sec2.1)}\qquad & \Theta := \text{parameter space}, && \text{[DEF--ParameterSpace]} \notag
\end{flalign}

\begin{flalign}
\text{(Sec2.2)}\qquad & \theta \in \Theta \quad \text{(parameter of interest)}, && \text{[DEF--Parameter]} \notag
\end{flalign}

\begin{flalign}
\text{(Sec2.3)}\qquad & \mathcal{D} := \{x_1, \ldots, x_N\} \quad \text{(observed dataset)}, && \text{[DEF--Dataset]} \notag
\end{flalign}

\begin{flalign}
\text{(Sec2.4)}\qquad & p(\theta \mid \mathcal{D}) := \text{posterior density of } \theta \text{ given } \mathcal{D}, && \text{[DEF--Posterior]} \notag
\end{flalign}

\textbf{Closed form} means expressible as a finite combination of elementary functions:
\begin{flalign}
\text{(Sec2.5)}\qquad & \text{Elementary functions} := \{\text{polynomials, exp, log, trig, ...}\}, && \text{[DEF--ElementaryFunctions]} \notag
\end{flalign}

\textbf{Statement of \textup{[GOAL--Sec2]}.}

With these definitions, we state the goal:
\begin{flalign}
\text{(Sec2.GOAL)}\qquad &
\boxed{
\text{Derive } p(\theta \mid \mathcal{D}) \text{ in closed form using elementary functions}
} && \text{[GOAL--Sec2]} \notag
\end{flalign}
```

### Full Lemma with Proof

```latex
\begin{center}
\textbf{BEG--LEM--Sec2--BayesRule}
\end{center}

\begin{flalign}
\text{(Sec2.L1)}\qquad &
\boxed{
p(\theta \mid \mathcal{D}) = \frac{p(\mathcal{D} \mid \theta) \, p(\theta)}{p(\mathcal{D})}
} && \text{[LEM--Sec2--BayesRule]} \notag
\end{flalign}

\textit{Proof.} We apply the definition of conditional probability. Define:

\begin{flalign}
\text{(Sec2.6)}\qquad & p(\theta, \mathcal{D}) := \text{joint density of parameter and data}, && \text{[DEF--JointDensity]} \notag
\end{flalign}

\begin{flalign}
\text{(Sec2.7)}\qquad & p(\mathcal{D}) := \int_{\Theta} p(\mathcal{D}, \theta) \, d\theta \quad \text{(marginal likelihood)}, && \text{[DEF--MarginalLikelihood]} \notag
\end{flalign}

By the definition of conditional density:
\begin{align}
p(\theta \mid \mathcal{D})
&\stackrel{\text{[DEF--Posterior]}}{:=} \frac{p(\theta, \mathcal{D})}{p(\mathcal{D})}\\
&\stackrel{\text{chain rule}}{=} \frac{p(\mathcal{D} \mid \theta) \, p(\theta)}{p(\mathcal{D})}\\
&\stackrel{\text{identify}}{=} \frac{\overbrace{p(\mathcal{D} \mid \theta)}^{\text{likelihood}} \cdot \overbrace{p(\theta)}^{\text{prior}}}{\underbrace{p(\mathcal{D})}_{\text{evidence}}}.
\end{align}

This is Bayes' rule.

\begin{center}
\textbf{END--LEM--Sec2--BayesRule} $\square$
\end{center}
```

### External Theorem Usage

```latex
We now invoke an external result. Define absolute continuity:

\begin{flalign}
\text{(Sec3.8)}\qquad & M \ll N \quad :\Longleftrightarrow \quad \forall A, \, (N(A) = 0 \Rightarrow M(A) = 0), && \text{[DEF--AbsoluteContinuity]} \notag
\end{flalign}

\begin{center}
\textbf{BEG--AX--RadonNikodym} (External Axiom)
\end{center}

\begin{flalign}
\text{(External)}\qquad &
\boxed{
\begin{aligned}
&\text{If } M, N \text{ are $\sigma$-finite measures on } (\mathsf{X}, \mathcal{F}) \text{ with } M \ll N,\\
&\text{then } \exists \, f: \mathsf{X} \to [0,\infty) \text{ measurable such that}\\
&M(A) = \int_A f \, dN \quad \forall A \in \mathcal{F}.
\end{aligned}
} && \text{[AX--RadonNikodym]} \notag
\end{flalign}

\textbf{External citation for [AX--RadonNikodym]:} Rudin, W. (1987), \textit{Real and Complex Analysis}, 3rd ed., McGraw-Hill, Theorem 6.10; or Billingsley, P. (1995), \textit{Probability and Measure}, 3rd ed., Wiley, Theorem 32.2.

\begin{center}
\textbf{END--AX--RadonNikodym} (external, no proof)
\end{center}

We apply [AX--RadonNikodym] to our setting. Since $P_{X,\theta} \ll \lambda \otimes \#$ by [ASSUMP--AbsCont], there exists a Radon-Nikodym derivative:
\begin{align}
p(x, \theta)
&\stackrel{\text{[AX--RadonNikodym]}}{:=} \frac{dP_{X,\theta}}{d(\lambda \otimes \#)}(x, \theta).
\end{align}
```

---

## Compliance Status

### Project Report Compliance Summary

**Date:** 2025-10-20
**Document:** reports/latex/template/report.tex
**Total Pages:** 97 (including all derivations)

### Issues Addressed

#### ✅ Lemma Introductions (5 fixed)
- Q1Aa-L2, Q1Ab-L7, Q1Ab-L5, Q2Aa-L2, Q2Aa-L3
- All lemmas now have proper introductions explaining what will be proven

#### ✅ Parenthetical Notation (Removed)
- Q1Aa.1: Changed from inline "(set of natural numbers)" to connecting text
- All definitions now use proper separate definitions or connecting text

#### ✅ Technical Terms (Fixed)
- Changed "``regular''" to "\textit{regular}" for technical terms
- All technical terms now use italics instead of quotes

#### ✅ Structural Elements (Verified)
- All lemmas use centered BEG/END blocks
- All proofs end with $\square$ symbol
- Numbering follows hierarchical scheme QnPs.#
- All equations use `\stackrel` for justifications

#### ✅ Symbol Definitions (Verified)
- All symbols (ℕ, ℝ, ∈, ∧, ∨, ⟹, ⟺, ∀, ∃, |, etc.) defined before first use
- Definitions follow proper progression order

#### ✅ External Citations (Verified)
- External theorems cited immediately when first invoked
- Proper bibliographic information included
- Motivations provided before stating external axioms

### Compilation Status

✅ **Document compiles successfully**
- Output: report.pdf (97 pages, 551.6 KB)
- No LaTeX errors
- Only cosmetic warnings (overfull hbox) which are acceptable
- All mathematical content renders correctly

### Checklist Status

- [x] Every symbol defined before first use
- [x] Equation numbers: (ID) left, [LABEL] right, using `\notag`
- [x] All lemmas have BEG/END blocks (centered)
- [x] All equalities justified with `\stackrel`
- [x] Key terms identified with underbraces
- [x] No parenthetical notation in definitions
- [x] Technical terms in italics, not quotes
- [x] Every verbal statement paired with math
- [x] External citations at first use, not delayed
- [x] Specific references ([GOAL--Q1Aa], not "the GOAL")
- [x] No critical overfull hbox warnings
- [x] Consistent notation throughout
- [x] QED boxes ($\square$) on all proved results

### Conclusion

The project's LaTeX report has been systematically reviewed and updated to achieve full compliance with this mathematical rigor style guide. All critical formatting issues have been addressed, and the document now meets the highest standards for rigorous mathematical writing.

---

**END OF STYLE GUIDE**

*This document consolidates both the complete Mathematical Rigor Style Guide and the Compliance Report. Use this as the single source of truth for all mathematical LaTeX writing in this project.*
