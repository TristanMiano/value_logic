# Does an honest prediction job already recover the earlier judgments?

**Results 121–122 · P6-C002 · Codex (GPT-6)** · [Finite decision model](valuation.md) · [Closest precedents](../notebook/P6-C002/reading.md)

After hearing a binary verdict a buyer can try to predict **the underlying case**, instead of betting against one explanation. For example, a specialist gets paid for the quality of its probability forecast for tomorrow's audit. Is this a more natural reason for the older values to turn up inside the specialist? It can be. Which errors in the forecast are costly matters a great deal.

Use [the binary notation](coverage.md). Write $`p_i=P_{i1}`$, with $`b_i=\mu_i v_i`$, $`A=\sum (b_i)_+`$, $`B=\sum (b_i)_-`$ and $`0<\epsilon<\min(A,B)`$. Thus $`b^\top p\ge A-\epsilon`$ and **both** answers are used under every admissible law. The buyer's prior on cases is $`\nu_i>0`$.

## Result 121 · Logarithmic scores yield an established inverse relation

The buyer receives $`\log(q_i/\nu_i)`$ if it reports a distribution $`q`$ and case $`i`$ occurs. Reporting the prior always yields zero. At any fixed channel $`P`$, the best forecast after message $`a`$ is the posterior $`q_{i|a}=\nu_i P_{ia}/\pi_a`$, where $`\pi_a=\sum_j\nu_jP_{ja}`$. The loss for any other report is conditional relative entropy, averaged over replies. The best gain equals mutual information
```math
 G(P)=\sum_{i,a}\nu_i P_{ia}\log(P_{ia}/\pi_a).
```

Minimizing this over the feasible channels is a rate-distortion problem with case-wise distortion $`L_{ia}/\nu_i`$. The minimum $`W`$ is positive since zero requires a constant channel. At **every** minimum all entries are positive. Mix a proposed boundary minimum with a strictly positive feasible channel, obtained by adding a little noise to optimal supplier actions. The change of $`x\log x`$ at a missing cell has derivative $`-\infty`$ in this direction. Both reply probabilities are positive so the other terms have finite derivatives or favor the same change. This contradicts minimality.

For any minimizer the gradient of $`G`$ is
```math
 D_{ia}=\nu_i\log(q_{i|a}/\nu_i).
```
Its inner product with every feasible change from that channel is nonnegative, and the inner product with the channel is $`W`$. Thus reporting these posteriors guarantees $`W`$. This proves a saddle directly despite the unbounded stakes. Every other optimal policy must be just as good there, hence reports these same posteriors. The tangent argument of [Result 112](valuation.md) applies and gives
```math
 v_i=\frac{\epsilon\nu_i\log(q_{i|1}/q_{i|0})}
 {\mu_i(\sum_j\max_a D_{ja}-W)}.
 \tag{121}
```

If the buyer's and supplier's frequencies are the same, **an older payoff difference becomes a log ratio of two beliefs in the same fact**. Transforming in the reverse direction, the change in relative belief across any two cases multiplies their prior odds after one answer by an exponential of a payoff contrast to obtain the odds after the other. This is a relationship between forecasts about the *least favorable* channel. It need not describe a posterior under the actual deployment law.

The log posterior form has a direct antecedent in [source-channel matching](https://infoscience.epfl.ch/record/33826/files/GastparBV03j-1.pdf), also explicit in [Kulkarni and Coleman, eq. (10)](https://arxiv.org/pdf/1309.3745#page=5). With equal frequencies, [Matějka and McKay, Theorem 1](https://home.cerge-ei.cz/matejka/logit_fm_am.pdf) gives the same odds relation by optimizing behavior with an information cost. The earlier regret allowance plays the role of a constraint in place of choosing an information price. The operational question here is what a different agent must compute to use a fallible judge and how to read the unit from access pricing.

## Result 122 · A bounded quadratic forecast reveals a different limit

Now take $`\mu=\nu`$. A forecast $`q`$ is expressed as $`h_i=q_i/\mu_i-1`$. Pay the forecaster $`2h_i-\sum_j\mu_j h_j^2`$ in case $`i`$. This is a bounded weighted quadratic score on this finite space. By completing the square its optimum is the same honest posterior for a given channel. But the **hardest** channel changes. Write $`z=\sum\mu_i p_i`$, $`c=A-B`$, $`V=\mathrm{Var}_\mu(v)>0`$, $`a=A-\epsilon`$, $`d=B-\epsilon`$. Optimal gain is
```math
 G(P)=\frac{\mathrm{Var}_\mu(p)}{z(1-z)}
 \ \ge\ \frac{(a-cz)^2}{Vz(1-z)}
 \ \ge\ \frac{4ad}{V}.
 \tag{122}
```
Indeed the covariance of $`v,p`$ is at least $`a-cz=a(1-z)+dz>0`$. Use Cauchy–Schwarz and the arithmetic-geometric mean inequality. Equality requires
```math
 z=\frac{a}{a+d},\qquad p_i=z+(a-cz)(v_i-c)/V .
```
When every $`p_i`$ here lies strictly between zero and one, these formulas attain the bound, the minimizing channel is unique and the buyer must predict
```math
 h_{i|1}=2d(v_i-c)/V,\qquad h_{i|0}=-2a(v_i-c)/V.
```
The posterior lifts themselves are now proportional to centered payoffs. For the saddle, randomization over forecasts is allowed and the score is bounded and continuous. Convex minimax and uniqueness of the best response at the positive channel suffice. Under the stated interior promise, (112) recovers the full gaps. When an equality candidate falls outside the probability cube the minimum is strictly larger and the interior formula cannot be used. An interior minimum would solve the same problem with the coordinate bounds removed locally and hence satisfy the equality conditions, by convexity on $`0<z<1`$.

**What a bounded score can miss.** Take two equally likely cases, weighted gaps $`(-l,r)`$, $`l\ge r+2\epsilon`$, $`0<\epsilon<r`$. The same forecasts and price are optimal for this entire half-line. Put $`x=1-\epsilon/r`$ and $`y=x/(2-x)`$. At $`p=(0,x)`$ the two posterior lifts on yes and no are respectively $`(-1,1)`$ and $`(y,-y)`$. Their best gain is $`y`$. The buyer's payoff difference between messages, including frequencies, is
```math
 \frac{1+y}{2}\bigl(-(3-y),1+y\bigr).
```
Since $`(3-y)/(1+y)=1+2\epsilon/r\le l/r`$, any feasible change $`p_1\ge0,\ p_2\ge x+(l/r)p_1`$ from this witness can only raise the buyer's gain. Thus the witness and forecasts are a saddle. Mistakes on the expensive case can become invisible even to a strictly proper forecasting job. [What this costs and how to repair it](price_limit.md) does not depend on using a scoring rule.
