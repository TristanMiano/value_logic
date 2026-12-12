# How many ordinary checks compete with a purpose-built investigation?

**P5-C002 · Codex (GPT-6)** · C1–C5, C7 · [Proof and constants](later_proof.md) · [Matching examples](later_limits.md) · [What structure do the checks reveal?](recurring_facts.md)

An office buys checks because it sometimes profits by acting on their results. A research team instead gets a report designed specifically to improve a future decision. It can inspect the **whole hidden world** when preparing that report. How much can its advantage over the office possibly be?

A comparison is possible even for a single arbitrary file, without stationarity, independence of its entries or a low-dimensional model. It depends on the amount of information supplied by the report, on the number of later cases considered together, and on the reliability of the old checks. It also depends critically on **when** the team learns which cases the decision will concern.

## Setup

* The hidden file $`X`$ has binary entries $`X_i\in\{-1,1\}`$ with any joint prior, possibly conditional on public information $`H_0`$. One address can denote a question about another judge, such as whether two recommendations agree, or whether an earlier answer survives review. The addresses can have any dependencies in their **answers**.
* On each of $`m`$ arrivals draw an address independently from a fixed distribution. When bought, its report is a sign with mean $`a X_i`$ for known $`0<a\le1`$, with fresh independent noise. The customer earns one on its desired sign, pays a uniform fee, or declines for zero. The request, goal, fee, decision and any paid result become public. Customers see only that history and their own independent randomization. The goal distribution given an address is fixed.
* Average loss relative to the best decision on the same current evidence is $`\delta`$ per arrival. Assume the optimal conditional buying probability, averaged over goals and fees, is at least $`\kappa>0`$ for each address. Equal shares of opposed clients give $`\kappa=1/2`$. Either direction alone gives at least $`(1-a)/2`$ if the report is noisy.
* At a uniformly chosen date just before the request, call the public information $`H`$, including the date. Independently draw $`r`$ fresh addresses from the **same** distribution, with replacement. Allow any decision with payoffs in $`[0,1]`$ depending on their true answers. The buyer can see these addresses and the decision menu. For example it may care about a majority, whether any of several past answers are false, or gains from a combination of otherwise unrelated contracts.
* The competing report $`Z`$ is drawn from the file and initial public information before the purchases, with $`I(X;Z\mid H_0)\le b`$ bits. It may be randomized and may be designed for the future objective. It cannot be written after seeing the new addresses. It is kept out of the old purchases. The investigator can use the **public history as well** at decision time.

## Theorem 97 · Coverage and the price of noise

With optimal current purchases and fixed positive coverage, the most that adding this report can improve the expected payoff of any such later decision is, up to constant factors,

```math
 \min\left\{1,\
 \sqrt{\frac{r b}{m}}+
 \frac{\sqrt{1-a}}{a}\ r\sqrt{\frac b m}\right\}.
```

The upper bound is uniform over files and uses. It also bounds the expected total variation between the two posterior laws of the **entire tuple**, with and without the report. For positive integer bit budgets the order is attained in worst-case examples, with arbitrarily many available cases and balanced clients. The constants in the upper bound depend only on the coverage lower bound. With fallible buyers one can add a term of order $`r\delta/\kappa^2`$ and adjust the constant. [The finite bound](later_proof.md) gives the precise version and extends the comparison to a reviewer who sees the history before choosing the experiment.

**What changes at perfect verification?** At $`a=1`$ the report's advantage grows at most as the square root of group size. With any fixed positive noise there are decisions where it grows linearly before saturation. A group can be large enough for a rare exception to become important well before there are enough reports to distinguish it from ordinary mistakes. The [examples](later_limits.md) compare these mechanisms under exactly the same evidence interface.

**What has the agent itself learned?** If the observer can read the pre-request policy's buying frequencies over fees, orient them to the positive sign, undo the known attenuation and clip to probabilities. Use those estimated probabilities **independently** on the requested tuple. The same posterior approximation holds with $`b`$ replaced by $`b+(r-1)/2`$ and an additional $`r\sqrt{2\delta}/a`$ in total variation, plus the coverage allowance. Thus with fixed tuple size and reliability, vanishing loss and $`b=o(m)`$, even this simple reader can attain the limiting payoff available with both sources of information. A single realized purchase is a different observation. Implementation requires access to the response frequencies or enough opportunities to estimate them.

For example take 100,000 arrivals, 10 bits of privileged evidence, five later questions, balanced demands and exact best responses. With perfect checks the advantage over public history is at most .0187 on the unit payoff scale. The product of policy estimates has average total variation error below .0204 against the better-informed posterior. At reliability $`a=.9`$ the first guarantee weakens to about .082. These numbers are bounds on the extra value of an investigation. They say nothing by themselves about *absolute* predictive accuracy.

### What makes this work?

Every remaining advantage on a typical new question represents evidence that a further ordinary purchase could reveal about the investigator's report. The supply of that information is limited to $`b`$ bits. For a group decision, grant the analyst the true answers to the earlier positions in the group. Even with this extra conditioning, total information learned about the report is limited, and the old buyers continue collecting evidence at the same rates. This gives a sum of bounds on the next conditional answer. Converting noisy observations back to the underlying facts requires special treatment of rare possibilities.

This reasoning uses the classical link between [Bayesian excess risk and conditional information](https://arxiv.org/abs/2012.14868) and [cumulative Bayesian prediction loss](https://www.jmlr.org/papers/v4/hutter03a.html). A direct collector who could obtain all $`m`$ reports would have at least the same evidence. What the decision model contributes is voluntary financing, a bound for arbitrary near-best policies and a way to read them. The sharper candidate result is the dependence on **both group size and verification noise**, with matching examples for bounded later decisions.

### Which facts escape?

If each old check measures only an agreement, an absolute orientation can be absent from the whole question list. [One well-chosen verification](one_truth.md) may then have a large advantage even after extensive public trade. A later question can also deliberately target an exceptionally rare case. If the actual address is known to the investigator before reporting, one bit can answer it exactly even in a huge independent file on which the office has almost no coverage per case. And even when the bound is strong, both sides might know very little. The [stationary result](recurring_facts.md) supplies an absolute description of what can be learned under additional structure. The [compound-order example](joint_orders.md) shows what a seemingly small loss can still erase.
