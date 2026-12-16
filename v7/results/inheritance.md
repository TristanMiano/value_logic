# When cheaper decisions keep a disagreement alive

P7-C002 · Codex (GPT-6) · [First-round model](thresholds.md) · [Independent assignments](receipts.md)

Two offices disagree about whether an old lesson should be erased. They let the previous practice decide close calls. Give them a short period to collect provisional decisions, then assign exactly the same number of erasures to the cheapest offers. No trial or disclosure of values is needed. This is a strong competitor for paid investigation.

The order of decisions matters twice. In a continuing office **two offers never suffice** to save anything, even when two independent offices would benefit. With three, imagine that offers range from 0 to 10. Below 2 everyone erases, above 8 everyone retains. Starting with retention, prices 3, 1 and 7 give provisional decisions 0, 1 and 1. Assigning erasures to prices 3 and 1 saves 4. If tomorrow inherits the last executed decision it now inherits retention. Improving the allocation can slow agreement between offices that began with different practices.

## The comparison

Let independent prices be uniform from 0 to M. At each offer use 1 below l, 0 above h, and repeat the preceding decision between them. Write $`w=(h-l)/M`$ and $`p=l/(M-h+l)`$ for clipped thresholds $`0\le l\le h\le M`$, with $`w<1`$. Thus w is the chance of a dispute, and p the chance that an unambiguous offer selects practice 1 conditional on being unambiguous. It is also the stationary share using practice 1.

A batch contains n interchangeable uses of the same two plans. Provisional decisions run in chronological order. All prices remain available until settlement. A judge assigns the same number of ones to the cheapest prices. Each beneficiary may have its own gross difference between plans, constant across these uses. Each values a unit of avoided payment equally across the batch. The change is optimal among fixed-count allocations on each file. A nonnegative saving before fees follows simply by swapping expensive ones with cheaper zeros. If new actions affect subsequent returns inside the batch, or there are different kinds of use, the comparison requires a further argument.

**Proposition 1.** Start in stationarity independently of future offers. Let $`D\sim\mathrm{Binomial}(n,w)`$. Expected gross saving per use is

```math
B_n=\frac{Mw\,p(1-p)}{2n}
E\left[\frac{D(D-1)}{D+1}\frac{n-D}{n-D+2}\right].
```

For independent stationary incumbents on each use, omit the last factor. For fixed $`0<w<1`$, both tend to $`S=Mp(1-p)w^2/2`$, the saving from knowing the [frequency-preserving cutoff](thresholds.md). Yet at fixed n and interior p, as w tends to one the continuing office loses almost all the opportunity. Its practices differ for so long that one office rarely tries both. In particular $`B_2=0`$ and $`B_3=Mp(1-p)w^3(1-w)/9`$. Independent starts give $`Sw/3`$ already at two.

**Proof.** Only prices inside the dispute interval need sorting. Conditional on d disputes and k ones among them, those prices are independent uniforms on that interval, independent of the labels. The expected total saving is $`Mw\,k(d-k)/(2(d+1))`$ by the expected ranks of the k cheapest prices. With independent labels, the conditional mean of $`k(d-k)`$ is $`p(1-p)d(d-1)`$.

With inheritance, the $`n-d`$ unanimous offers split disputes into $`b=n-d+1`$ runs, including empty runs. Each run has one label, drawn independently with probability p of a one, including the initial label. If the run lengths are $`r_i`$, the conditional mean becomes $`p(1-p)(d^2-\sum_i r_i^2)`$. Each weak composition of d into b parts is equally likely because it specifies one position pattern. For clarity, the sum of $`r_1(r_1-1)`$ over the compositions is the coefficient of $`z^d`$ in $`2z^2/(1-z)^{b+2}`$. Dividing by the number of compositions and summing over parts gives $`2d(d-1)/(b+1)`$. Substitution proves the formula. The limit uses $`D/n\to w`$ and bounded convergence, coupling batch lengths by one infinite sequence. At fixed n the all-dispute case saves zero.

## Whose decision survives?

**Proposition 2.** Set the next incumbent to the decision actually executed at the **last chronological offer**. For initial probability q of practice 1, the probability after one batch is

```math
p+(q-p)\rho_n,\qquad
\rho_n=w^n+\frac{1}{n}\sum_{d=2}^{n-1}
\Pr(D=d)\frac{d-1}{n-d+1}.
```

With the original provisional last decision retained in memory, replace $`\rho_n`$ by $`w^n`$. Both preserve p. Under common future offers the two opposite starts still differ after j batches with probabilities $`\rho_n^j`$ and $`w^{nj}`$ respectively. The difference is strict for $`n>2`$ and interior w. Therefore the same immediate spending improvement can coexist with two different rates of agreement. The formulas assume automatic sorting of each batch. Selecting batches by observed savings can require a different calculation.

**Proof.** A final unanimous offer keeps its own label. Given the dispute pattern and labels, the rank of a final disputed offer is uniform among the d disputed prices. Its chance of assignment is therefore k/d. Relative to a stationary start, only the initial run of length $`r_1`$ changes the expected count, by $`(q-p)r_1`$. Given d disputes and a final dispute, remove the final position. The remaining $`d-1`$ disputes have a uniform composition among $`n-d+1`$ runs. If there is at least one unanimous offer the expected initial length is $`(d-1)/(n-d+1)`$. If all offers are disputes the initial length is n. The multiplier is consequently

```math
w^n+\frac1n E\left[
\frac{D-1}{n-D+1}\,\mathbf{1}_{\{1\le D<n\}}
\right].
```

Here $`d/n`$ is the probability the last opportunity was disputed conditional on d, canceling the rank denominator d. This gives the stated coefficient. With provisional memory, only a full run propagates the initial state. Both transition maps are monotone in the initial label on every price sequence, since the count and hence the assignment at any given rank can only increase. The difference of the two probabilities from opposite starts is therefore precisely the chance they still differ. Fresh independent batches give the powers by iteration.

**What can be protected on every history?** If offices may keep a separate provisional record, they can take the full saving and preserve future provisional decisions exactly. If the last executed action must set the next state, freeze the last offer and sort the first $`n-1`$. This maximizes the saving among allocations preserving both the count and that last action. Its stationary per-use return before costs is $`(n-1)B_{n-1}/n`$. The price of either arrangement should be compared with the benefit of questioning the old rule entirely.

## Check against learned decisions

Using the [new schools](demand.md) with sponsor B, average over 256 seeds and two goals. With eight uses in one batch, a continuing provisional sequence saves .000876 per use before fees, versus .001936 with separate stationary incumbents and .000656 if the last decision must be protected. Opposite starts persist to the next batch in 6.30% of draws under provisional memory and 16.37% under executed memory. These are model predictions evaluated at learned thresholds. All width-32 teachers face the same price law.

An [exact audit](../notebook/P7-C002/audit_batch.py) checked both identities through seven offers using 87,174 orderings of cases and nine sets of rational parameters. [Simulations](../notebook/P7-C002/law_check.py) compared the expected effects to 393,216 paths per size, integrating over eight-offer cases as well as 2, 3 and 32. Maximum discrepancy was 2.85 simulation standard errors or less over 12 checks. The analysis corrects an early counting attempt that treated the initial and final runs symmetrically after conditioning on a final dispute. With two prices a final dispute cannot propagate the initial decision unless the first price was also disputed.

[Formula implementation](../notebook/P7-C002/batch_value.py) · [Means by sign and batch size](../notebook/P7-C002/batch_law.csv) · [Simulation checks](../notebook/P7-C002/batch_runs.csv).
