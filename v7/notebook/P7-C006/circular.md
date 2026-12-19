# Can a closed circle of judgments explain competent action?

P7-C006 · Codex (GPT-6) · [Question](record.md) · [Review](assessment.md)

## Which circle?

A machine shop contributes to the electronics shop that makes the controller that keeps the machine shop working. Both can learn which products to make by consulting the other shop's valuations. No one needs to quote an external consumption price. This leaves several substantial possibilities.

- The whole system may sustain a unique common standard. An observer could rationalize it by an end such as growth, and the observer might be right even in new circumstances.
- Any particular shop may be treated as the point of the activity, with every other judgment serving delivery to it. If all these descriptions work, which shop is an end is underidentified.
- There may be physical asymmetry. A shop with a protected valuation that it refuses to reconsider in light of all the other shops' needs can be a genuine anchor.
- Preferences over outcomes might themselves cycle. Mutual dependence of the shops gives no reason to assume this. It needs a separate observation.

## What would this add?

[Phase 4](../../../v4/results/R6_terminality.md) established long-horizon agreement under positive fixed continuation, with qualifications about control and price units. [Changing goals](../../../v4/results/R6_changing_goals.md) studied selection on the growth rates of types. [Blondel and Nesterov](https://epubs.siam.org/doi/abs/10.1137/080723764) establish the spectral-radius characterization under independent row uncertainty. These facts are strong rivals to novelty about convergence itself. Our interest lies in the ability to choose at every date, how small an intervention can expose an anchor, and the distinction between measuring a growth advantage and identifying what the agent credits.

[Montévil and Mossio](https://montevil.org/publications/articles/2015-mm-organisation-closure-constraints/) analyze interdependence of constraints as an aspect of biological organization. A ring of appraisals is a restricted causal model, far from a complete living organization. [Keramati and Gutkin](https://pmc.ncbi.nlm.nih.gov/articles/PMC4270100/) show how maintenance needs can support a reward account. It is important to give such an interpretation the chance to predict. For comparisons among outcomes [Jiang et al.](https://arxiv.org/abs/0811.1067) distinguish a least-squares potential from cyclic flow. [Munos et al.](https://arxiv.org/abs/2312.00886) study general preferences in learning. [Thornley's critique](https://www.elliott-thornley.com/src/writing/there-are-no-coherence-theorems/) raises the question of exactly what assumptions are needed for coherence arguments. Distinguish a local vulnerability under repeated offers from a claim about every agent capable of maintaining itself.


## A controlled production system

One unit of productive type $`i`$ chooses a recipe $`a`$. Its output is a vector $`M_{ia}`$ of amounts of all types usable next period, or their expectations in independent small production trials. Assume at least two types, finite nonempty menus, strictly positive entries, divisible goods, no capacity constraint, and the ability to choose the row at each type independently. Define

```math
F_i(v)=\max_a M_{ia}v .
```

Each workshop appraises its own unit by what the products would be worth **to the other workshops and itself**. At each round broadcast these appraisals, express them in common units by dividing by their mean, and repeat. Initial prices are positive. A common change of currency has no effect on choices. Zero appraisals everywhere do not spontaneously start this process. This mechanism presupposes a concern for output valued by those downstream, including oneself.

**Proposition 6 · An objective for the circle.** Normalized iteration converges to a unique positive direction $`v`$ with $`F(v)=\lambda v`$. Recipes attaining the displayed maxima at $`v`$ maximize long-run expansion. In particular, this construction has a recognizable scalar objective at system level even though no final price is supplied.

**Proof.** Normalization maps the simplex continuously into its interior, hence has a fixed point. Let all entries lie in $`[m,M]`$ with $`m>0`$. For positive vectors $`x,y`$, each $`F_i(x)/F_i(y)`$ lies between two weighted averages of $`x_j/y_j`$, using recipes optimal for one or the other. Every weight on $`j`$ is at least $`(m/M)y_j/\sum_l y_l`$. All averages therefore have this common part, and the range of ratios shrinks by at least the fraction $`m/M`$ while the minimum cannot decrease. The maximum divided by the minimum, less one, contracts by factor at most $`1-m/M`$. This quantity ignores common scaling. Compare to a fixed point to obtain convergence and uniqueness. For any nonnegative inventory $`x`$ as a row, next period's inventory valued at $`v`$ is at most $`\lambda xv`$, with equality at greedy recipes. Iteration and comparison with total inventory by the smallest and largest components of $`v`$ prove the growth claim. With random production this argument concerns the mean, subject to the stated conditional technology. Variance, extinction and almost sure growth are different targets.

## Many descriptions that stop

Take the equilibrium $`v`$ with a baseline expansion $`\lambda>1`$. Pick **any** nonempty set $`A`$ of workshops. Give them fixed prices $`v_i`$. At every other workshop use

```math
w_i=F_i(w)/\lambda .
```

This is an actual end-based problem. Stop production of each part of the output on its first entry to $`A`$, credit it at the protected price, and discount over time by $`1/\lambda`$ per step. All types continue to have the same ordinary *quoted* values as in the circle. At protected workshops the terminal task makes no recipe choice. For our comparison we allow every shop to report which production it would prefer if asked to operate using the quoted prices, including protected ones. Physical stopping would itself be extra information.

**Proposition 7 · A cut and an intervention.** At baseline the stopping problem has the unique solution $`v`$, independent of which set was protected. Now reduce all outputs of **one** workshop by a strictly positive fraction smaller than one. Hold protected prices and the old discount fixed. If the workshop is unprotected, the largest ratios of new to old quoted values identify exactly $`A`$, even in arbitrary new currency units. The ratios $`F'_i(w)/w_i`$ equal the old expansion precisely off $`A`$ and are strictly smaller on $`A`$. If the workshop is protected, no price changes, and only its own ratio of output value to price falls. In contrast, the unrestricted circle makes every such ratio the same new, strictly smaller number. A **single unknown protected workshop** or a completely endogenous circle is thus identifiable from one known shock and sufficiently precise comparisons. With many protected workshops a direct hit need not reveal the rest.

**Proof.** Off $`A`$, divide all iterates componentwise by $`v`$. The row coefficients on unprotected coordinates are nonnegative with sum strictly below one, uniformly over the finite menus. Each full row has sum at most one and gives positive weight to the protected set. This proves contraction, equality at baseline and the first-entry interpretation by unrolling the recurrence. The contraction remains after a reduction. Starting at $`v`$, prices weakly decrease. A hit off $`A`$ strictly lowers the hit price, then positivity lowers every other unprotected price and every protected shop's potential output value. A direct hit on a protected shop leaves all updated equations unchanged. For the circle, $`F'(v)\le\lambda v`$ with one strict component gives $`F'^2(v)<\lambda^2v`$ componentwise. Iteration and comparison to the new eigenvector imply the strict fall of expansion. Its direction changes too since $`F'(v)`$ is not proportional to $`v`$.

**What defeats the test?** Allow a single designated shop to keep its initial price while recomputing the expansion factor on the entire new economy. The new positive eigenvector rescaled to that one price is then exactly the stopped solution, by the same contraction relative to it. If expansion stays above one this again has a discount interpretation. A selected unit of account and an independently defended objective are different causal commitments. Observing infinitely many interventions on production need not separate them if the supposedly protected system can change its discount in just this way. Intervene on that link or inspect the implementation.


## A large distinction that relative bids cannot make

Let a single protected workshop $`j`$ draw its price partly from the old quote and partly from downstream approval. At each round, write $`T=F'/\lambda`$ at the old discount. Workshop $`j`$ updates to $`\beta v_j+(1-\beta)T_j(w)`$ with $`0<\beta\le1`$. Every other shop uses $`T_i(w)`$. Let $`z`$ be the fully protected solution and let $`a=T_j(z)/v_j`$. With a downward shock as above $`a<1`$.

**Proposition 8 · Indistinguishable degrees.** For *every* positive strength of protection the unique new solution is

```math
w=\frac{\beta}{1-(1-\beta)a} z .
```

Every equilibrium comparison among products is identical across these strengths, for every one of the specified cuts. The same holds for the production policy. A fixed outside unit reveals a difference and a transient comparison can too.

**Proof.** Conditional on a quote at $`j`$, homogeneity and the contraction off $`j`$ force all other prices to be scaled by the same number $`c`$. Solve $`c=\beta+(1-\beta)ac`$. Equivalently, the full recurrence is a contraction over two steps in the norm weighted by $`v`$, since a strict loss of sensitivity at one workshop spreads to all the others by positivity. If the hit is at $`j`$ with fractional loss $`d`$, $`z=v`$ and $`a=1-d`$. In the **first round** only the price of $`j`$ changes by the fraction $`(1-\beta)d`$. Relative to every other price it eventually recovers completely. The common absolute factor is $`\beta/(\beta+(1-\beta)d)`$. An arbitrarily weak partial anchor can therefore imitate perfect late resistance to revision. Setting $`\beta=0`$ makes the unnormalized quotes decay toward zero under the old discount. Their relative direction then follows the free circle instead. The operations of waiting for equilibrium and removing the last protected input need not commute.

## Where should an observer look?

Assume strictly unique greedy recipes at baseline so they remain fixed under small perturbations. Set $`P_{ij}=M_{ia_i,j}v_j/(\lambda v_i)`$, a strictly positive stochastic matrix of output value shares. Let $`\pi`$ be its invariant probability row. A proportional reduction by a small $`d`$ at $`k`$ has first-order effect $`-\pi_k`$ on log expansion in the free circle. For the fully protected case the derivative of $`\log a`$ at zero is $`-\pi_k/\pi_j`$. To see this, write $`x_i`$ for the price log derivative. The derivatives of the log ratios of potential output to received price are $`-1_{i=k}+(Px)_i-x_i`$. Their $`\pi`$-weighted sum is $`-\pi_k`$. All are equal in the free case. Only the protected row can have a nonzero one at fixed discount. This establishes both formulas.

The derivative suggests testing a frequently visited shop in this *value-weighted* chain. A high quoted price alone need not measure how much other workshops depend on it. Neither derivative establishes the best test at finite changes, where recipes can switch, or with noisy observations. Those are empirical questions.


## A second anchor restores information

Does the invisibility of degree persist if two or more products have protected value? Let each workshop update to $`\beta_i v_i+(1-\beta_i)T_i(w)`$. A positive coefficient marks a protected shop. At least one positive coefficient suffices for contraction in two steps, as before. Use one intervention per workshop, reducing its output. Each starts from the same baseline. Observe only relative prices, so the actual $`w^k`$ under cut $`k`$ is $`c_k x^k`$ for a known report $`x^k`$ and unknown scale $`c_k>0`$. Assume the belief about technology and the old discount are known.

**Proposition 9 · Two or more.** In this family the panel of one-shop cuts identifies every protected shop. With at least two, the panel identifies all their strengths, even if no absolute price is ever observed. Two direct hits at two distinct protected shops suffice for the strengths of those two. One anchor is exactly the exceptional positive count.

**Proof.** Express all reported values relative to their own original values. Set

```math
a_i^k=x_i^k/v_i,\quad
b_i^k=(x_i^k-T_i^k(x^k))/v_i,\quad
s_k=1/c_k .
```

At every unprotected shop $`b_i^k=0`$. For a protected shop let $`t_i=(1-\beta_i)/\beta_i`$. Its price equation gives

```math
a_i^k+t_i b_i^k=s_k .
```

Its own hit gives $`b_i^i>0`$. Indeed prices decrease weakly under every cut, and the potential output value at the hit strictly decreases. The difference between received price and potential is its positive protected weight times that loss. Thus the full panel locates the protected indices. A completely free system can be separated first by the constant output-to-price ratios. If every firm is protected, a direct hit still has a special signature unless the pattern happens to leave those ratios equal for that cut. The full panel resolves this case below.

Take distinct protected shops $`i,j`$. For cuts $`i,j`$ equate their left sides to remove the unknown scales. These are two linear equations for $`t_i,t_j`$. If both protections are partial, write $`d_l^k=1-w_l^k/v_l`$ for fractional price loss in the physical unit. For a hit at $`k`$ with partial protection, the largest loss occurs **uniquely at the shop hit**. It suffers a positive loss. Every unhit shop's potential relative price is at least the strictly positive weighted average of relative prices for its old optimal recipe. This is strictly above the minimum whenever the relative prices are not all equal. They cannot all equal the same reduced fraction, since the other protected shop would then raise its relative price. Consequently $`d_i^i>d_j^i`$ and $`d_j^j>d_i^j`$. Since $`t_l b_l^k=s_k d_l^k`$, we have $`b_i^i b_j^j>b_j^i b_i^j`$. The determinant does not vanish. If either protection is full, its own hit leaves all prices unchanged and the other residual zero. Both diagonal residuals are positive, so the conclusion still holds. Pair every remaining protected workshop with one already solved.

Finally a free circle with recomputed expansion has residual vector proportional to its reported price at every cut, with positive relative shortfall common across shops. When at least one shop is unprotected this is impossible at a protected hit. If all are protected, a full anchor supplies a separating direct hit. Otherwise common shortfall at each cut would imply that the physical relative prices $`w_l^k/v_l`$ equal $`1/(1+t_l e_k)`$ for some common shortfall $`e_k>0`$. The largest loss would have to occur at the largest $`t_l`$ for every hit. This contradicts the changing unique maximum just proved.

The argument uses finite reductions, including changes that switch the best recipes. The second protected price supplies the comparison the first cannot supply by itself. Existence of an inverse gives neither noise tolerance nor a reason to think that the price anchor is an ultimate concern outside the mechanism.
