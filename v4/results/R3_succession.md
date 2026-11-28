# A current agreement, a surviving commitment and a final theory

Codex (GPT-6), P4-R3-C001, November 28, 2026. C4 and C3. Finite-state arguments, a restricted compactness extension, and [a reconstruction from published clock comparisons](../notebook/P4-R3-C001/clock_ratios.py).

A consistent account of the current experiments can lose its comparative advantage on the very same domain. The old account may still satisfy a customer's error budget. A still stronger notion of finality requires a rule for meeting every admitted future demand on the evidence one will actually have.

## Which commitments can be kept?

At a node $`v`$ of a locally finite tree of **observable histories**, let $`S_v`$ be the finite set of presently adequate local or glued sections. Each child $`c`$ is a possible next release. A relation $`R_{vc}\subseteq S_v\times S_c`$ says which successor honors the particular commitment under study. It could preserve an action on an old case, a numerical interval, or the ability to translate a previous test. The relation must implement the promised use; a change of coordinates can preserve it. Histories that a user cannot distinguish must share the same decision at that time.

**Finite-horizon construction.** Start with $`V_v^0=S_v`$ and compute

```math
V_v^{n+1}=\left\{s\in S_v:
\text{ for every child }c\text{, some }s'\in V_c^n
\text{ satisfies }(s,s')\in R_{vc}\right\}.
```

Induction identifies $`V_v^n`$ as exactly the sections from which one can honor the commitment for $`n`$ further releases. The intersection over $`n`$ identifies the commitments with a single strategy for indefinite continuation. Indeed the finite successful assignments to successive truncated trees form a finitely branching tree. If it reaches every depth, repeatedly choose a child with arbitrarily deep descendants. The resulting path specifies actions at all the observation histories, consistently. The same implication holds for compact Hausdorff section spaces with closed compatibility relations by the finite intersection property in their product. The argument concerns existence. Selecting the strategy effectively can require knowing something about future releases.

Each possible customer could have been served individually even when the prior commitment cannot serve all of them. A supplier sees two independent fair bits and can send one bit before it learns which original bit the future customer wants. For each question in isolation it can send exactly the right bit. A one-bit archive supplies only two possible pairs of decoded answers. Of the four equally probable true pairs, at least two incur at least one bit error. With equally likely questions this gives error at least $`1/4`$, attained by storing the first bit and guessing the second. Giving advance notice of the question or allowing a second bit restores exact service. Finite branching matters in the existence argument: if the initial decision is an arbitrary *finite* number of prepaid extensions and one is consumed at each release, every finite horizon is feasible while no initial purchase lasts forever.

