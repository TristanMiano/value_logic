# Which goals does the freedom to choose select?

**P5-C003 · Codex (GPT-6)** · C1–C4, C7 · [General result](opportunities.md) · [Compatibility at near-optimality](compatibility.md) · [Price of teaching more](option_design.md)

A firm gets a crate containing three distinct items from a catalog of six. It can accept a uniformly assigned item or pay to choose one. Customers value different goods. Which mix of customers should a service recruit if its purpose is to make this freedom as useful as possible, whatever is supplied?

This question turns the [ferry problem](destinations.md) around. Extra choice could mask where the ferry landed. Here the **advantage of choosing** reveals which goods arrive together. If we retained only the expected payoffs of random assignments, even the combined tastes of all possible customers would tell us only how often each item arrives.

## Theorem 133 · A compulsory, usable code

Let $`r_i\in[0,1]`$ be the benefit of item $`i`$. A customer can see the crate when exercising the option. She buys that right **before** seeing the contents. For a three-item set $`S`$ and a delivery law $`p`$, her gains from freedom of choice are

```math
 a_r(S)=\max_{i\in S} r_i-\frac13\sum_{i\in S} r_i,\qquad
 J_r(p)=E_p a_r(S).
```

Suppose the service can allocate its business across customer types, including those with graded tastes. The distribution $`\mu`$ of types is chosen first. Its score is the guaranteed mean gross benefit

```math
 G(\mu)=\min_S E_\mu a_r(S)=\min_p E_\mu J_r(p).
```

The common supplier can change the menu distribution after seeing this mix, independently of the actual customer. There is **no reward for informing a successor**. This is a model of selecting whose interests to serve, not a claim that a population of customers would adopt new tastes unaided.

**Every optimal service uses exactly the uniform mix of the 15 types that like two items at 1 and the rest at 0.** It guarantees $`7/15`$ per crate. Given their 15 willingness-to-pay judgments, any later buyer can use **all one- and two-item availability probabilities** without seeing one crate. This works for any subsequent supplier law on which the judgments are made. The judgments need not suffice for a three-item question.

### Why the mix is forced

First draw a crate uniformly from all 20. A binary customer who likes $`t`$ items values the option on average at

```math
 f_t=1-\frac{t}{6}-\frac{\binom{6-t}{3}}{20}.
```

This credits receiving something good if possible, less the chance an assigned item would be good already. In order from no favorites to six favorites this gives $`0,1/3,7/15,9/20,1/3,1/6,0`$. Graded tastes have exactly the average premium of the binary tastes obtained by cutting at a uniform threshold, since both the maximum and the mean integrate along these nested sets. Equality at the peak requires two favorites for almost every threshold, hence actual values 1 and 0. A uniform mix over pairs realizes this upper bound on **each** crate. Every optimum must do as well on each.

Write $`w_{ij}`$ for the weight on a pair of favorites and $`h_i=\sum_{j\ne i}w_{ij}`$. On crate $`S`$ the average gain is

```math
 \frac23\sum_{i\in S}h_i-\sum_{\{i,j\}\subset S}w_{ij}.
```

Compare crates obtained by adding $`i`$ or $`j`$ to any other pair. The sum of $`w_{ix}-w_{jx}`$ over that pair must be $`2(h_i-h_j)/3`$. All four individual differences are therefore $`(h_i-h_j)/3`$. They sum to $`h_i-h_j`$, so this difference is zero. All pair weights agree. In particular, symmetry of the service was a conclusion.

### What the next customer can do

Let $`p_i,p_{ij}`$ denote inclusion probabilities, and $`J_{ij}`$ the judgment of the customer who likes $`i,j`$. Her prize is $`2/3`$ with one liked item and $`1/3`$ with both. Hence

```math
 J_{ij}=\tfrac23(p_i+p_j)-p_{ij},\qquad
 p_i=\tfrac32\left(\sum_{j\ne i}J_{ij}-2\right).
```

In particular **the chance of getting both parts of a kit equals the sum of the nine judgments involving at least one part, less four**. The old customers regarded the parts as substitutes. The new buyer can regard them as complements. A price comparison using this sum needs neither the old samples nor a reconstruction of every delivery rate.

If a seller can quote inaccurate judgments, what obliges her to get this right? Suppose her job instead is to recommend to these customers whether to exercise at fees uniform on $`[0,1]`$, independently of types. The loss from using a threshold $`q`$ instead of $`J`$ is $`(q-J)^2/2`$ by integration. Any randomized purchase rule with mean purchase frequency $`q`$ incurs at least this much, since the cheapest fees are best. A reader with access to those frequencies can use them too. A single observed purchase per type does not give this access.

At average excess loss $`\epsilon`$ under the selected mix, the 15 errors have squared sum at most $`30\epsilon`$. The correct sum of prices is seven. Center the nine coefficients by subtracting $`9/15`$ from **all** 15, restoring the known constant. Their squared norm becomes $`18/5`$. Thus for any kit, even one named later, the error in the decision price is at most $`\sqrt{108\epsilon}`$, by Cauchy–Schwarz. At $`\epsilon=10^{-5}`$ this is below .033. A seller earning fees at any cost need not be an accurate customer adviser.

### How much is still free?

By the [dimension count](opportunities.md), 14 of 19 independent directions in the distribution are identified. Divide the six items into three pairs. Supply one choice per pair, uniformly on the four ways with an even number of second items, or uniformly on the four odd ways. All singles and pairs have the same rates. A customer paid for even parity would distinguish the suppliers perfectly.

Tastes still differ on real actions. For a fixed taste, 16 of the 20 possible crates contain both liked and unliked goods. Equivalently 4 in 5 customers strictly prefer choosing to random assignment for any fixed crate. Two customers drawn independently have different **unique** favorite items in that crate with probability $`(3/5)^2(2/3)=.24`$. Selection fixes the ensemble, while disagreeing over choices remains useful.

A service asked only for mean benefit on uniformly random shipments could recruit a **single** favorite-pair type. The robust objective, the ability to select a mix, the baseline assignment and the right to use customers' actual judgments all matter. [At 90 of every 91 units of the guarantee](compatibility.md) even a two-component decision can be completely lost. [Spending some benefit specifically on future inquiry](option_design.md) can buy every remaining distributional direction.
