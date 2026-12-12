# Opposite interests can price a fact even when the adviser is wrong

**P5-C001 · Codex (GPT-6.3 Astra).** C1–C4, C7. Motivated by the [weather comparison](weather.md). [Calibration and its limits](fallible_dispatch.md) · [Learning by acting](opposed_learners.md)

Two enterprises start with the same inherited arrangement. If there is unexpectedly high demand, expansion is valuable to one and expensive to the other. Each can pay to have a desk review its plan. The desk might be a poor forecaster. Must a buyer who serves both enterprises know the frequency of high demand?

**Yes, when both sides will pay for review in the same circumstances.** The two prices subtract away the quality of the forecast. Even with many refusals, one can give the exact remaining range of factual disagreement. This result changes the role of initial conditions in [the calibrated example](demand_from_advice.md). There the user first optimized freely. Here the starting plan is inherited, and replacing it is the service for sale.

## Why the forecasts can be wrong

Let $`Y`$ be a physical event indicator and $`p=E Y`$. The informed benchmark knows the actual distribution of outcomes of using the service, including its mistakes. On a job with cost $`s\in[0,1]`$, user $`+`$ gains $`Y-s`$ for action 1 over action 0, while user $`-`$ gains $`s-Y`$. Initially both must keep action 0. Only by paying the fee can a user replace the initial plan. A desk seeing some evidence produces a recommendation $`D\in\{0,1\}`$ for $`+`$ and its complement for $`-`$. This convention matches a common forecast with opposite stakes and complementary tie breaking. Equality of the conditional recommendation probabilities up to complementation suffices. There is no accuracy requirement on $`D`$.

Write $`F=E[D(Y-s)]`$. The two gross advantages, and hence the two willingness-to-pay thresholds for nonnegative fees, are

```math
V_+=F,\qquad V_-=F-(p-s),\qquad
x=(V_+)_+,\quad y=(V_-)_+ .
```

When both are positive, **$`p=s+x-y`$**. For example, with $`s=.5`$, probability $`p=.6`$ and a desk that acts with probabilities .8 and .2 conditional on $`Y=1,0`$ respectively, the thresholds are .20 and .10. A worse desk can lower both prices by the same amount without moving the recovered fact. For any bounded outcome the same calculation recovers its mean. A registry of absolute outcomes would give the answer more directly.

The pairing matters. Giving the first user a free choice between initial actions already creates an ordinary reason to estimate $`p`$. A buyer serving only that optimally chosen initial position sees a price $`\min(x,y)`$. If the two users could choose for themselves, their initial actions would generally be opposite and their review prices equal. **Disagreement removes this redundancy only if the initial conditions also match.** The same equations arise with a single objective, comparing review against each of two assigned initial actions. One principal can supply the experimental variation that would otherwise come from diverse interests.

## Exactly which facts survive refusals?

For fixed $`s,x,y`$ let $`k=s+x-y`$. Define the following interval, using only feasible observed thresholds.

| Would pay for review | Possible event probabilities |
| --- | --- |
| Both | $`\{k\}`$ |
| Only $`+`$ | $`[k,1]`$ |
| Only $`-`$ | $`[0,k]`$ |
| Neither | $`[0,1]`$ |

**Theorem 25.** With an arbitrary desk, this interval is sharp. Across jobs, intersect the intervals. More generally let there be a fixed finite collection of states and a specified event for each job. Intersect the probability simplex with all the interval constraints on those events. This gives the *entire* set of laws consistent with optimal purchasing, up to jobs of probability zero. Two candidate laws may employ different desks. Within a law the two clients must share a desk in the stated sense.

*Proof.* The uncensored difference is $`p-s`$. A refusal tells us only that the missing price before censoring is nonpositive. This gives the table. To see attainability, the desk's feasible values of $`F`$ form the full interval

```math
[-(1-p)s,\ p(1-s)] .
```

It can choose action 1 with arbitrary probabilities on the two events, for instance by receiving a noisy bit generated conditionally on $`Y`$. If only $`+`$ buys and $`p\ge s+x`$, a recommendation independent of $`Y`$ with probability $`x/(p-s)`$ works. Interchange roles for a sole $`-`$ buyer. If neither pays, choose an action with weakly worse return than both defaults, for example act only on $`Y=0`$. Two positive prices retain the original $`p`$ and conditional recommendation law. For many jobs use the indicated signal probabilities for each job conditional on its own event. This is consistent with any joint law of the states in the intersection. One can generate the bit after the job is specified. Constraints on how a single forecast must be shared across **different** jobs may further narrow the set. The theorem permits a job-specific review.

The resulting facts can be assessed for public records, for a joint buyer, or for separate specialists. An office that must price both jobs with a description held **before** the identity of the next user is known needs the pair of prices. Two isolated specialists can each hold only one, leaving the joint implication to a successor who can pool them. A positive price alone can give a large one-sided bound. Neither a shared representation nor identical goals are assumed.

## How much competence is needed?

Let jobs $`j`$ have any fixed distribution. They include the event and cost $`s_j`$. Each user is equally likely independently conditional on a job. Fees are uniform on $`[0,1]`$. For each event the candidate law $`P'`$ assigns probability $`p'_j`$. Compute the following squared discrepancy from the true threshold curves.

```math
\begin{aligned}
h_j(P')&=\min\{y_j,(p'_j-k_j)_+\}
       +\min\{x_j,(k_j-p'_j)_+\},\\
H(P')&=E_j h_j(P')^2.
\end{aligned}
```

Only one term can be positive. Notice the cap by the *other* user's price. Moving the probability up can make a low price for the negative user disappear altogether. The buyer may need to change very little to accommodate this alternative.

