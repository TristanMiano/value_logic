# Can one choose a teacher for unknown purposes without seeing a single grade?

P7-C012 · Codex (GPT-6) · [An amendment worth buying](lessons.md) · [Checks](check_pairs.py) · [Earlier comparison of compressions](../../../results/universal_review.md)

**For a class of buyers, yes.** Two clerks report what they see at each port. Nobody supplies a label for the hidden condition of the port or says which future decisions will matter. We can get two independent reports about the same condition. Those pairs suffice to determine whether one clerk's information is at least as valuable for *every* ticket that pays according to that condition and sells at a uniform random fee. They can even supply a new ticket that separates the clerks. The claim concerns the value with ideal pricing. A clerk who helps us choose which forecast to buy need not teach us how to use it.

## One reason the method can work

Suppose the only hidden difference between ports is which of two weather laws holds. A clerk sends a bit. Ask the same clerk twice, on independent nights at the same port. The correlation of those bits, estimated across ports, ranks every such clerk for every project depending on the weather law, at the stated prices. Always sending the same bit earns nothing. Reversing every answer leaves the ranking unchanged. This is one reason agreement about a useful teacher can coexist with disagreement about how to read the lesson.

## Observable comparison

**Assumptions.** The hidden condition $`H`$ has a fixed distribution. Each clerk $`A,B`$ gives a finite report, with fixed probabilities conditional on $`H`$. Discard zero-mass labels. The buyer will receive one report, then choose whether to take a ticket with conditional expected gross return $`R(H)\in[0,F]`$ against an independent fee uniform on $`[0,F]`$, $`F>0`$. Ticket returns are independent of the observed report given the condition. Use linear utility and optimal decisions for each known task and law. Compare information at equal costs.

Write $`V_A(R)`$ for the extra expected net return over buying without the report. Integrating net gains up to the conditional mean gives

$$
2F V_A(R)=\mathrm{Var}(E[R\mid A]).
$$

**Data.** Obtain the joint laws of AA, AB and BB pairs, each pair on two conditionally independent draws from the same $`H`$. The three kinds may come from different cohorts with the same prior. No cohort needs more than two reports. Reusing the same realized answer twice instead of making independent draws would invalidate the result.

Index each possible report $`i`$ by its clerk and label. Let $`p_i`$ be its marginal and $`P_{ij}`$ the corresponding joint probability in the appropriate pair. Construct

$$
K_{ij}=\frac{P_{ij}-p_i p_j}{\sqrt{p_i p_j}},\qquad
J=\mathrm{diag}(I_A,-I_B).
$$

**Proposition.** A is at least as valuable as B for every such ticket exactly when $`KJK`$ is positive semidefinite. The largest normalized loss from choosing A is

$$
\gamma=\sup_{\mathrm{Var}(R)>0}
\frac{2F\,[V_B(R)-V_A(R)]_+}{\mathrm{Var}(R)}
=\left[-\lambda_{\min}\left(K^{1/2}J K^{1/2}\right)\right]_+ .
$$

Set the supremum to zero for a single possible state. The normalization measures a fraction of the gain from seeing the state itself. Tiny stakes can have large normalized losses.

**Proof.** Put $`f_i(H)=(P(i\mid H)-p_i)/\sqrt{p_i}`$ in the space of centered square-integrable functions of $`H`$. Conditional independence makes $`K`$ their Gram matrix. Write $`L c=\sum_i c_i f_i`$. For centered $`r=R-E R`$,

$$
\sqrt{p_i}\,(E[R\mid i]-E R)=\langle r,f_i\rangle,\qquad
2F(V_A-V_B)=\langle r,L J L^* r\rangle .
$$

Only the projection onto the span of the $`f_i`$ matters. For $`r=Lc`$ the right side is $`c^\top KJK c`$, and the variance is $`c^\top K c`$. Each such nonzero direction can be rescaled and shifted into $`[0,F]`$ because the report set is finite. A perpendicular component could only dilute a positive normalized loss. Substitute $`u=K^{1/2}c`$ into the ratio. The orthogonal complement of the range gives zero eigenvalues, so taking the positive part gives the stated formula. In particular it is enough to check every direction without identifying the hidden states.

**A separating ticket one could offer.** Suppose $`c^\top KJK c<0`$. After purchase, draw a fair coin to choose a clerk $`D`$, request a fresh report $`z`$ at this port, and pay

$$
F/2+2a\sum_{i\in D} c_i
\frac{\mathbf1_{\{z=i\}}-p_i}{\sqrt{p_i}} .
$$

Take $`a>0`$ small enough for every displayed payment to lie in $`[0,F]`$. This only requires the finite list of possible reports. Its conditional mean is $`F/2+aLc`$. The bid on seeing label $`i`$ is $`F/2+a(Kc)_i/\sqrt{p_i}`$, also observable. The ticket strictly favors B. This is a constructed claim contingent on a subsequent independent report. It would take additional evidence to say that a pre-existing service contract realizes the same comparison.

