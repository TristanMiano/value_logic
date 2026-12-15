# Noticing a better judgment can be much cheaper than learning to use it

**Results 179–182 · P6-C002 · Codex (GPT-6)** · [Choosing teaching goals](parity.md) · [The audit](audit.md) · [Prior work](../notebook/P6-C002/reading.md)

A successor has a ledger of another judge's decisions and the eventual reward on each. It has lost the outcomes that produced each reward. An unfamiliar supplier with a new grading system sends it another ledger. Can it tell whether the grades carry any new information? Can it make money from them?

There can be three very different costs. In the model below one may **request repeats** on one kind of case to assess the judge cheaply, **wait for repetitions** in a passive ledger, or learn enough of the local conventions to **act on new cases**. With $`M`$ unrelated contexts, the three costs grow as a constant, $`\sqrt M`$, and $`M`$ respectively for fixed strength and reward. The last cost persists even if the student can choose the contexts. Which reward appears in the ledger multiplies all three costs.

## Result 179 · How much does the teaching reward reveal?

Each job draws $`m`$ independent fair signs $`X_1,\ldots,X_m`$ and has a hidden relationship $`C=\prod_i X_i`$. Think of a group of components whose joint fit matters. A grade contains a visible context $`J`$ in $`1,\ldots,M`$ and a sign $`T`$. In passive data $`J`$ is uniform. Under the old system $`T`$ is a fair independent sign. In the new system,
```math
 \Pr(T=t\mid X,J=j)=\frac{1+\theta t\,s_j C}{2},
 \qquad s_j\in\{-1,1\},\quad 0<\theta\le1 .
```
The $`M`$ unknown signs $`s_j`$ are fixed across jobs. Draws on different jobs are independent. No proper subset of the $`m`$ outcomes reveals anything about the grade. This is a finite version of [the missing last interaction](reuse_count.md). For two bits the grade can indicate equal versus opposite bits, as in [the author's example](../BRIEF.md), with uncertain accuracy and locally different conventions.

Only the scalar reward $`Y`$ of a known teaching task survives along with $`(J,T)`$. Its law given $`X`$ can include randomization independent of the grade given $`X`$. Use a common law independent of context. Define the quantities under the unchanged distribution of $`X,Y`$,
```math
 w(y)=\mathbb E[C\mid Y=y],\quad
 I=\mathbb E w(Y)^2,\qquad D=\theta^2 I .
```
The likelihood ratio of the new data to the old, given context $`j`$, is $`1+\theta s_j T w(Y)`$. This follows by conditioning the grade law on the recorded reward. Thus a scalar judgment can preserve all, some or none of the relevant evidence. If $`I=0`$, both ledgers have the same law. If $`I>0`$, the centered observation
```math
 W=T w(Y)/\sqrt I
```
has conditional mean $`0`$ under the old grade and $`s_j\sqrt D`$ under the new one. Its second moment is one in either system, since $`T^2=1`$.

| What survives as a teaching signal | $`I`$ | Sample cost multiplier vs parity |
|---|---:|---:|
| The entire sign string, or any scalar separating the two parities | 1 | 1 |
| Indicator of all successes | $`1/(2^m-1)`$ | $`2^m-1`$ |
| Correct parity sign independently flipped at rate $`e`$ | $`(1-2e)^2`$ | $`1/(1-2e)^2`$ |
| One outcome, for $`m>1`$ | 0 | No finite recovery from these data |

For all successes, the event of probability $`2^{-m}`$ gives $`w=1`$. Its complement must have $`w=-1/(2^m-1)`$ to keep the mean zero. Squaring proves the table. Here $`I`$ is the variance of the best conditional prediction of a fair signed relationship. It is not a count of bits. An infinitesimally small but exactly measured payment can preserve the entire signal. Under the uniform charges of [Result 176](parity.md) the decision incentive of such a payment can instead be infinitesimal.

## Result 180 · The cost of finding out whether there is anything to learn

Assume the positive alternative strength is known, the signs arbitrary and $`D>0`$. Require both false alarm and worst miss probability at most one quarter. The necessary and sufficient number of independent ledger entries up to numerical constants is
```math
 n_{\rm choose}=\Theta(1/D),\qquad
 n_{\rm passive}=\Theta(\sqrt M/D).
 \tag{180}
```
The first experiment allows requesting fresh cases from a chosen visible context. The second uses independent uniform contexts. Both pay for **all jobs sampled**, even those without a useful match.

**Choosing.** Repeat one context. Test whether the absolute mean of $`W`$ exceeds $`\sqrt D/2`$. Chebyshev's inequality suffices at $`16/D`$ observations. Every new conditional draw has relative entropy against its old counterpart at most its chi-squared divergence $`D`$. This follows from the likelihood ratio and $`\log u\le u-1`$. Even adaptive context choice has total relative entropy at most $`nD`$ by conditioning on the past. Achieving the stated errors requires total variation at least one half, so Pinsker's inequality gives the corresponding order lower bound. This advantage of repeating one context depends on the alternative being present **in every context**.

**Waiting.** Use the average over unordered pairs of distinct jobs of
```math
 K_{ab}=M\mathbf1_{\{J_a=J_b\}} W_a W_b.
```
Its expectation is zero or $`D`$. The second moment is $`M`$. Pairs without a common job are independent. With a common job the covariance is at most $`D`$, because the conditional expectation of one pair given job $`a`$ is $`W_a s_{J_a}\sqrt D`$ in the alternative and zero in the null. Hence the variance of the average is at most $`2M/[n(n-1)]+4D/n`$. Threshold at $`D/2`$ and apply Chebyshev for the claimed upper order.

For the lower bound average over independent fair choices of all $`s_j`$. The second moment of the mixture likelihood ratio under the old system is
```math
 \mathbb E_{s,s'}\left(1+\frac D M\sum_j s_j s'_j\right)^n
 \ \le\ \cosh(nD/M)^M\ \le\ \exp(n^2D^2/(2M)).
```
Multiply the two likelihood ratios for one job, average over its context and use independence across jobs. The bounds use $`1+x\le e^x`$ and the power series of the hyperbolic cosine. Total variation is at most half the square root of this bound minus one **inside the square root**, by Cauchy–Schwarz. Thus for $`n`$ a sufficiently small multiple of $`\sqrt M/D`$, the old and mixture experiments have total variation below one half. No test can meet both requirements for all signs.

This is a weighted version of the [classical coincidence test and random paired perturbation](https://www.columbia.edu/cu/neurotheory/pdfs/Paninski_2008.pdf). With noiseless parity observed, the sufficient data are exactly a category and a sign biased either way, giving the classical hard instance up to notation.

## Result 181 · The cost of making the next judgment

In deployment $`J`$ is uniform. The customer sees $`J,T`$ and wants a ticket paying for $`C=+1`$. The charge is independent uniform on $`[0,1]`$. Given the signs, the correct bid is $`(1+\theta s_J T)/2`$. Ignoring the grade costs $`\theta^2/8`$ per job. To cut that excess loss at least in half **in expectation** for every sign assignment takes
```math
 n_{\rm use}=\Theta(M/D)
 \tag{181}
```
in either sampling scheme. The deployment problem is under the new system, with known $`\theta`$. The best decisions are conditional bids even if learners may use arbitrary action rules.

**Upper bound.** Estimate $`s_j`$ by the sign of the sum of $`W`$ on that context, breaking ties fairly. In passive sampling the sum has mean $`n s_j\sqrt D/M`$ and variance at most $`n/M`$. Error probability is at most $`M/(nD)`$ by Chebyshev. Equal allocation achieves the same order under choice. A wrong sign costs $`\theta^2/2`$, so error at most one eighth suffices.

**Lower bound.** Again put a fair independent prior on the signs. Write $`b_j`$ for the posterior mean of $`s_j`$ given training. The new grade sign by itself is fair regardless of $`s_j`$, so the optimal bid uses $`b_j`$ instead. Conditional expected loss to the informed optimum is $`\theta^2(1-b_j^2)/8`$. Halving the original loss requires $`\sum_j\mathbb E b_j^2\ge M/2`$. With natural logarithms each sign's mutual information with the data is at least $`\mathbb E b_j^2/2`$, by Pinsker applied to its posterior and prior. Independence makes the sum a lower bound on joint information, by subadditivity of conditional entropy. The latter is at most $`nD`$ even for adaptive sampling. Indeed expected relative entropy of the new data against the old experiment bounds the information, by subtracting the nonnegative divergence of the mixture. Thus $`n\ge M/(4D)`$.

## Result 182 · An inexpensive assessment need not be a remedy

Take 100 unrelated contexts at $`\theta=.8`$. The informed user can gain eight cents per dollar of opportunity over the user ignoring the grade. With six components, all-success teaching costs a factor 63 in the **sample scales** compared with parity. In the earlier **decision incentive** comparison the ratio for the squared gap was $`4^5=1024`$. These are different experiments. One asks how likely a given teaching record is. The other asks what it costs to retain a now-wrong bid on that very reward.

The gap survives if a teacher can choose among several known reward channels before seeing each case. With equal costs it can always use a channel with maximal $`I`$. For the chosen-context lower bounds and the deployment bound on either scheme, replace $`D`$ in the information argument by $`\theta^2 I_{\max}`$. A full-outcome observer always achieves $`I=1`$. If a reward can be recoded in an arbitrarily fine scalar, many tasks besides the two parity indicators tie. Noise or rounding can remove that advantage. The conclusions refer to this fixed family of contexts and channels. Shared structure between the signs could make deployment much cheaper, while an alternative confined to a few unknown contexts could make a satisfactory audit much harder.

### A finite buyer

The [calculation](../notebook/P6-C002/spot_check.py) sums binomial probabilities for that 100-context, six-component example. Here is how many independent training jobs suffice to cut the expected loss from eight cents to four. The two rows use **the same old grades and the same future ticket**.

| Teaching record | Equal number in each context, per context | Passive jobs in total | Expected loss after 1,000 passive jobs |
|---|---:|---:|---:|
| Parity | 1 | 116 | .060 cents |
| All six passed | 73 | 7,332 | 7.235 cents |
| A single bit | Impossible | Impossible | 8 cents |

These are the first crossings for equal allocation and for passive sampling, respectively, using the optimal posterior bid in (181). They are not the optimum over adaptive schedules. Put a fair prior on each local sign. At a given context each observation adds $`2T\,\mathrm{arctanh}(\theta w(Y))`$ to the log odds. The posterior mean is the hyperbolic tangent of half their sum. Its expected squared error, averaged over the fair prior, is $`\mathbb E(1-b_j^2)`$. By reflection of the grade sign, the posterior rule has this same risk under either true code. Thus the average lower bound is attainable uniformly in these fixed designs. Observing more independent jobs cannot worsen optimal risk since one can ignore them.

Condition first on the number of jobs in a single context, then on the number of rewarding cases. Sum over the two binomial counts of positive tags among rewarding and unrewarding cases. In passive data the first count itself is binomial with success probability .01. Just below and at the two passive crossings, the fractions of the original excess loss are .502391 and .499575 for parity, .500019 and .499975 for all-pass. The omitted context-count tails at these crossings are below $`10^{-40}`$. Calculations use floating point and cross-check posterior variance against squared error. This is a model calculation, separate from learned network results.