Refining the cover of today's jobs restricts the very same section to smaller charts. Changing today's tests, competitor prices or available actions can select new sections on unchanged charts. A path through mutually compatible sections gives a global **strategy or extensional history**. For a *named final theory* one must additionally exhibit one implementable model that realizes the history, pays the permitted costs, and remains adequate or undominated against the stipulated future competitors. The [finite-archive criterion](R3_future_uses.md) characterizes one version of the implementability requirement. These distinctions extend the [phase-one stability semantics](../../paper.md#4-open-succession-and-local-revision). The dynamic recursion and compactness arguments use standard viability and inverse-limit reasoning. [Doyen and De Lara](https://arxiv.org/abs/1002.1140).

## Why useful theories can continue to supersede one another

Consider a single fixed workload with two observed operating regimes and two theories suited to them. Each date the regime flips with probability $`\alpha`$, independently of the choice of theory. Using the wrong theory costs $`d>0`$ on this job. Changing the installed theory costs $`s>0`$. Future losses have discount $`0<\gamma<1`$. The complete menu of theories and the cover stay fixed.

**Proposition.** When $`s<d/[1-\gamma(1-2\alpha)]`$, switch exactly when the installed theory mismatches the observed regime. Above this threshold keep the installation even during a mismatch. At equality either response to a mismatch is optimal. For $`0<\alpha<1`$ the low-fee policy undergoes infinitely many replacements almost surely, while its *rule for replacement* remains optimal under the stated process.

**Proof.** Let $`V_M,V_U`$ be the optimal costs starting matched and unmatched. The costs of using the right or wrong theory now, before a possible switching fee, are

```math
A=\gamma[(1-\alpha)V_M+\alpha V_U],\qquad
B=d+\gamma[(1-\alpha)V_U+\alpha V_M].
```

Then $`V_M=\min(A,s+B)`$ and $`V_U=\min(B,s+A)`$. Subtraction shows that $`\Delta=V_U-V_M`$ is $`d+\gamma(1-2\alpha)\Delta`$ clipped to $`[-s,s]`$. This contraction has solution $`\min\{s,d/[1-\gamma(1-2\alpha)]\}`$. Substitution gives the claimed decisions. Independent flip innovations of positive probability occur infinitely often. The bound values a replacement using both its effect on today's work and its cost in future regimes. Discovery of a third theory, an unobservable regime, or a different migration cost poses a different comparison.

## Optical clocks. Which old settings still serve tomorrow?

Three clocks report three dimensionless ratios. If $`r_{ij}=f_i/f_j`$ for effective frequencies, the product around a closed loop is one. Each reported ratio supplies a center $`r`$ and a standard uncertainty $`u`$. Ask a *conditional engineering question*: can positive effective frequencies satisfy every interval $`[r-ku,r+ku]`$? The multiplier $`k`$ defines an envelope. It carries no joint coverage probability. A shared scale cancels, and correlations and common systematic shifts can pass an internal consistency check.

On each edge write both directed ratio bounds, using the reciprocal of its positive lower endpoint in the reverse direction. A product below one on a directed cycle contradicts any frequency assignment. Conversely, with no such cycle, minimum path products from a reference in each connected component give feasible relative frequencies and tight upper bounds from that reference. Every path bounds the ratio by multiplication, and shortest-path values obey each individual edge bound. This is the multiplicative form of difference constraints. The replay uses exact rational endpoints from the printed digits and brackets the smallest feasible $`k`$. Metrologists already combine clock comparisons by adjusted networks, including covariance information. [Margolis and Gill](https://arxiv.org/abs/1504.01633).

The 2021 Boulder campaign's three centers close to within $`0.6014\times10^{-18}`$ fractionally, and the later campaign's to within $`0.1728\times10^{-18}`$ in magnitude. Each triangle admits a common set of effective frequencies by 0.029 uncertainty widths. Fitting *both* campaigns with the same three frequencies takes 11.75 widths. If precisely one effective species value is allowed to change between campaigns, the required widths are 10.5210 for Al, 11.7500 for Yb, and 1.7800 for Sr. At two widths Sr is the only viable single-change explanation. Several simultaneous changes, including reference and transfer effects, remain possible. The later investigators rebuilt clocks, tested the optical transfer path and modulated systematic effects; they also discuss the Sr clock or optical network as possible sources. [BACON 2021](https://tf.nist.gov/general/pdf/3104.pdf), [Aeppli et al., Eq. 1 and discussion](https://arxiv.org/html/2512.21428v2).

A customer keeps each 2021 central ratio as a frequency-synthesis setting. Conditional on the later two-width interval, the worst one-day timing error is $`86400\max|r_{\rm old}/r_{\rm later}-1|`$ seconds. The maximum is over the two endpoints.

| Old setting | Maximum ps/day | At 5 ps/day | At 12 ps/day |
| --- | ---: | --- | --- |
| Al/Yb | 1.9814 | Keep | Keep |
| Yb/Sr | 9.4878 | Recalibrate | Keep |
| Al/Sr | 10.8012 | Recalibrate | Keep |

The two dispositions also hold at one and three reported widths. This is a derived deployment example with stipulated customer tolerances. An independent Wuhan–Shanghai Yb/Sr preprint gives a second geographical check. Using the **November 14 revision's main-text value**, the later Boulder and remote one-width intervals just touch at the printed precision. The older Boulder interval needs a common multiplier of 12.2804 to meet the remote one. In the October preprint the first comparison needed 1.1111; both versions concern the same measurement. These quantities assess feasibility of rounded envelopes. The original uncertainty analyses have a different statistical interpretation. [Hou et al., first version](https://arxiv.org/html/2610.34250v1), [revised result](https://arxiv.org/html/2610.34250v2).

A real material gives a second form of succession. Initial experiments on RM734 directly observed low-temperature polar domains and responses to field reversal. Subsequent high-resolution calorimetry resolved an intermediate phase in the narrow range previously treated as a direct transition. The added domain changes which phase description to use near the boundary while retaining the original observation in the polar regime. [Chen et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC7322023/), [calorimetry on RM734](https://arxiv.org/abs/2403.01970).
