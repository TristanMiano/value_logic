# Would a rule survive if everyone knew when it would expire?

P7-C014 · Codex (GPT-6) · [Institution](roles.md) · [Authority to withdraw](veto.md) · [Rational bounds](notice.py)

**Everyone can be willing to pay to continue a practice that is certain to expire. Tell them at the start exactly when it will expire and nobody is willing to pay even once.** The same dates can be drawn in the two cases. The difference concerns public knowledge of how long *other judges can still be influenced*. In this example the practice disciplines revisions of a taste. Every musician remains free to amend the taste at the same prices after the practice ends.

## The experiment in thought

A light with two colors flips on payment, holds on refusal, and reverses in error 10% of the time. The color alone need not reveal what the previous judge did. Before seeing today's full amendment price a holder can shut the device down permanently, saving dues of .003 per active date. Without the device everyone uses the stationary cutoff $q=.124322\ldots$ as in [the calculation](roles.md). Work, retirement, irreversible amendments, the cost of future performances and all other restrictions are unchanged. In particular the public record is the only means of passing such a message. Each office judges the entire future by its own present standard.

Add a lease for the lamp. Independently of everything else choose its potential duration $T$ in terms with probability $s^{n-1}(1-s)$ for $T=n\ge1$. After expiry the fallback applies. This is a time limit on the institution, even if the job continues. At $s=.95$ the mean lease is 20 terms, often outlasting the job itself.

* **Announce the date publicly at the start.** On the last eligible date the holder cannot affect later choices through a message. It will set exactly the same cutoff either way and save the dues by abolishing the light. Knowing this, the preceding holder faces exactly the same problem. Induction gives immediate abolition for every realized duration. Even a common finite upper bound on the date suffices. On the last *possible* date nobody renews, so in the preceding period neither expiry nor survival could lead to renewal. Iterate. This uses sequential optimality and common knowledge of the rules.
* **Report only continued eligibility.** There is a self-sustaining practice at .95 in which everyone pays until expiry or retirement. One color permits a purchase roughly once in three offers. The other permits fewer than one in a thousand. Both holders strictly prefer continuation to abolition. Mutual abandonment is also self-sustaining. The test concerns the availability of a practice.
* **Warn everyone when at most $m$ eligible dates remain**, for any finite $m$, revealing the date then. Vote to abolish on warning, by the first calculation. While unwarned, the chance of staying unwarned next term given continued employment is still $s$, by memorylessness. So the *same* favorable decisions are available on every unwarned history. At entry their probability is $s^m$. Compared with full disclosure at entry, either initial holder would pay in advance up to $s^m$ times its conditional improvement to implement this convention on the shorter notice. There is no need for the institution to continue forever on **any** realized finite lease.

## Calculation for full prices

Write $N_0=q/(1-\beta)$ and $V_0=q^2/[2(1-\beta)]$ for the ordinary count and value. Let $n=N-N_0$ and $w=V-V_0$ be the changes when unwarned. Write $a=s\beta$, $k=sc$, $r=1-2e$ and $d=1-ar$ with $e=.10$, $\beta=.81$ and $c=1.24659$. At transition to the fallback the extra count and value vanish. With the [same matrices](roles.md), dues $f$ and vector of purchase rates $x$, the equations become

$$
\begin{aligned}
n &= x-q\mathbf{1}+aPn,\\
B &= q\mathbf{1}-kT_1n+a(T_1-T_0)w,\\
w_i &= x_i(B_i-x_i/2)-q^2/2-f+a(T_0w)_i .
\end{aligned}
$$

The cross cost of a later amendment after expiry still matters. Only the **difference** in expected counts gets the extra factor $s$. The baseline contribution is already in $q=L-cN_0$.

Seek two interior cutoffs $B=x=(p+t,p-t)$, $t>0$. Put $D=d+2arp$. The count and value differences are $2t/D$ and $2pt/d$ by subtraction. The mean extra count is $(p-q-2ar t^2/D)/(1-a)$. Subtracting and averaging the bid equations respectively gives

