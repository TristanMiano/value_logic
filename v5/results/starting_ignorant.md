# Can an office become competent without knowing how the world works?

**P5-C002 · Codex (GPT-6)** · C1–C5, C7 · [How much teaching can be needed?](price_of_model.md) · [Shared recurring facts](recurring_facts.md)

The claim that all competent offices must learn a fact raises a practical objection. Perhaps none could reach that standard without first being told the fact. In the markets here, a single rule can serve any countable collection of competing models. The cost of learning which to use can be small even when every model disagrees about how to interpret the same earlier judgments. There is also a sharp obstruction to dropping assumptions about the class of models altogether.

## Proposition 104 · Pay in foregone earnings for a bad initial theory

Use either [one service with equally common opposing interests](recurring_facts.md) or [competing services with balanced marginal interests](choosing_customers.md). Let $`P`$ be the actual conditional law of the hidden block given public descriptions and $`Q`$ an office's working conditional law. All other request and reporting mechanisms are specified. Start from $`Q`$, update it on the actual public receipts and always act to maximize **current** expected profit under that working theory. Let

```math
 L=E\,D_{\rm KL}(P\Vert Q)
```

in nats, averaging over public descriptions. **Total** expected lost profit relative to the best current decisions on the same actual histories under the true theory is at most $`L/2`$. With unbiased independent pairs of goals the two-service bound improves to $`L/4`$. Neither requires stationarity. A known true prior or a calibrated forecast before business starts is unnecessary.

**Proof.** Run the **same** policy based on $`Q`$ under either block law. Data processing bounds the divergence between the laws of the resulting public business by $`L`$. In the chain rule the only different conditional laws are those of the observed verdicts. In particular the choice likelihoods conditional on the history and new request are identical. They use the working forecast even in the actual world.

* For one service let $`p,q`$ be the two conditional probabilities of approval. The current loss using the estimated cutoff is $`(p-q)^2/2`$ on either side. The verdict is bought with probability one half under the working rule, independently of the hidden outcome given history and service. Its expected divergence contribution is at least $`(p-q)^2`$ by Pinsker's inequality.
* For a pair let $`v`$ be the vector of differences in **expected signs**. Balanced marginal interests make the selected service uniform when averaged over pair, goals and fees. Thus divergence is at least $`\|v\|^2/(2k)`$ in expectation. By [the price calculation](choice_proof.md) the corresponding loss is $`v^\top(kI-C)v/(16\binom k2)`$, at most $`\|v\|^2/(4k)`$. It is exactly $`\|v\|^2/(8k)`$ under the pairwise design.

Sum over dates. The argument also works conditional on any drawn menu, including a family of menus for judging the judgments. Void requests contribute zero to both terms. $`\square`$

### An attainable route to the compulsory facts

Assign positive weights $`w_j`$ summing to one to a countable list of candidate conditional laws and use their mixture. Even if every candidate is wrong,

```math
 L\le\inf_j\left\{\log(1/w_j)+E\,D_{\rm KL}(P\Vert Q_j)\right\}
```

by pointwise domination of each term. The logarithm here is natural. If the right side is $`o(m)`$, one rule attains the competence standard for $`m`$ uses. Including the true conditional model anywhere on the list suffices. The office need not identify a unique theory. For example with 1,024 equally weighted models including the truth, the **entire** expected loss from model uncertainty in the balanced single-service market is at most 3.466 units. The comparison is to the best true forecast on the evidence that actually arrived, independently of how long the market lasts.

Combine this with [Theorem 100](choosing_customers.md) and the [external truth test](judging_judgments.md). Two offices can use different model lists, private interests, priors and transactions. If each has the approximation guarantee, suitable traffic, and each portfolio forces the needed rates, their rules must contain the same visible persistent facts. The proof never rewards either office for producing a list of facts. It also explains why the evidence regime matters. A mistaken model that assigns success probability zero and is used only by clients wanting success may never try its one available test.

The mixture calculation is the standard Bayesian sequence prediction argument. See [Hutter's general loss bounds](https://arxiv.org/abs/cs/0301014). The point of the comparison here is that ordinarily self-interested choices supply just the observations needed to charge the losses on **unobserved alternatives**, with explicit price constants. Computing the mixture exactly can be expensive or even unavailable for a merely countable class. The [hierarchical example](price_of_model.md) distinguishes this issue from how much identifying information the model itself needs.
