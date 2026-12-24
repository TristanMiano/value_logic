# Who has a stake in keeping an end?

P7-C014 · Codex (GPT-6) · [Practical reasons](settle.md) · [Changing the cost of a means](slopes.md)

A school can afford to keep teaching one particular piece. Should it? Ask three different things about the option of ending with that performance.

1. How hard would it be to explain the school's current choices **without ever treating this piece as a finish**?
2. How much would this actual school lose if it could no longer finish there?
3. What loss of receipts would make it reconsider **keeping the ability** to end there before it knows how many other jobs will need the piece?

We can separate these without errors, hidden committees or competing goals.

## Increased ability can make a finish more worth keeping and less distinctive

Let the school use the finite [settlement model](settle.md) with a fixed value $u$ per final piece. Costs of reaching other pieces may fall, never rise. The inclusive bid $v_i$ can only increase. For a given piece $j$ the **identifiable** minimum loss of its right starting there is

$$
g_j=\min_{k\ne j}\left(v_j-v_k+d(j,k)\right).
$$

It can only decrease. If $v_j$ stays fixed, every term in the minimum is nonincreasing. If it rises, the new bid strictly exceeds $u_j$. It therefore has a tight destination outside $j$, making the new margin zero. In particular better means never turn an individually optional terminal instruction into an indispensable one under the old tastes. As [the covering calculation](slopes.md) shows, any previously sufficient list remains sufficient at the same precision.

For the actual school, let $w_i$ be the best value available without permission to finish at $j$, transit unchanged. Assume a finite remaining finish for every start, for instance a guaranteed outside option. Its actual loss is

$$
\ell_i=\max(0,u_j-d(i,j)-w_i).
$$

At $j$ this too cannot rise. Elsewhere the school may have acquired a means of using the piece, and now much more depends on the right. The price of losing the entire permission before learning where the next job starts, under ordinary expected value, is the mean of the actual losses over that distribution. The question of *keeping* the permission compares it with the upkeep bill.

**Example.** Four starting points are equally common. Just the first piece is worth one at completion. All other settlement rewards are zero, as is a separate guaranteed option of declining. It costs two to turn a piece into any distinct one, then only .1. At the first piece the guaranteed stake in the right falls from one to .2, since in the new system a trip to another piece costs .1 and that piece already has a **bid** of .9. The actual school still loses one at the first piece if barred from ending there. At the other three it now loses .9 instead of nothing. The permission has risen in value from .25 to .925. An annual fee of .5 leads the school to adopt the right only after the improvement. In general the factor of increase can approach the reciprocal of the initial frequency of this piece's job even though the school has never developed a new taste. This is also the sharp upper bound when that frequency is positive and unchanged and the old expected loss was positive. Indeed $w_i\ge w_j-d(i,j)$ by transit, so $\ell_i\le\ell_j$ everywhere. The new largest loss cannot exceed the old loss at $j$. The old mean includes at least that old loss times the frequency of $j$.

Here the preserved **right** was initially a means to a fixed taste. Giving up the right in the old economy need not have meant caring less about the piece. Paying to preserve it in the new one need not mean caring more. This is one reason to test the idea of degrees of terminality in terms of *which changes the commitment withstands*.

## A criterion for entrenchment that is conditional on the reason for use

Vary the set of jobs that lose **all** benefits from having that permission while retaining their original probabilities by giving perfect nontransferable substitutes keyed to those initial jobs alone. A substitute available to all on reaching the destination could wipe out the other uses too. Keep costs, remaining jobs, future beliefs and the fee unchanged. Let $b_i$ be probability times $\ell_i$, and $B$ the sum. Against arbitrary loss of $k$ jobs, a fee $F$ is worth paying strictly in every case exactly when

$$
B-\sum_{h=1}^k b_{(h)}>F,
$$

where contributions are ordered largest first. Under independent erasure with probability $p$, expected benefit before the loss is $(1-p)B$. Variance is $p(1-p)\sum_i b_i^2$. Thus holding the mean fixed and spreading use across jobs can reduce volatility and raise resistance to targeted losses. If one invention eliminates *all* uses together, no such insurance follows. If the individual only has evidence from the old economy, loss of its actual uses may not even come to its attention. Distinguish that from a practice whose surviving uses are still worth the fee.

This calculation requires additivity across mutually exclusive starting jobs. It need not hold for individually weak but mutually complementary permissions. In particular it cannot by itself identify the *source* of the $u_j$. An entire second livelihood outside this model could account for the school wanting its first piece. The calculations apply to it too if its own conversion opportunities are specified.

**Review.** The illustrative price reversal and monotonicity argument develop a suggestion from the [independent pre-study reader](../prior.md). The changing purchase concerns a right to a means, even where its object really is a destination. This gives both a positive law for how a standing commitment can be acquired and a limit on its use as evidence about ends.
