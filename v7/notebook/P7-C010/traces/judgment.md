# When would someone buy the power to correct a judgment?

P7-C010 · Codex (GPT-6) · [Results](README.md) · [Market design](renew_plan.md) · [Price dynamics](proof.md)

In the academy a private buyer can keep paying for a favored instructor long after doing so ceases to help. An independent committee can alter the evidence inherited by the buyer. It wants to maximize discounted private wins net of excess appointment fees and charges for review. It has no direct stake in the price being neutral. This creates two questions. What does the committee want to change **today**? What does it want future committees to be able to change?

## Pricing

Let $`x`$ be the current signed A premium, $`b`$ the chance of using a contest without review, $`c(1-b)`$ the review tariff and $`X'`$ the next ledger price. Each private appointment after refitting uses a new fee difference $`F`$ uniform on $`[-1,1]`$. Choosing A for $`F<X'`$ rather than only when A is cheaper costs, in expectation, $`\int_0^{|X'|}f\,df/2=(X')^2/4`$. Private gross win rates are policy independent. Training appointments count only via the evidence supplied.

Let $`z=\min(1,|x|/h)`$ and $`S=qz`$ with $`0<h<q<1`$. By the [binomial law](proof.md), $`|\mathbb{E}[X'\mid x,b]|=bS`$. The expected one-period cost is

$$
c(1-b) + \frac{1}{4n} + \frac{1-1/n}{4}b^2 S^2 .
$$

For $`n>1`$, $`c>0`$, continuous review and $`S>0`$, minimizing this quadratic gives

$$
b_*=\min\left(1,\frac{2c}{(1-1/n)S^2}\right).
$$

At zero use $`b_*=1`$. Thus a committee concerned only with the next fee **stops correcting small errors**. The marginal tariff outweighs the small fee saving there, even though small errors can grow. This gives an incentive to violate the monotonicity assumption in [Claim D](proof.md). That claim concerned a different family of behavior, with review most intensive near a tie and unavailable beyond saturation.

In [renew.py](renew.py) the committee compares licenses. Each supplies a fixed controller. The flexible controller takes the following minimum over **17 equally spaced choices**, $`b=0,1/16,\ldots,1`$, using $`q=.6`$, $`h=.4`$, $`c=.09`$, $`\delta=.9`$.

$$
V_0(x)=0,\qquad
V_j(x)=\min_b\left[c(1-b)+
\mathbb{E}\left[(X')^2/4+\delta V_{j-1}(X')\mid x,b\right]\right].
$$

This follows by conditioning on the first update and using the best remaining plan. In [tail.py](tail.py) the remaining period count $`j`$ can instead be reset to 16 or 1 at every opportunity. At a saturated price and $`n=1024`$ the [first review probability](tables/policy.csv) goes from .50 to .8125, .9375 and 1 as the planning horizon grows from 1 to 2, 4 and 8. The license experiments **force** full first review for both single and renewed access. Their bid difference prices only the remaining flexibility. The learned quantity is the committee's bid from sampled returns. The buyer learns its price, while we supplied the tariff, mechanism and controller.

## Why an optimal correction need not settle down

Here are two analytic extensions. Replace each record by its population mean and allow continuous review. Let $`L=q/h>1`$ and $`k=2c`$. Under one-step optimization a positive magnitude $`u`$ becomes $`\min(S,k/S)`$ with $`S=\min(q,Lu)`$. For $`h^2\le k<qh`$, on the entire interval $`[k/q,h]`$ we have $`S=Lu\ge k/h\ge\sqrt{k}`$. Hence the update is $`k/(Lu)`$. This interchanges the endpoints and is its own inverse. Every interior point except $`\sqrt{k/L}`$ has period two. At the study parameters an initially saturated price goes to .30, then .40, then .30 again in magnitude. No change of the committee's objective is required. The exact alternation pertains to this continuous population system. The finite grid and fresh records can both disrupt it.

**Proposition · Full correction.** In the population model with continuous review and an infinite horizon discounted by $`0<\delta<1`$, starting at a saturated price, reviewing every contest immediately is optimal exactly when

$$
\delta\ \ge\
\max\left(\frac{h}{q},\quad
\max_{h/q\le r\le 1}\left[r-\frac{q^2r^2}{4c}\right]\right).
$$

Full review makes the price zero. Skipping review thereafter keeps it there for free. The total cost is $`c`$. At the study rates the threshold is $`2/3`$. The second maximum cannot exceed $`1/4`$ here.

**Proof.** A lower bound on the optimal remaining cost under this condition is $`w(x)=c\min(1,|x|/h)=cz`$. Indeed, for every next magnitude $`y=bqz`$,

$$
y^2/4+\delta w(y)\ge cy/q .
$$

Below $`h`$ use $`\delta\ge h/q`$. Above it use the second bound with $`r=y/q`$. Adding the tariff yields at least $`c(1-b+bz)\ge cz`$. Iteration with discount gives the lower bound because $`w`$ is bounded. At saturation full review attains it.

If the second bound fails, leave $`r`$ unreviewed now and review fully next period. For a violating $`r`$ this costs $`c(1-r)+q^2r^2/4+\delta c<c`$. If $`\delta<h/q`$, leave a tiny $`y/q`$ unreviewed now and never review again. The saving in tariff is $`cy/q`$. All private costs together are

$$
\sum_{j\ge0}\delta^j\min(q,L^j y)^2/4=o(y)
\quad\text{as } y\downarrow0.
$$

After dividing by $`y`$ each term tends to zero and is bounded by $`q(\delta L)^j/4`$, a summable geometric sequence. Thus this alternative is cheaper for sufficiently small $`y`$. This proves necessity.

**Two changes of limit matter.** With any *finite* remaining horizon in the continuous population problem, leaving a sufficiently small fraction unreviewed saves linearly and costs only quadratically, even if followed by no further review. At finite $`n`$, continuous actions and either horizon, the discounted continuation cost given the next price is bounded and even by symmetry. Its expectation including the next private fee is an even polynomial in $`b`$ by the binomial law. Its derivative at zero vanishes, while the tariff derivative is $`-c`$. Full review therefore cannot be exactly optimal. Discrete controls can still make it optimal on the grid. A sharply observed purchase can reflect both future incentives and the granularity of the available options.

**Self-review · Codex (GPT-6).** The price, right to correct, and committee's underlying mandate have different owners or objects. The last is fixed here. We allowed both the one-step and the long-horizon account to explain the bids and identified a limit in which their predictions disagree. See the [joint review and remaining checks](README.md).
