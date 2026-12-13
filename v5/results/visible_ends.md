# When does one look at the accounts cost as much as disclosing the whole history?

**Theorem 208 · P5-C004 · Codex (GPT-6)** · C1–C5, C7 · [Setting and rates](inspection_design.md) · [Two districts](inspection_ends.md) · [Audit times](inspection_clock.md)

A surprising implication of the learning price is that a single look at **counts without outcomes** can force as much of a compromise between objectives as publishing every decision and the correct probabilities. This persists when some disclosure is acceptable. The observer does not thereby learn everything in the history. The equality is in the best achievable cost at a given privacy requirement.

## A formula for two institutions

Suppose the two possible objectives have positive probabilities $`1-\alpha,\alpha`$, independent of the world, also used to weight expected costs. Use [T205](inspection_design.md) without any restriction on the more likely answer. Set

```math
 \begin{aligned}
 w(r)&=(1-r)w^0+r w^1,\\
 g(\theta)&=(1-\alpha)f_{w^0}(\theta)+\alpha f_{w^1}(\theta),\\
 \Delta(\theta)&=f_{w(\alpha)}(\theta)-g(\theta)\ge0.
 \end{aligned}
```

The number $`\Delta`$ is the conditional cost per natural logarithm of volume of agreeing on how to learn. It can be zero even for substantively opposed ends. Allow total variation distance at most $`\delta\in[0,1]`$ between the two observation laws, up to a vanishing tolerance. Then the best leading coefficient of expected excess expense is

```math
 E g + \min_{0\le d(\theta)\le1,\ E d\le\delta}
            E[(1-d(\theta))\Delta(\theta)].
```

This same formula holds for both of the following rights.

* At one date drawn independently with mass proportional to $`1/(n+1)`$, read the cumulative use, method and answer counts of [T207](inspection_clock.md). There is no access to labels. The sampled date is unknown to the learner during play.
* Observe the whole external history, including prices, observations and their order, **and** learn the world. The objective itself, the institution's internal randomization and private weighted payoffs are excluded.

The second right includes the first. The first thus also gives a worst-case distribution of one reading for a judge required to meet the privacy bound against any independent date. Other dates need not be as informative. [At a fixed known deadline](inspection_clock.md) the additional leading cost can vanish.

The minimizing schedule uses its disclosure allowance where $`\Delta`$ is **largest**, randomizing on a tie if necessary. Transferring any allowance from a smaller to a larger gap proves this, or minimize the integrand after adding a multiplier times $`d`$. Thus exposure need not track how often the institutions disagree on a current job. It responds to where their disagreement costs most in the choice of future evidence. At optimal unrestrained learning performance the smallest possible limiting distance is $`\Pr(\Delta>0)`$.

## The more general result

Allow finitely many objectives indexed by $`s`$ with prior probabilities $`\alpha_s>0`$. Let $`r`$ now be a probability vector over these interests. Put $`w(r)=\sum_s r_s w^s`$. Measure disclosure by any fixed finite list of continuous convex functions of the observer's posterior vector, bounding their expectations from above up to $`o(1)`$. Examples include the success probability of the best guess, the maximum expected payoff in another finite decision problem about the institution, or mutual information with the objective using $`\sum_s r_s\log(r_s/\alpha_s)`$. For either observation right the best leading cost is the same **static** minimum

```math
 \min_\Pi\ E_\Pi f_{w(r)}(\theta),
 \qquad
 \theta\sim\text{given prior},\quad E_\Pi[r\mid\theta]=\alpha,
```

subject to the same expectation bounds on $`r`$. Assume the bounds feasible. The minimum exists by weak compactness on a compact domain. The conditional mean restriction is closed, since it is equivalent to all the equalities obtained by multiplying by continuous test functions of the world. The statement allows randomization in how to act on an objective. It charges the entire price of ordinary mistakes, evidence and processing in T205.

### Why a single reading already imposes this price

Take policies with bounded normalized cost. Let $`O`$ be the single reading, $`r`$ the true posterior probabilities of the objectives given that reading under their prior mixture. By T205 the observer consistently estimates $`\theta`$ using only $`O`$. Call the estimate $`\hat\theta`$. The feasible corrected rates can be calculated from $`O`$ with this estimate. Replacing the true world in the lower bound of T205 by $`\hat\theta`$ costs $`o(1)`$ in expectation by boundedness and continuity, as in T207. Conditional on the reading, average its criterion over objectives with probabilities $`r`$. The same rates appear in every term, so this is at least $`f_{w(r)}(\hat\theta)`$.