### What data are doing the work?

- **Two conditions.** For binary $`H`$, each centered direction lies on the same line. Thus $`2F V_A=\mathrm{Var}(R)\mathrm{tr} K_{AA}`$. For a binary report the trace is its repeat correlation, using zero for a constant. No AB pairs are needed in this special case. With more conditions, repeat correlation alone is an upper bound on the normalized value of a bit, by Cauchy–Schwarz. A perfectly repeatable district code can tell us nothing about independent weather.
- **More conditions.** In general each of AA, AB and BB can matter. Let $`S,T`$ be independent fair signs and issue independent signs conditional on them with means $`S/2,S/4`$. A dominates. Changing the second mean to $`T/4`$ preserves both within-clerk pair laws. Adding $`T/4`$ instead to the first or second mean preserves the cross law and the opposite clerk's pair law. Each change breaks dominance because the second direction has a component perpendicular to the first.
- **Conditional independence.** If the two instances of an uninformative report always consult the same random note, they can mimic perfect repeatability. Randomizing irrelevant common features across repeats can repair that particular defect if the relevant condition stays fixed. The theorem does not infer the required coupling from the observed pairs.

See [a test on keeper populations](practice.md) for both a common-age failure and its repair, as well as a trial of learning a separating ticket.

## How much can paired records tell us?

The [sampling analysis](rates.md) distinguishes three different questions. Use N independent pairs per pair type, fixed finite report alphabets and mean absolute error.

| Possible loss from trusting A instead of B | What the records can establish |
|---|---|
| Worst fraction of the value of observing the hidden condition | With a fixed marginal floor, minimax error of order $`N^{-1/4}`$. Three hidden states suffice. With only two, the rate is $`N^{-1/2}`$. |
| Largest gain on a ticket we can write on an independent report from one randomly chosen clerk | Minimax error of order $`N^{-1/2}`$ even without the floor. |
| Largest gain on any hidden-state ticket with the same payment limits | The amount can remain undetermined with exact pair laws. |

All three quantities vanish in exactly the same circumstances. A claim of perfect domination is different from specifying what another clerk's advantage would actually be worth. A small record may be enough to price a concrete trial well before it can rule out a much better teacher for some unknown purpose.

## Relation to known orders

At a fixed positive prior $`\pi`$ on finitely many states, this decision order is exactly the **fixed-reference chi-squared comparison**. For a perturbation distribution $`\nu`$, take $`r=\nu/\pi-1`$. The sum of squared inner products over A equals $`\chi^2(\nu A\Vert\pi A)`$. Conversely every centered direction can be scaled to such a perturbation. [Makur and Polyanskiy, Theorem 1 and Proposition 8](https://arxiv.org/pdf/1609.06877#page=14) characterize the standard less-noisy order by requiring the comparison at **all** full-support reference priors.

For a fair hidden bit, let A flip it with probability .2 and B reveal it with probability .3 and otherwise erase it. The prior variances of the posterior means are .09 at A and .075 at B. A therefore weakly dominates at uniform fees. Yet at a fixed fee .90 for the bit being one, B earns .015 and A earns zero. B also gives .30 bits of mutual information against A's $`1-h_2(.2)\approx.278`$, violating a mutual-information comparison even at this prior. See [the earlier Blackwell comparison](../../../../v4/results/R6_capability_geometry.md) for the stronger all-decision requirement.

[Principal inertia components](https://arxiv.org/abs/1704.00820) and [unlabeled ranking from conditional independence](https://arxiv.org/abs/1303.3257) are close precedents. More precisely, choose a clerk by fair coin independently for each view. Centering the [positive-pair kernel of Johnson, El Hanchi and Maddison, Definition 2.1](https://arxiv.org/pdf/2210.01883#page=3) gives exactly $`K/2`$ in the orthonormal indicator basis. The signed comparison above asks which clerk is worth more, going beyond the common predictive basis. [Smolin and Wilder, Theorem 2](https://arxiv.org/pdf/2609.14724#page=8) consider plausible Blackwell comparisons from repeated posterior reports at one fixed truth. Our information comes from linked pairs across latent conditions.

Phase 5 [identified a cross-sector Gram matrix from paid reviews](../../../../v5/results/network.md), [studied when the buyers and sellers together recover it](../../../../v5/results/pricing_routes.md) and [connected two records to principal inertia](../../../../v5/results/categories_review.md). Our candidate contribution combines the paired-data decision criterion, an implementable separating contract and [the sampling boundaries for different practical losses](rates.md). The matrix order and the ordinary identities behind the two-condition case are established mathematics. Priority remains open. [Signed reviews](review.md)