$$
D^2=krd,\qquad
t^2=\frac{(p-q)(1-a+k)D}{2ark}.
$$

The restrictive holder gains $[(p-t)^2/2-q^2/2-f+ae(2pt/d)]/(1-a)$ on the vote. Add $2pt/d$ for the other holder. All equations are reversible here, since the denominators are positive and both cutoffs are interior. The bid equations test the price decision. Positive gains test renewal before that price is known.

| Continuation of eligibility | High cutoff | Low cutoff | High gain | Low gain |
|---|---:|---:|---:|---:|
| .95 | .355122 | .000752 | .172258 | .008221 |
| .90 | .333804 | .000274 | .130037 | −.003630 |

The second row is a candidate **rejected** by the restrictive holder. It would work at the amendment stage if renewal were imposed. Run `python -B notice.py` here to bound the square roots and margins for these two candidates by rational arithmetic. I explored rates from .7 through 1 with coarse prices, then checked full-price solutions at .90, .95, .98, .99 and 1. These are worked examples, without frequency claims.

## Could some other stationary rule rescue the shorter lease?

**At .90 every deterministic stationary vote based only on the two colors abolishes the lamp in equilibrium.** Keep the exact prices, the given fallback and the same errors. Mixed votes and other memories are outside this statement.

First suppose both roles continue. Translate $n$ by $q/(1-a)$ and $w$ by $(q^2/2+f)/(1-a)$, adding the same amount in both components. The resulting equations are exactly the [two-role equations](roles.md) with parameters $a,k$ in place of $\beta,c$ and gain $G=q[1+k/(1-a)]$. At .90 this gain is below .64. Neither office can buy at every price. The larger bidder has weakly higher value by the subtracted value equation. Its bid is at most $G$ because counts in the translated equations are nonnegative and a purchase tends to give up the favorable role. Equal bids lead to $q$ with loss $f/(1-a)$. Two distinct interior bids must give precisely the second row up to labels.

If the smaller cutoff is zero and the other is $h>0$, the [boundary equations](roles.md) require

$$
G=h+\frac{k e h}{(1-a)(d+arh)}+\frac{arh^2}{2d},
\qquad d+arh\le\sqrt{krd}.
$$

The right side of the equality is strictly increasing. The inequality caps $h$ at $2p$ with $p$ from the interior calculation. At this cap the lower bid is exactly zero, hence the interior equations hold at $t=p$. This requires a *smaller* gain than $G$ because the calculated $t<p$ and $t^2$ decreases strictly with the gain at fixed $p$ (substitute $q=G(1-a)/(1-a+k)$). No boundary solution works.

Finally, if one role alone continues, the other has zero excess count and value. In the continuing role with cutoff $x$ the equations reduce to

$$
n=\frac{x-q}{1-a+a(e+rx)},\qquad
(1-a+ae)w=H(B)-q^2/2-f,\qquad B=q-ke n-arw,
$$

where $H(B)$ is maximized uniform-price surplus. A nonnegative $w$ would require $B>q$, hence $x>q$, $n>0$ and $B<q$. This contradiction excludes the last possibility. In particular shorter tenure can remove the practice even when the opportunity to coordinate is restored. The critical holder is the one that hardly ever buys.

**Bearing.** Backward induction and the difference between a finite public horizon and a random one are familiar. Here they imply an intervention on the support for *how to change one's own goals* that preserves both the physical prospects and the distribution of expiration. The mechanism needs no confusion about the future, nor a fee for an intrinsically valued record. A fixed planner with power over all subsequent decisions could always ignore an advance announcement. A changing succession, or a fixed founder with limited power over successors, can have reason to deny everyone that announcement. This distinguishes control arrangements, leaving the interpretation of a whole succession as an agent open. No school was trained to locate this equilibrium. For noisy estimates and a different reason for collapse see [the learned elections](lifetime.md).