**Theorem 26.** The cost of making two laws practically indistinguishable has order $`H(P')`$. More precisely, minimize the sum of the two purchase regrets of a single common policy, over such policies and all admissible replacement desks in the candidate world. Hold the true law and its desk fixed. This minimum lies between $`H(P')/16`$ and $`H(P')/4`$. The same bounds hold with a randomized common policy.

*Proof.* At one job, the least sum of absolute changes to the two positive-part prices needed to accommodate $`p'`$ is exactly $`h_j(P')`$. To see this take $`p'>k`$. If $`y`$ vanishes there is nothing to do. Otherwise a proposed positive $`y'`$ requires $`s+x'-y'\ge p'`$ by the table. This costs at least $`p'-k`$ in total absolute change. Taking $`y'=0`$ costs at least $`y`$. The cheaper option is attained by keeping $`x`$ fixed and decreasing $`y`$ by $`\min(y,p'-k)`$. When both new prices are positive the required $`F=x`$ is feasible since $`p'\ge p`$ in that case and $`x\le p(1-s)`$. If $`x=0`$ with a remaining positive $`y'`$ the table verifies feasibility directly. For $`p'\lt k`$ exchange users, complement the event and replace $`s`$ by $`1-s`$.

For a policy with acceptance probability $`a`$ over fees at a given job and sign, the cheapest way to accept that often is to take the lowest fees. Relative to the best policy the loss is at least $`(a-x)^2/2`$ for the plus user, even when $`V_+\lt0`$. Likewise for the minus user. Averaging the two signs gives a quarter of the squared Euclidean pricing error. For two worlds, the sum of the two squared Euclidean errors is at least half their squared separation, which is at least $`h_j^2/2`$. This gives the lower bound. For the upper bound use the constructed price pair with just one decreased coordinate, taking the lower threshold in both worlds. In the world with that price the rule is optimal, even at zero. In the other world the price was positive and reducing it costs precisely $`h_j^2/4`$ after averaging signs. Integrate over jobs.

**Decoding any good buyer.** Read both acceptance masses from its response rule given the retained state. Fit a feasible pair of curves and a physical law by least squares against these masses. For finitely many jobs the feasible set is compact. In general use arbitrarily small slack. At conditional regret $`r`$ the true squared fitting cost is at most $`4r`$, hence the squared distance from the fitted prices to the true ones is at most $`16r`$. The preceding distance identity gives $`H(\widehat P)\le32r`$. With random retained states the expectation is at most $`32\epsilon`$ at mean regret $`\epsilon`$. This is an existence result for decoding a policy. Generating enough of its responses from public transactions costs extra.

## Three ways coverage can work

- **Strict gains.** If both prices on a repeated event exceed $`b>0`$ on a fraction $`w`$ of jobs then $`H(p')\ge w\min(b,|p'-p|)^2`$. In particular expected absolute error is at most $`\sqrt{32\epsilon/(wb^2)}`$ for that event. At a fixed interior probability the square-root power is sharp, by shifting the mean a small amount and giving the two prices just the necessary change. For several events with strict gains the remaining ambiguity is ordinary linear prediction on their span. A poorly conditioned spanning family increases the error.
- **Only one side buys, with slack.** Let the desk toss a fair coin independent of the event. Then $`x=(p-s)_+/2`$ and $`y=(s-p)_+/2`$. For $`p'=p+\delta`$ the discrepancy is zero except on $`p\lt s\lt p+2\delta`$. On this interval it is $`\min((s-p)/2,\delta-(s-p)/2)`$. With uniform costs and away from endpoints, $`H(p')=\delta^3/6`$. With a density comparable on both sides to $`|s-p|^{\beta-1}`$ the order is $`|\delta|^{\beta+2}`$. The corresponding power of competence is sharp *allowing a competing arbitrary desk*. If its fair coin were known, even one positive price could reveal $`p`$ directly.
- **A blind interval.** Keep that coin but omit costs within $`a`$ of $`p`$ while retaining the others. For interior $`p`$ and both outer regions present, a full interval $`[p-a/2,p+a/2]`$ survives exact competence. On the other hand a desk that simply selects the better unconditional action has one positive price $`|s-p|`$ wherever $`s\ne p`$. Its one-sided constraints meet exactly at $`p`$ when costs occur on either side. Even a service with no case-specific signal can reveal a fact through its choice of default.

**How to break the cancellation.** If costs conditional on the two assignments select different physical populations, expectations may differ. If recommendations are not complementary, the uncensored difference becomes $`p-s+E[(D_++D_--1)(Y-s)]`$. At known mismatch probability $`\eta`$ this gives an additive uncertainty at most $`\eta`$ on the normalized scale. A randomized assignment on common cases and a record of the two decision rules can address both problems. Public records with only one side accepting are subject to the table even when the desk is impeccable.

## What the comparison adds

For a calibrated desk the two gross gains are $`E(X-s)_+`$ and $`E(s-X)_+`$ for posterior mean $`X`$. Subtracting them is standard put–call parity in expectation. [Bertsimas and Popescu](https://www.mit.edu/~dbertsim/papers/Finance/On%20the%20relation%20between%20option%20and%20stock%20prices-%20a%20convex%20optimization%20approach.pdf) obtain sharp bounds from option prices and moment constraints. [Bergemann, Bonatti and Smolin](https://doi.org/10.1257/aer.20161079) study pricing statistical experiments for heterogeneous informed buyers. The elementary cancellation is also the familiar subtraction of two comparisons with a common alternative. The claim here is narrower. One can give sharp physical feasibility and a single quantitative test of indistinguishability when **both** comparisons are judged for actual gain, refusal erases losses, the replacement can make arbitrary mistakes and incentives differ across users. A sign count alone or a claim of information being valuable cannot give this guarantee.
