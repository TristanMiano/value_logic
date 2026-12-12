# How clients can pay for the facts their successors need

**P5-C002 · Codex (GPT-6)** · C1–C5, C7 · [Designing the work mix](job_mix.md) · [Adviser networks](agreement_network.md) · [What an analyst can learn from public use](public_learning.md)

A client has to decide whether a recheck of an old judgment is worth buying. If it is confident that a particular result is rare, the very confidence that makes a refusal sensible reduces the supply of evidence. A second client who would profit from the opposite result can keep the evidence coming. The issue is how much **ordinary, individually worthwhile business** can do, including when buyers are fallible. No research bounty is assumed.

## A market for one bit

A hidden configuration $`\theta`$ persists. It has a finite prior. A question $`j`$ is drawn each period from a finite list with frequencies $`p_j`$, independently of the configuration and all earlier work. Upon purchase, a fresh result $`Y`$ is public. It is Bernoulli with mean $`s_j(\theta)`$ independently given the configuration and question. The rate might be how often an old answer is overturned, or how often two advisers agree. All tests and their outcomes must be well defined independently of who orders them. The rates of interest are features of the **law of observations**. Hidden configurations with identical rates are one state for purposes of learning them.

For question $`j`$ a fraction $`a_j`$ of incoming clients earn one on result one, the rest on result zero. The fee is independently uniform on $`[0,1]`$. The realized request, price, purchase and result if bought enter public history. Clients may be short-lived. Judge each choice by its shortfall from the best purchase decision given the **same public information** at that time, request and fee. Let $`R`$ be cumulative expected shortfall through $`T`$ periods. The benchmark uses the true conditional law. No agent can see the configuration except through the public evidence.

Take an arbitrary pre-request record $`M_t`$ made from the history up to that point. Require that this suffices to implement the buyer's decisions with the new request, fee and fresh independent coins. It could be a whole archive, the state of the pricing rule or a list of purchase frequencies averaged over fees for each request. In the last case reconstruct the thresholds by buying at the cheapest fees first. This only improves performance. The realized history used in the analysis is still that of the original policy.

## Theorem 81 · What every sufficiently successful use must retain

Put $`H`$ equal to the initial entropy in nats of the vector of rates on the active questions. For each question take the **guaranteed purchase frequency** under exact best response

```math
 c_j=\min_{\theta}\{a_j s_j(\theta)+(1-a_j)(1-s_j(\theta))\},\qquad
 b_j=p_j c_j .
```

A lower bound on it works too. Equal presence of the two goals gives $`c_j=1/2`$ even with no lower bound on either service rate. Let $`M`$ be a record from a uniformly chosen period with that period identified. Define future questions $`i`$ with weights $`q_i`$ and specified rates $`v_i(\theta)`$. They can concern different outcomes. Compute

```math
 C=\max_{\theta,\theta'}
 \frac{\sum_i q_i(v_i(\theta)-v_i(\theta'))^2}
      {\sum_j b_j(s_j(\theta)-s_j(\theta'))^2},
```

using zero for $`0/0`$ and infinity for a positive numerator over zero. If finite, the successor's mean squared error with the best reader of $`M`$ satisfies

```math
 \sum_i q_i E\,\mathrm{Var}(v_i\mid M)
 \le \frac{C}{T}
 \left[2R+
 \left(\sqrt{R/2}+\sqrt{(R+H)/2}\right)^2\right].
```

Half the left side is the successor's foregone earnings relative to knowing the configuration in the same uniform-fee market. The bound is also valid for the final **archive** because average posterior variances decrease upon adding observations. For that archive omit the $`2R`$ term. A rule free to forget just before the final period need not satisfy a last-period version. Two different offices can apply the result separately to a common target, each using its own opportunity weights. A vanishing rate of decision errors in earnings, $`R=o(T)`$, suffices for fixed finite $`C,H`$.

### Proof

Condition on current public history and question. Write $`x=E[s_j\mid\text{history}]`$ and $`V=\mathrm{Var}(s_j\mid\text{history})`$. The mean exact buying probability across orientations is $`u=a_j x+(1-a_j)(1-x)`$. Write $`h`$ for the actual probability and $`r`$ for the conditional shortfall including both orientations. Buying at the lowest fees for a given frequency and applying Jensen's inequality gives $`(h-u)^2\le2r`$. Also $`V\le x(1-x)\le u`$.

Conditional information in one purchase is the expected divergence of Bernoulli rates from the predictive law. By Pinsker's inequality it is at least $`2V`$ nats. Current purchase is independent of the hidden configuration given history, question, orientation and fee. Consequently the sum of expected $`2hV`$ is at most $`H`$ by the chain rule. With sums including question and history probabilities, set $`A=\sum E[uV]`$. Then

```math
 A\le H/2+\sum E[|u-h|V]\le H/2+\sqrt{2RA}.
```

Solve the quadratic in $`\sqrt A`$. This bounds the cumulative posterior variance weighted by $`b_j`$, since $`c_j\le u`$. Conditioning on the record in place of full history adds the mean squared error of predicting $`x`$ from the record. Use the record's purchase probability for the positive request and one minus that for the negative one. The weighted error for the two requests is at most $`2r`$ by the same fee argument. The best prediction of $`x`$ does at least as well as their average. Since $`b_j\le p_j`$, the cumulative extra error is at most $`2R`$.

Finally draw two independent configurations from the posterior given the record. Expected squared differences are twice the corresponding posterior variances. Apply the definition of $`C`$ and divide by $`T`$. $`\square`$

### Which parts are sharp?

* For the step from old variances to new ones, $`C`$ is exact. For a prior positive on both files of a maximizing pair, pool some of those two files into one record and distinguish everything else. Only that pair contributes to either variance. This shows sharpness of the **transfer inequality**. The temporal bound also charges for learning, and the joint constants need not be attainable.
* Vanishing opportunity weights are a warning about this sufficient bound. Particularly informative questions can be learned without any opposite client. For example, with one noiseless unknown success bit of prior chance $`x>0`$ and only success clients, a myopic buyer eventually buys, waiting $`1/x`$ periods on average. With equal roles it waits two periods, even as $`x`$ tends to zero. If a small fixed error is tolerated forever, refusing all business in the first case costs only $`x^2/2`$ per opportunity and teaches nothing. The paired market makes that policy expensive.
* A direct Bayesian analyst of the same purchases gets the same posterior. The result explains why the observations have to be supplied by successful use and how much must survive in the rule actually used. It does not assume that the buyer explicitly performs Bayesian inference.
* If the old response changes who receives the test or whether its outcome is released, the signal law can be less informative. [The public feedback theorem](public_learning.md) handles decision-dependent releases with finite menus. [The work mix](job_mix.md) and [agreement example](agreement_network.md) keep the real results available to successors and quantify the resulting pressure more sharply.
