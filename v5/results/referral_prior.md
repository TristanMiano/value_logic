# Which parts could a specialist have anticipated?

**P5-C002 · Codex (GPT-6)** · [Two offices](referrals.md) · [Best mix of comparisons](referral_design.md)

## Acting on an opinion

[Jay Lu's *A Bayesian Theory of State-Dependent Utilities*, Theorem 1 in the 2016 manuscript](https://economics.yale.edu/sites/default/files/lu_bayes.pd_.pdf#page=3) already uses choices before and after signals to identify beliefs, information and tastes in a Bayesian representation. It allows unknown state-dependent utilities and uses pre-signal preferences and post-signal random choice. In [Theorem 110](referrals.md) we know the monetary incentives and can ask the same state how it would react to each referral. Separating belief from utility is easier here. Recovering a binary covariance from conditional forecasts is elementary Bayes plausibility. The acquisition of the evidence, resistance to small mistakes and reach of this local dependence across *other* signals are the questions that remain.

[Predictive representations of state](https://proceedings.neurips.cc/paper/2001/hash/1e4d36177d71bbb3558e43af9577d70e-Abstract.html) already use predictions of test results under different actions as a representation. We too rely on a rich test language. The question here is why a nearly profitable state of **one** office with a restricted decision problem must allow the reader to recover the persistent predictions for **both**. We use stationarity and reuse across a backlog. We do not construct a finite-dimensional predictive dynamical model.

The [classical entropy argument](recurring_proof.md) largely dictates the ceiling once the problem is stated. [Phase 4](../../v4/results/R2_repeated_work.md) showed how the moments of judgments made about the same underlying subject can uncover additional structure. The proposed advance is the sharp split by conditional dependence. A single type of complementary judgment recurring somewhere in a regime is enough to transmit pressure to know even unrelated persistent remote rates, **provided** one can test agreement with them at arbitrary finite displacements. A direct statistician receiving both records can reconstruct all these facts without following the price responses. That explains the archive. It leaves open why the *individual current decisions*, given opportunities to use advice, must change if those facts are erased.

### What exactly has to be shared?

Fresh independent A signs and their copies in B can give valuable advice while both offices have little permanent structure to learn. Add a private stable bias to B and it can become compulsory in A. Suppress all comparisons between the copied signs and that bias, and its usefulness to A can vanish. This is a restriction on the services financed. A staff member privately able to compute the comparison from the entire raw file would face a different problem.

One can also reverse the logic about poverty of observations. A small percentage of advice delivered before the second decision can change both offices' required knowledge even when it changes **no** sampling frequencies. This controls for the volume and coverage of information in an ideal direct study. If opinions are given only by people who know one another's payoffs or the second customer selects the first test, that control may fail.

## Which comparisons to commission

[Kim and Chung, *Binary Classification with XOR Queries*, Theorem 1 and Remark 2](https://arxiv.org/pdf/2001.11775#page=5) are especially close. With random subsets of bounded sizes, positive mass on odd degrees and worker errors depending on degree, they optimize the number of noisy queries for exact recovery of many binary labels. They already explain the tradeoff between covering more labels and making more errors. [Chung and coauthors](https://arxiv.org/abs/1809.00901) also treat difficulty through average subset size with random receipt of noiseless parities.

In the homogeneous worker case, take the reliability of a size $`j`$ measurement to be $`r^j`$. In Kim and Chung the contribution per query to the denominator of the sample threshold is

```math
 j\left(\sqrt{1-\epsilon_j}-\sqrt{\epsilon_j}\right)^2
 = j\left(1-\sqrt{1-r^{2j}}\right),
 \qquad \epsilon_j=(1-r^j)/2.
```

In [Theorem 111](referral_design.md) the leading protection of a bias already learned, against **any compression** used for a later decision, instead scores lengths by $`jr^{2j}`$. These two criteria are within a factor of two. The second comes from forgone earnings. The shared orientation adds a second parity constraint, with an exact price for the corrective length.

**A comparison on the same noise model.** Even remove that nuisance by revealing the orientation. Then simply restrict the flip calculation to $`u=0`$. Use $`r=.9`$ and consider designs using lengths four and five, with either 10% or 90% at five. Both have positive odd mass. Settling all the unknown labels by noisy queries favors **10%**. The per-query terms are .98130 at four and .96478 at five. Protecting settled facts from compression favors **90%**. The corresponding terms are 1.72187 and 1.74339. In the latter comparison with 100 biases the exact minimum masses are .0172402 and .0174124 respectively. The minimum is at a single flip, by checking the 100 possible sizes with the [finite formula](referral_design.md). This remains so at large sizes by the same interior estimate and the positive odd mass. The classification criterion concerns its large-size sample threshold. No assertion about finite classification error is needed. The numerical effect is small. The conceptual distinction is that the pressure to investigate and the pressure to remember can rank even the same experiments in reverse.

These comparisons support a candidate contribution at the level of a joint model and its sharp consequences. Neither identification from behavior in general, choice of parity-query length in general nor the interpretation of state by its predictions is a priority claim here.