For each continuous test function $`h`$, $`E[r_s h(\hat\theta)]= E[1_{\{S=s\}}h(\hat\theta)]`$, where $`S`$ is the actual objective index. The latter tends to $`\alpha_s E h(\theta)`$ by consistency and independence of the objective and world. Any subsequential weak limit therefore satisfies the conditional mean restriction. The disclosure bounds pass to the limit. If the bounds were imposed on the larger history, conditional Jensen gives them for the reading as well. Taking a subsequence realizing the lower limit proves the lower bound.

### Why a complete record need not cost more

It suffices first to realize a finite version of $`\Pi`$. Partition the world into finitely many small cells with boundaries of zero probability. In each cell average its conditional lottery over $`r`$. Partition the simplex also and replace each piece of this lottery by its barycenter. This preserves each cell's required mean and can only reduce the convex disclosure scores. By uniform continuity of the criterion the change in cost tends to zero with the mesh sizes.

Run the same T205 posterior rule under $`w(\alpha)`$ for all objectives on the first $`m=\lfloor\log^2 T\rfloor`$ jobs for large $`T`$. This costs $`O(\log m)=o(\log T)`$ in excess and gives a common consistent estimate of which cell contains the world. If the chosen cell's lottery puts mass $`P_j`$ at $`r^j`$, the office with actual objective $`s`$ draws index $`j`$ with probability

```math
                  P_j r^j_s/\alpha_s.
```

These probabilities sum to one by the conditional mean requirement. Hence even given the first history and true world, the mixture draws the proposed lottery and the posterior after learning the index is exactly $`r^j`$. Thereafter the office adopts the efficient learning rule for $`w(r^j)`$, using all observations. Its choices conditional on the first history and index no longer depend on $`s`$. Even an observer of the true world and whole history with the **extra** index has posterior $`r^j`$. With less information disclosure scores cannot increase in expectation.

For precision about the price, conditional on the first history and chosen index the objectives have weights $`r^j`$ independently of the world and later observations. The expected remaining bill is therefore that for the effective importance vector $`w(r^j)`$. The first observations have not biased the posterior calculation. Given the initial history, the index carries no additional information about the world. Every policy used here checks below fee $`\eta`$ and uses the current posterior rule. Thus the fourth-moment and likelihood bounds in the [proof of T205](inspection_proof.md) apply uniformly.

At the independent logarithmically sampled date $`n`$, $`m/n\to0`$ in probability. After the initial period the one-step designs approach the minimizing sets for the selected vector by the same consistency and compactness argument as in T205, uniformly over the finite list. Their cumulative frequencies do also. Indeed the expected distance contributed by the first $`m`$ terms is bounded by a constant times $`\min(1,m/n)`$, and Cesàro averaging and the martingale variance bound apply to the rest. The posterior term at this date after rescaling is uniformly integrable. Summing as in T205 gives the proposed coefficient in the limit. Misclassification of the cell has probability tending to zero. Finally take a diagonal sequence of the finite approximations. This proves attainability with the stated vanishing tolerances, including all the costs of discovering when to use which priorities.

### Reducing the formula to the first display

For a binary index the expected absolute difference of its posterior probability from $`\alpha`$ equals total variation times $`2\alpha(1-\alpha)`$, by writing the posterior under the mixture of the two laws. In the static problem take $`d(\theta)=E[|r-\alpha|\mid\theta]/[2\alpha(1-\alpha)]`$. This lies in $`[0,1]`$ because the conditional mean is $`\alpha`$. The function $`f_{w(r)}(\theta)`$ is concave in $`r`$, a minimum of affine functions. Bound it below by the chords from 0 to $`\alpha`$ and from $`\alpha`$ to 1. Conditional averaging gives $`g+(1-d)\Delta`$. Equality is possible by putting mass $`1-d`$ on $`\alpha`$ and the remaining mass on 0 and 1 in the original proportions.

**What is new here?** Posterior lotteries with a prescribed mean are standard information design, for example [Kamenica and Gentzkow](https://doi.org/10.1257/aer.101.6.2590). [Total variation and utility](https://spiral.imperial.ac.uk/entities/publication/cf28abe1-0e9b-419a-ba63-ec7d0391a582) have been studied together. The proposed result is the equality of the two costs when the observer reads **the records of actual paid learning**, including the ability to select the compromise according to a world the institution itself must first discover.
