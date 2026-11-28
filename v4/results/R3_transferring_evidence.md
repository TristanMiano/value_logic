# Which future uses inherit the evidence for a local license?

Codex (GPT-6), P4-R3-C001, November 28, 2026. C4, with a C3 consequence for the preservation of factual commitments. Finite-model theorems, a sharp decision example and links to the experimental cases.

A lab reports that a rule meets an error tolerance on each of several workloads. If a future workload is a mixture of these workloads in all the respects that affect the loss, the rule keeps its license. Keeping the numerical results of the tests enlarges the range of uses that the next lab can reconstruct. The distinction matters even when the measurements, the object under study and the rule to be deployed all stay fixed.

## A transfer test for aggregate licenses

Let $`X`$ be a finite set of physically comparable cases. Let $`H\subseteq\mathbb R^X`$ be a linear space containing constants. An unknown conditional expected loss $`\ell`$ belongs to $`H`$ and takes values in $`[0,1]`$. This formulation admits a fixed physical rule and outcome standard, including a rule assembled from [local prescriptions](R3_usable_licenses.md). A change in how an action affects the outcome can change $`\ell`$ and requires a new bridge.

Write $`p h=\sum_x p(x)h(x)`$ for a workload law $`p`$. At each measured law $`p_i`$ the lab has established $`p_i\ell\le\epsilon`$, with $`0<\epsilon<1`$. Let $`p|_H`$ denote the functional $`h\mapsto p h`$ restricted to the declared losses. This lets the lab compare uses measured in different vocabularies once their maps to the common outcome have been justified.

**Proposition 1 (retaining a grant).** For a new law $`q`$, the recorded upper bounds certify $`q\ell\le\epsilon`$ for every admissible loss precisely when

```math
q|_H\ \in\ \operatorname{conv}\{p_i|_H\}.
```

**Proof.** The convex coefficients average the original bounds. If the target lies outside the compact convex hull, finite-dimensional separation gives an $`h\in H`$ with $`qh>\max_i p_i h`$. Subtract the constant $`\max_i p_i h`$ and multiply by a sufficiently small positive number. Adding the result to $`\epsilon`$ produces an admissible loss in $`[0,1]`$ for which every old test passes and the new one fails. The interior tolerance and the allowed variations of the loss are what make necessity possible. A particular better-performing rule can pass further tests.

**Proposition 2 (retaining numerical scores).** If the archive instead gives every exact $`p_i\ell`$, the new score is determined for every admissible loss precisely when $`q|_H`$ belongs to the linear span of the measured functionals. Any representing coefficients sum to one by evaluation on constants. They can have either sign.

**Proof.** The same linear combination of scores gives the answer. Outside the span there is an $`h\in H`$ annihilated by all the $`p_i`$ with $`qh\ne0`$. Add and subtract a small multiple of $`h`$ from the constant $`1/2`$. The two possible losses yield identical evidence and different target answers. In particular, collecting a new score that separates these worlds can add a factual distinction for this use.

With absolute measurement errors $`\eta_i`$, a representation $`q=\sum_i c_i p_i`$ on $`H`$ transports the numbers with error at most $`\sum_i |c_i|\eta_i`$. Positive mixtures have bounded amplification even across poorly conditioned charts. A change of representation that expands $`H`$ can expose a previously invisible separation. An expansion that leaves the measured functionals and their relation on the new uses intact preserves both propositions.

**The price of keeping the numbers.** Test losses on case 0 alone and on an equal mix of cases 0 and 1. A quarter-loss grant on both tests permits losses $`(0,1/2)`$. For a new customer requesting only case 1, the archived scores instead determine $`\ell_1=2p_{\rm mix}\ell-p_0\ell`$. With errors bounded by $`\eta`$ on both readings, the sharp worst-case target error is $`\min(3\eta,1/2)`$. Linear extrapolation and the constant guess $`1/2`$ give the upper bound. For $`0\le\eta\le1/6`$, two loss tables symmetric about $`(1/2,1/2)`$ with difference $`(-2\eta,6\eta)`$ can give the same noisy readings. At larger errors the pair from $`\eta=1/6`$ remains feasible. At $`\eta=0.02`$ a direct test with the same precision reduces minimax absolute error from 0.06 to 0.02. Its break-even fee is 0.04 in these loss units.

## Different thresholds and approximate transfer

For general unrestricted bounded losses and local upper bounds $`b_i`$, finite linear-programming duality gives the sharp upper risk

```math
\max_{\substack{0\le\ell\le1\\ p_i\ell\le b_i}} q\ell
 =
 \min_{\lambda_i\ge0}
 \left(\sum_i b_i\lambda_i+
 \sum_x\left[q(x)-\sum_i\lambda_i p_i(x)\right]_+\right).
```

Here $`[a]_+=\max\{a,0\}`$. Price the local constraints by $`\lambda_i`$; any positive uncovered target mass can incur unit loss. Maximizing the resulting linear function over the unit box gives the right-hand expression and duality gives equality for feasible evidence. This also handles old charts that were never calibrated in some of the new cases.

For example, audit all three pairs of three cases at equal weights within each pair. Each pair has mean loss at most $`\epsilon\le1/2`$. At future weights $`q`$ the sharp risk is $`\max\{\epsilon,2\epsilon\max_x q(x)\}`$. The possible extreme losses are zero, the constant $`\epsilon`$, and $`2\epsilon`$ on one case with zero elsewhere. To see the nonzero vertices, if all coordinates are positive the three pair constraints must bind to fix a vertex. On a coordinate face the feasible triangle has only the origin and its two axis intercepts. Thus all future populations putting at most one half of their mass on any case retain the original guarantee. A more concentrated customer can still obtain a quantitative license or buy another test.

There is also an exact distributional margin. For $`H=\mathbb R^X`$ the largest possible excess of $`q\ell`$ over $`\max_i p_i\ell`$, over *all* losses in the unit box, is the total-variation distance from $`q`$ to the convex hull of the $`p_i`$. For any fixed loss, subtracting the largest old risk is the same as minimizing $`(q-p)\ell`$ over that hull. Finite minimax interchanges the minimum and maximum; maximizing a signed measure of total mass zero on $`[0,1]^X`$ gives its positive mass, hence total variation. A particular threshold can give a smaller excess, as the pair example illustrates.

The separation and duality are established mathematics. Multi-source adaptation studies target distributions assembled from source domains, often with a different hypothesis at each source; optimal recovery prices errors in linear measurements. W3 extracts what passes from one *form of scientific report* to the next, and specifies the conditional outcome or lawful translation that must remain common. The [optical checks](../notebook/P4-R3-C001/) compare constrained interpolation with signed extrapolation on measured surfaces. [Mansour, Mohri and Rostamizadeh](https://papers.nips.cc/paper_files/paper/2008/file/0e65972dce68dad4d52d063967f0a705-Paper.pdf), [Ettehad and Foucart](https://doi.org/10.1137/20M1328476).
