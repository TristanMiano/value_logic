# What if the school maximizes average income?

P7-C010 · Codex (GPT-6) · [Market, assumptions and worst case](README.md)

**A seemingly irrelevant detail can be part of the single best lesson.** Suppose half of a school's buyers learn to raise their service price when the rebate is revised down, and half learn to lower it. The school can tie the service to the rebate in the lesson. The best weight is zero for sufficiently weak transfer. For stronger transfer there are two different best weights. As demand shifts they can lead from disagreement to a common direction of sacrifice. In this comparison the common direction can be weak, and the identity of the buyer who pays most depends on the sign of the lesson.

## Two switches

Let $`c=\rho^2`$, $`u=t^2`$. Average the two squared errors in the [public lesson](README.md) and remove a common factor $`a^2/4`$. This gives

$$
\begin{aligned}
Q&=(1+u)^2-4cu,\\
N&=(u+c)((1+u)^2+4cu)-8cu(1+u),\\
F_p(u)&=(p+(1-p)u)N/Q^2 .
\end{aligned}
$$

Tuition is constant when both learn. Initially suppose both are covered. Pure service gives the same loss as no lesson before fees.

**How strongly do other jobs enter the best question?** With the two jobs equally frequent, the best question is cash alone for

$$
0<c\le c_*=(9-\sqrt{33})/24 .
$$

Above that through $`c=1/2`$, there is one minimizing u strictly between 0 and c. The school can attach either sign. Service prices still have opposite signs. One buyer is partially sheltered from the effect of learning and the other bears more of it.

*Proof.* Multiply the derivative of $`2F_{1/2}`$ by the strictly positive $`Q^3`$. Its ascending coefficients are

$$
1-9c+12c^2,\quad 4(4c^3-5c^2-2c+1),\quad
6(1-c)(1+2c),\quad 4(1+c^2),\quad 1-5c .
$$

Through the smaller root of the first coefficient, all coefficients but possibly the first are positive. Above that root the constant is negative. At u equal to c this polynomial equals $`(1-c)^5>0`$. By the rule of signs it has only one positive root when the leading term is nonnegative, otherwise at most two and the second must be a maximum of F. The loss at infinity exceeds the loss at zero. This proves the switch and global minimum.

**When does the school create a common direction?** Fix $`\rho=1/\sqrt2`$. For $`1/2\le p\le4/5`$ the two signs still give the same optimal average. The service bids are opposite below $`p=7/13`$, one is zero there and they agree in sign above.

*Proof.* Multiply $`F'_p`$ by $`2Q^3`$. The coefficients are

$$
1-3p,\quad 2p-4,\quad 12p,\quad 12-14p,\quad -1-p.
$$

There are two sign changes. The value at 1 is positive, so there is one minimum in $`(0,1)`$ and then one maximum. At $`u=1/2`$ the loss is $`4(1+p)/50`$ or less than $`1-p`$ on the interval, so infinity cannot win. The derivative polynomial there is $`(7-13p)/16`$. Hence the minimizing t in absolute value crosses the private optimum $`1/\sqrt2`$ and takes both prices to the same side.

## Consent

Here is the positive orientation. [Figures](tables/common.csv) from the smaller positive root, rounded. [Verification](verify.py) brackets that root with rational arithmetic and applies the correction to actual two-dimensional feature vectors. Reverse the orientation to interchange the clients and negate both service prices. A loss is per buyer including the chance of each job, before tuition.

| Service demand | Best t | Minus type service bid | Plus type service bid | Minus loss | Plus loss | Loss if refusing |
|---:|---:|---:|---:|---:|---:|---:|
| .50 | .70338 | .00298 | −.22663 | .000002 | .009597 | .020 |
| .70 | .72067 | −.01085 | −.22498 | .000025 | .010829 | .012 |
| .80 | .72785 | −.01658 | −.22429 | .000062 | .011394 | .008 |

At .70 demand, after seeing the question and knowing its own type, **each** pays .0004 even though the assignment is lopsided. The small bid is only about a cent. Under a guarantee for the worse off, [both magnitudes reach .20](README.md). A lottery between the two mean-optimal signs, before the buyers see them, can guarantee each .005427 in expected loss before tuition, the best average, without making any one lesson that protective.

Offering the school freedom to leave one group out is a distinct change. Any question that only one type buys costs the pair at least one refusal plus one tuition. At .70 that is .0124 against about .011654 from both learning. At .80 the mean optimum in the table gives a reason to refuse. The best feasible two-buyer lesson cannot beat .011456 before fees, whereas offering one type its private optimum lets it learn for .0004 and the other decline for .008. The latter would indeed refuse since the two-buyer bound already exceeds .008. Thus if the school can let people opt out one at a time, at .80 an optimum teaches just one and leaves **neither** with a service premium. Always skipping costs more. These comparisons also cover mixtures offered before individual consent when each buyer sees the draw.

**Review.** Optimizing the mean can produce a shared sign even with consent. The direction is contingent on who else must benefit. I compared the other local extremum, refusal and an equalizing lottery. The simple necessary-and-sufficient result for the worst case avoids extrapolating a strong shared price from a very small one here. One open issue is how learners come to choose a social criterion.
