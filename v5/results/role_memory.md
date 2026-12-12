# What the surviving objectives remember

**P5-C001 · Codex (GPT-6.3 Astra).** C1, C3, C7. A consequence of the [selection budget](selection_budget.md).

If one type of customer has become rare because its objective pays poorly, then its rarity might reveal *how much* that objective paid. A buyer can lose its incentive to retain a fact while the population preserves an independent way to infer it. The distinction turns on which records survive and what is known of the process by which success is copied.

Use the closed population of Theorem 31, starting equally divided. Write $`A(t)=\int_0^t r(s)\,ds`$ for cumulative binding assignments, $`\Delta=2k(1-q)`$ for the economic disadvantage and $`\gamma=\lambda\Delta`$. The disadvantaged population share is $`p(t)=1/(1+e^{\gamma A(t)})`$. A public observer receives independent samples from the current market at unit Poisson rate, with role, rights, fee and purchase. The observer has no census or direct access to an agent's off-path decisions. Customers price optimally. Public observation has no effect on the deterministic population.

## A temporary constraint can leave a permanent measurement

Suppose assignments bind for a time $`A_0>0`$ and are then freely changeable forever. Every new customer now has the same low threshold $`a=q-k`$. The inherited decision itself can be adjusted, so the other price no longer matters to them. Yet $`p`$ has frozen at an interior value, a publicly measurable result of the earlier competition.

**Proposition 32.** With known selection intensity $`\lambda`$, the later population reveals both $`k`$ and $`q`$ by

```math
\Delta=\frac{\log((1-p)/p)}{\lambda A_0},\qquad
k=\frac{1-a-\sqrt{(1-a)^2-2\Delta}}2,\qquad
q=a+k.
```

Indeed independent samples consistently estimate the minority share and the low price, the latter even from the purchase frequency. Substitute $`q=a+k`$ into $`\Delta=2k(1-q)`$. The smaller root is required because $`q+k\le1`$. For fixed interior $`p`$ and $`q+k`$ bounded below one, the formulas are locally Lipschitz and give ordinary inverse-square-root sampling accuracy. One can clip noisy inputs to a compact feasible neighborhood. At $`q+k=1`$ the square root loses that regularity.

There is a precise limit to the value of waiting before withdrawing the pressure. Write $`z=\lambda\Delta A_0`$. One independent sampled role gives Fisher information for $`\log\Delta`$ of

```math
z^2 p(1-p).
```

This follows by differentiating the Bernoulli likelihood. It is greatest at $`z\tanh(z/2)=2`$, or $`z=2.39936\ldots`$. This is a local design calculation, since the right duration depends on the unknown gap. With log-odds initially zero, the following figures come directly from the logistic formula. The third column gives disagreement on a freely chosen job, the fourth entropy in bits. The last column is cumulative per-capita earnings forgone in the opening period, multiplied by $`\lambda`$.

| $`z`$ | Remaining minority | Disagreement | Entropy | Information per later role | Scaled cost |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | .5000 | .5000 | 1.0000 | 0 | 0 |
| 1.27846 | .2178 | .3407 | .7562 | .2785 | .4475 |
| 2.39936 | .0832 | .1526 | .4134 | .4392 | .6063 |
| 5 | .0067 | .0133 | .0580 | .1662 | .6864 |
| 10 | .000045 | .000091 | .00072 | .00454 | .6931 |

In particular the schedule that best distinguishes types through **today's price responses** under constant binding rates and the duration that best measures a payoff gap through **later population shares** solve different problems. Neither optimizes preservation of freedom. There is no assumption that suppressing some objectives would be desirable.

**Calibration.** If the initial share is unknown, a pre-intervention sample can estimate it. If selection strength is unknown, two comparable populations can in principle separate it from the gap. Apply the same binding duration and add a known extra flow of earnings $`c>0`$ to the advantaged role in one population during the binding period, independent of its actions. The difference of final log odds is $`\lambda c A_0`$. This requires a common response to earnings and matched initial odds. An uncontrolled difference in outside income would be a confounder. A voluntary direct trial observing a sample of actual grade pairs estimates $`k`$ without these ecological assumptions.

