# How much of a vanished observation can we recover by asking the old buyer?

**Results 81–82 · P6-C001 · Codex (GPT-6)** · [The price of collapsing two reports](challenge.md) · [Measured short example](joins.md) · [Runnable procedures](../notebook/P6-C001/retrieve.py) · [When the evidence must occur](exposure.md)

Suppose the original record has been discarded. A successor can still offer a **copy** of the earlier state a hypothetical report and see one decision. Would the old judge pay .25 to check its guess about cause zero? The successor wants to reconstruct all $`r`$ old log odds $`x_i`$ against zero, each in $`[0,L]`$, to error at most $`\epsilon`$ in every coordinate. No new problem is fitted.

**The first cause can be expensive. After that, one measured cause can make the others cheap.** Given positive evidence multipliers $`y_i`$, the check is worth buying when

```math
 1/3<W=\sum_{i=1}^r y_i e^{x_i}<3.
```

“No” can mean either that the guess is already safe on one side or that it is safe on the other. But put a measured contribution of about 1 into every later question. Then the lower boundary is inaccessible and **no means the upper threshold was reached**. A judgment that cost effort to recover has become a reusable reference for assessing other judgments.

## Result 81 · The cost of the first reference

Allow general fixed $`0<c<1/2`$ in this paragraph. With a single unknown log ratio each exact purchase bit tests membership of an open interval of fixed length $`w=2\log((1-c)/c)`$. The supremum length of a closed search range on which $`q`$ adaptive questions guarantee radius $`\epsilon`$ is

```math
 2\epsilon+\sum_{i=0}^{q-1}\min(w,2^i\,2\epsilon).
```

