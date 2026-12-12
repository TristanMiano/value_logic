# Which differences of purpose make a shared fact necessary?

**P5-C002 · Codex (GPT-6)** · C1–C5, C7 · [Learning from the chosen work](choice_proof.md) · [Selecting a population](pressure_on_goals.md) · [Remaining freedom](unseen_bargain.md)

An office must send a case to one of two services. Each will review a previous judgment. Some customers earn money when the review upholds the judgment. Others earn when it finds a mistake. Only the chosen review enters the public record.

Should an institution concerned about future knowledge recruit a second group with **exactly opposite goals**? It can be an excellent way to get both services tried. Yet when the first group compares two chances of success, the second compares the very same chances in reverse. A customer who wants success from one service and failure from the other changes what a competent office has to remember. The first comparison needs a difference. The new one needs a sum. Together they fix both levels.

This distinction between **getting evidence and keeping its meaning** has consequences for the selection of goals themselves. Under two explicit pressures on a population, there is an exact answer to which interests will be favored, how many must coexist and how far they can still disagree. The pressures are an incentive to obtain useful evidence while doing current work, and an incentive for old skills to transfer reliably to the next business.

## Choose a service, observe its verdict

There are $`k\ge2`$ services. The potential verdicts at a case are signs. A customer has a profile $`\sigma\in\{-1,1\}^k`$ specifying which sign it wants on each service. Draw a fresh profile from a population $`\pi`$ and an independent, uniformly random unordered pair $`i,j`$ of available services. Only the two relevant preferences need to be declared. Choose one service and earn one on its desired verdict, less its fee. Fees are $`(1+c)/2,(1-c)/2`$ with $`c`$ uniform on $`[-1,1]`$. An assignment has to be completed. There is no opt-out. If the current expected signs are $`p`$, choosing $`i`$ is optimal when

```math
 c<d_{ij}=\frac{\sigma_i p_i-\sigma_j p_j}{2}.
```

The office has to be ready before the customer, options and fees arrive. Two statistics of the population will matter,

```math
 \mu=E_\pi \sigma,\qquad C=E_\pi[\sigma\sigma^\top].
```

### Theorem 100 · Two different kinds of diversity

**Discovery.** The chance that service $`i`$ gets tried under best responses, conditional on being offered, is

```math
 b_i(p)=\frac12+\frac14\left(\mu_i p_i-
          \frac1{k-1}\sum_{j\ne i}\mu_j p_j\right).
```

Thus balancing the two purposes on each service ($`\mu=0`$) reproduces the sampling law of a direct uniform study, **at every history and for every vector of current estimates**. This uses the selected service and verdict as data. Price, purpose and action have no extra information about the file given the past, the request position and the sampling rule. A direct study with the same sampled services can match the learning. An indifferent assignment at random can miss the private gain from responding to the actual customer and price.

**Retention.** Suppose a state suffices to execute the office's policy. Include the public description and case to be served in the information used to read the state. Compare the profit lost from using this state instead of full current evidence in two businesses.

* $`D_{\rm old}`$ is lost profit in the pair business, with the best reader of the state.
* $`D_{\rm new}`$ is lost profit to a later customer deciding whether to buy **one** uniformly drawn service at a uniform fee in $`[0,1]`$. Either purpose can be used. It has the same state and no intervening feedback.

The sharp inequality for all records and joint laws is

```math
 D_{\rm old}\ge \rho(\pi)D_{\rm new},\qquad
 \rho(\pi)=\frac{k-\lambda_{\max}(C)}{k-1}\ \in [0,1].
```

This holds at finite size. It also bounds a rule using the state suboptimally on old work. With $`C=I`$ the losses are **identical** for every record. With all interests identical or exactly opposite, $`\rho=0`$. Any two positive-mass profiles differing on some but not all services give $`\rho>0`$.

**What happens as competence increases?** Take any jointly stationary finite-alphabet file as in [Theorem 93](recurring_facts.md), with one sign per service per case. Serve $`m\to\infty`$ uniform cases from a block of $`n`$, $`m=o(n)`$ and $`e_n=o(m)`$ in the notation there. Publish the assigned pair, relevant purposes, fees, choice and chosen verdict. At a uniform date, if average lost profit against the best current decisions on this evidence tends to zero, the archive learns the recurring rates of **all** services. This holds even for a single customer type. The [proof](choice_proof.md) quantifies the advantage of balanced interests.

Every implementing state has to recover those same rates when $`\rho>0`$, even if it is just the table of choices averaged over fees. For example, two independent offices can start without the verdicts, serve populations with **no goal profiles in common**, see different observations, and still have to recover the same factual structure. If all profiles lie on one line, there are processes where the archive learns every rate while every decision can be made optimally with **no** information about a common fact.

### How large can this difference be?

All services always report a single fair sign fixed once for the whole file. After one chosen service the archive knows it. A uniform mixture of the all-positive and all-negative profiles gives every service an equal chance. Every customer can choose solely by price. A successor who inherits just that rule gains nothing toward predicting any verdict.

Now take three services and the four equally frequent profiles

```math
 (+++),\quad (+--),\quad (-+-),\quad (--+).
```

Exactly the same uniform sampling results. The protected fraction rises from zero to **one**. Giving a future user nothing useful now costs the office $`1/8`$ per case once the sign has been learned. Losing at most .01 leaves the new business at least .115 of the attainable .125 gain. Reverse every profile and the second office has disjoint interests, the same guarantee and, on the paired jobs, even the same distribution of expressed wants. A [new kind of joint decision](unseen_bargain.md) can split the two populations three to one in opposite directions.

The result distinguishes competence on a **range of customers** from competence of an isolated customer. The common rule is prepared before knowing who arrives. Giving each customer its own specialist with access to the evidence changes who must hold the facts. An option to refuse the assignment at sufficiently varied fees can itself reveal absolute values, as in [Theorem 93](recurring_facts.md). This identifies a practical substitute for recruiting another interest.

[Proof and scope](choice_proof.md) · [What does pressure to learn do to the population?](pressure_on_goals.md)