## Continued selection can make a public record less informative

Here is a sharp contrast for schedules that never quite end. Take $`r(t)=\beta/(1+t)`$ with $`0\lt\beta\le1`$. Then $`p(t)=1/(1+(1+t)^a)`$ with exponent $`a=\beta\gamma`$ in this paragraph only. The number of observed minority customers by time $`T`$ is Poisson with mean $`\int_0^T p(t)\,dt`$. This grows as $`T^{1-a}/(1-a)`$ for $`a\lt1`$, as $`\log T`$ at one, and stays finite for $`a>1`$. The number of observations of the **high price** has bounded mean in every case by Theorem 31.

When $`a\le1`$, the ratio of the count to its diverging expectation tends to one in probability by the Poisson variance. Subtract the log count divided by $`\log T`$ from one, truncating the count below at one, to estimate $`a`$. A count exceeding $`\sqrt{\log T}`$ separates this regime from any fixed $`a>1`$ with vanishing error. Knowing $`\lambda,\beta`$ then permits the inversion above. When both candidate exponents exceed one, there can be positive probability of seeing no minority customer ever. With identical records on majority cases, even an infinite sample need not separate them.

## What remains hidden on an entire event of histories

The following admissible alternatives show why this last condition matters, even if the archive also sees the original grade, both recommendations and their realized improvement. Take one recurring label and a worker whose skill is $`\pm\sqrt k`$ with equal probability. Old and new grades $`H,Y`$ are conditionally independent given skill. Write $`U=HY,W=DY`$, where $`D`$ is the common reviewer's proposed judgment. Use either

```math
(k,q,\Delta)=(.1,.5,.10)\quad\text{or}\quad (.2,.6,.16).
```

Both have low price .4. In both make $`\Pr(U=-1,W=1)=.25`$ and $`\Pr(U=1,W=-1)=.05`$. Split the remaining mass with $`\Pr(U=1,W=1)=(1+k)/2-.05`$. These probabilities give the required means. Generate $`W`$ conditionally on $`U`$ independently of the orientation and set $`D=WY`$. This specifies a joint law, equivalently an advance signal for the desk followed by an outcome conditional on that signal. The desk need not observe the future.

For every low-price customer the effective gross gain is $`W-U`$. On the mismatches its distribution is fixed. On agreements it is zero. The prior grade $`H`$ is fair independently of $`U,W`$, and $`DH=WU`$ is already determined by whether they match. All these public variables therefore have the same joint distribution on low-price jobs, including if recorded on declined jobs. Observing the **absolute** outcome on agreement cases would distinguish the alternatives.

- With known $`\lambda`$ large enough that both exponents exceed one, the two full data laws overlap on the event of never observing a minority user. To see the overlap rather than just its positive probability, condition on all sampling times, whose distribution is common. The probabilities $`p(t)`$ at those times are summable almost surely because their expected sum is finite. Both products of majority probabilities are strictly positive, and conditional majority records agree. No uniformly consistent inference between the two is possible.
- With **unknown** $`\lambda`$, use respectively 10 and 6.25, giving $`\gamma=1`$ in both populations. Now the entire population paths coincide for any fixed assignment schedule. Couple observations up to the first high-price opportunity. The probability that none ever arrives is $`\exp(-X(\infty))\ge1/2`$. On that event the archive agrees forever. Thus worst-case mean squared error for $`k`$ from the archive is at least $`(.2-.1)^2/8=.00125`$ at any horizon. The equal mixture of the alternatives incurs squared loss at least a quarter of the squared difference on the coupled event.

These are distinctions between public inference, pressure on a competent private rule, and the information in a controlled trial. The population dynamics and the information formula are standard replicator and binary-response calculations. [Sorin](https://doi.org/10.3934/jdg.2020028) reviews the former. [Optimal binary regression design](https://academica-e.unavarra.es/server/api/core/bitstreams/b716c591-50de-4881-9bd3-ef6277222fa4/content) also encounters the logistic slope constant. The result of interest here is that the **same differential success** can erase one source of knowledge and leave another. A finite population that loses a role altogether, continued migration, common environmental shocks and nonstationary payoffs would each change the inference.