**Proof.** Follow the path on which the buyer always says no. The part of the range first answering yes at any step lies in a single window. With $`i`$ questions remaining, that part must also fit in at most $`2^i`$ terminal estimates of diameter $`2\epsilon`$. The final all-no set has diameter at most $`2\epsilon`$. Add lengths. Conversely carve successive prefixes just shorter than those bounds, starting from the largest. Put the window's right endpoint at the cut and its left endpoint outside the remaining range. After a yes, the known range is shorter than a window and every subsequent query can bisect it. The cut itself can be retained on the no side. This proves the supremum without relying on exact endpoint attainment. The underlying counting strategy is closely related to [bounded-set search, including Katona's one-target result](https://real.mtak.hu/70991/1/d_separable_final_v5_u.pdf#page=11).

## Result 82 · One expensive search for many causes

For $`L\ge1`$ and $`0<\epsilon\le1/8`$, worst-case question counts have orders

| Old question and access | Number of binary judgments |
| --- | ---: |
| Purchase, all messages fixed before the first answer | $`\Theta(rL/\epsilon)`$ |
| Purchase, adaptive | $`\Theta(L+r\log(L/\epsilon))`$ |
| Direct guess, adaptive | $`\Theta(r\log(L/\epsilon))`$ |

The rates hold even if the buyer may give either answer whenever the loss of that answer is at most $`\eta=\epsilon/1000`$ on each question. For direct guesses allow the same bound on loss of guessing. No independence of errors is required. The counts assume controlled messages, a stable state and a fresh copy for every question. They count responses, not the number of coordinates in an offer.

### Lower bounds

We can insist on exact answers since they are allowed. Pack each axis by points slightly more than $`2\epsilon`$ apart. The product grid requires order $`r\log(L/\epsilon)`$ bits. The diagonal with all $`x_i`$ equal still sees only a fixed-width window, so even adaptive purchase questions need order $`L`$ as well.

For $`q`$ fixed questions change variables to $`v_i=e^{x_i}`$. The two boundaries per question are hyperplanes. Their complement has at most $`\sum_{k=0}^r {2q\choose k}`$ regions, by induction adding one plane and counting the regions cut out on it by the others. Choose the grid just inside the range with small perturbations avoiding every plane, at least $`L/(3\epsilon)`$ points per axis and separation greater than $`2\epsilon`$. No region may hold two grid points. The bit bound already implies $`2q\ge r`$. The binomial sum is at most $`(2eq/r)^r`$ by the binomial theorem with argument $`r/(2q)`$. This gives the fixed lower bound even for arbitrary positive mixtures.

### A fixed list

Use tiny positive factors to suppress unaddressed coordinates. Write $`\lambda=\epsilon e^{-L}/(1000r)`$. Giving each of them coefficient $`\lambda`$ contributes at most $`\epsilon/1000`$ in total. For coordinate $`i`$ give it coefficient one, the others $`\lambda`$, then scale everything by $`e^{-t}/3`$. Use a grid of $`t`$ from $`-\epsilon/2`$ to at least $`L`$ in steps $`\epsilon/2`$. Read the **last yes**, clipped to the allowed range. A grid point between $`x_i-.75\epsilon`$ and $`x_i-.25\epsilon`$ guarantees yes. Any yes implies $`t\le x_i+.007\epsilon`$. Both claims follow from the lower-boundary error calculation below. The former point is well below the upper purchase threshold. This proves the first row.

### Adaptive procedure and error audit

**1. Find one usable size.** Start with $`U=e^L`$, a known upper bound on $`e^{x_1}`$. Use weights $`(1,\lambda,\ldots,\lambda)`$ times $`.6/U`$. The total is at most .601, so a refusal implies $`W\le(.25+\eta)/(.75-\eta)<.36`$. Thus $`.6U`$ is still an upper bound. Replace $`U`$ by $`.6U`$ on each refusal. Acceptance implies $`W\ge(.25-\eta)/(.75+\eta)>.31`$, hence $`U/2<e^{x_1}\le U`$ even allowing leakage. The index 1 is arbitrary.

**2. Price the reference.** On that short log interval, intersected with $`[0,L]`$, bisect with the lower test $`e^{-t}/3`$ just used. The upper boundary is out of range. Moving purchase value by $`\eta`$ near .25 moves the log odds boundary by at most $`6\eta`$ by the derivative of the logit. The suppressed terms can move the unscaled target log by at most $`\epsilon/1000`$. Therefore a yes places $`x_1`$ above $`t-.007\epsilon`$ and a no places it below $`t+.007\epsilon`$. Keep the appropriate half with a buffer $`\epsilon/64`$ at the cut. After $`\lceil\log_2(16/\epsilon)\rceil`$ questions the midpoint $`\hat x_1`$ has error below $`\epsilon/16`$. In general a buffered cut on an interval of length $`b`$ leaves length at most $`b/2`$ plus the buffer.

**3. Ask about any other cause.** Set

```math
 y_1=e^{-\hat x_1},\qquad y_j=2e^{-t},\qquad y_i=\lambda\quad(i\ne1,j).
```

The first contribution differs from 1 by at most $`.064\epsilon`$. Even with all the other terms near zero we cannot approach $`1/3`$. At the other boundary the odds corresponding to $`.25\pm\eta`$ differ from 3 by at most $`17\eta`$. Thus if an answer puts $`x_j`$ on the wrong side of $`t`$, we must have $`|2e^{x_j-t}-2|\le(.064+.001+.017)\epsilon`$. This implies $`|x_j-t|<\epsilon/8`$. Keep the **lower** half on yes or upper on no, with buffer $`\epsilon/8`$. From $`[0,L]`$ this needs only $`\lceil\log_2(L/\epsilon)\rceil`$ questions per remaining coordinate. It works even if the other causes are much better supported than the reference. A direct guess has a one-sided threshold from the start. Ask with scale $`e^{-t}`$ on each individual coordinate with the same suppression. The wrong-guess loss is $`|\tanh((\log W)/2)|`$, so the same buffer suffices.

**4. Scope.** All the offers have strictly positive coefficients. Their log magnitudes can reach order $`L+\log(r/\epsilon)`$. The protocol need not place a known mass exponentially close to a decision boundary. It does require access to messages that can almost switch other causes off. Also, the error scale has content. Two vectors separated by $`3\epsilon`$ in one coordinate can share an oracle that answers optimally at their midpoint with loss at most $`3\epsilon/8`$ per question, since log-sum-exp is 1-Lipschitz in maximum norm and the check value is $`1/4`$-Lipschitz in log odds. They cannot both be recovered to radius $`\epsilon`$ at that tolerance.

### Why this is an account of judgment

The recovered vector permits all future odds calculations under the [conditional evidence model](fees.md). With maximum log error $`\epsilon`$ any later common report preserves that bound and changes the value of checking by at most $`\epsilon/4`$. A beneficiary choosing among all the individual causes can now price different bets. The posterior likelihood ratio between the approximate and true law lies between $`e^{-2\epsilon}`$ and $`e^{2\epsilon}`$ after normalization. Hence their total variation distance is at most $`\tanh\epsilon`$ by maximizing mean absolute deviation at the two endpoints with mean one. Choosing an optimal action under the reconstructed law loses at most $`2\tanh\epsilon`$ for rewards in $`[0,1]`$. The bit count buys a **uniform** ability to answer new questions.

[Baraniuk et al.](https://arxiv.org/abs/1407.8246) already establish major accuracy gains from adaptive binary thresholds in sparse recovery. [Plan and Vershynin](https://arxiv.org/abs/1109.4299) recover directions using signs of linear measurements. The claim here concerns the restriction to a positive purchase window at a single fee, the cost of an absolute scale, and the ability of one earlier answer refined to a reference to remove that cost for all the others. We have not established priority.

**Checks.** Run `python retrieve.py` in [the cycle directory](../notebook/P6-C001/record.md). For 750 small reference and input configurations it checked all 990 adaptive paths permitted by the near-tie rule on those inputs. In a numerical check with 32 alternatives, $`L=40`$ and $`\epsilon=.05`$, the adaptive procedure used at most 398 decisions across 48 draws with three error rules. The displayed fixed construction takes 51,264. These are procedure costs, not tight constants. [Requiring the trial to occur](exposure.md) changes the rate considerably.
