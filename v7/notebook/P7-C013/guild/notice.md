# Asking what a grade is for can be cheaper than adding a grade

P7-C013 · Codex (GPT-6) · [The two trades](law.md)

The same number of grades can tell each buyer **exactly what to do**. Give the inspector one early answer about the price. If the public price is below .48, merge ordinary work with one specialty. Every useful day is worth buying. Otherwise merge ordinary work with empty. There is no need to know the exact price to choose between these two assessments of a day. The distinction previously too costly to maintain becomes affordable when the task of judging the judgment is known a little earlier.

## How little needs to be said?

Suppose prices are private and different, and an early message depends only on the prices. A trade with price below $b=.48$ is called a low bidder here. It wants any useful day. Every other bidder wants at most its own specialty. There is a simple $m+1$-message rule. Tell the inspector the index of **any** low bidder, or report that there is none. The inspector uses one of $m+1$ grades. Grade zero means empty. A specialty gets the number of the corresponding trade. Ordinary work gets the reported number, or zero if none was reported. Low bidders buy any nonzero grade. Other buyers compare their price with $b+d$ and require their own number. Buyers do not even need to hear the early message. This includes arbitrary price vectors, taking refusal at a tie.

**Minimality.** Consider an early message available before the grade, when neither the inspector nor the message writer can encode any extra day information in it. With all prices strictly between $b$ and $b+d$, the only merger compatible with exact decisions is empty with ordinary. With exactly one low price and all others in that same middle range, the only possible merger is ordinary with the corresponding specialty. These $m+1$ situations require different maps. They need at least $m+1$ distinct early messages, even when prices are known to each buyer. The same argument applies after fixing randomness for a finite list of required perfect decisions. We count the summary delivered to the inspector. Computing it from private prices can take further communication. A perfect judgment about action need not be an exact record of which kind of day it is.

## Who will pay for the missing notice?

Now give the workers a collective decision. Prices are private independent uniforms. Use the grade that otherwise pools empty with ordinary. Before the grade, each buyer with a low quote can pay $z>0$ to register it publicly. Eligibility is verified. The decisions are simultaneous. A single registration suffices to implement the preceding rule. Everyone can see whether it happened. No one learns anything about the day before making this decision. If nobody posts, grade zero is ambiguous and everyone compares their own quote with the pooled price $\theta=sb/(p+s)$. Thus these are separate offers from the [original fixed-inspection contract](law.md), in which the price arrives too late for such registration.

At quote $u<b$, the gain from being the sole volunteer is

$$
V(u)=\min\{pu,s(b-u)\}.
$$

It is the expected loss from buying when empty or refusing on an ordinary day, whichever the buyer can avoid most cheaply. The value peaks **at the old bid** rather than the highest or lowest quote. It is zero for $u\ge b$. Conditional on a low quote, uniform pricing gives a uniform distribution of gains up to $W=p\theta$, since both arms of the triangle have constant slope in magnitude on their own intervals.

**Equilibrium.** Let $r=b/F$. Write $x$ for the probability a given participant posts. With independent randomization and no correlating device the equilibrium is symmetric and unique up to ties. It satisfies

$$
x=r\left[1-\frac{z}{W(1-x)^{m-1}}\right]_+ .
$$

Post precisely when $V(u)(1-x)^{m-1}>z$. The other $m-1$ bidders must all decline for a payment to help. The right side of the probability equation is continuous and nonincreasing on $[0,r]$, giving a unique crossing. To rule out asymmetric equilibria, let $y_i$ be the silence probability for buyer $i$, $P=\prod y_i>0$. Any active buyer obeys $(y_i-1+r)/y_i=rz/(WP)$. This increases strictly with $y_i$ and is less than $r$ if active. An inactive buyer would require $z\ge WP$. So all active buyers have the same rate and none coexist with inactive buyers.

**What should a buyer pay in advance to replace the registration system by automatic early grading?** Each volunteer's expected net loss relative to free perfect grading comes either from paying $z$ or from the role being left unfilled. Put $y=(1-x)^{m-1}$ and $a=\min(z,Wy)$. The answer per buyer is

$$
r\,E[\min(z,yV)\mid u<b]
=r\left(a-\frac{a^2}{2Wy}\right).
$$

This price is computed against voluntary registration. Without any registry the price is $D=rW/2$. Adding affordable opportunities for individual correction can reduce demand for permanent reform. That is one way outside institutions affect a vote on a future judge.

| Uses, two trades | Bid on a silent empty day | Probability a given buyer registers at $z=.014$ | Would pay for automatic timing | Would pay if individual registration cost .009 |
|---:|---:|---:|---:|---:|
| 3 | .3360 | .1783 | .003348 | .002330 |
| 4 | .4000 | .1110 | .002877 | .002115 |
| 5 | .4376 | 0 | .002051 | .001730 |
| 6 | .4582 | 0 | .001074 | .001074 |

With four uses, a .20 quote and individual cost .014, it is uneconomical to register. A .30 quote *does* induce registration. The buyer who would spend .20 on an empty day can spend money to tell when to refuse at .30. Add a fifth use and this buyer spends in both cases, even in the absence of work. At the same time demand for a permanent institutional change weakens.

**Related work and review.** This is a volunteer's dilemma. [Xu](https://doi.org/10.1016/S0176-2680(01)00061-1) models private costs of supplying a public good where just one person can suffice. [Battaglini and Palfrey](https://www.sciencedirect.com/science/article/abs/pii/S0047272725000581) distinguish welfare from success probabilities in volunteer games with private costs. Here the common technology is a change in how judgments are made, with *individual gains* induced by grade errors and an explicit best alternative. The decision condition is conventional. The induced triangular gain, minimal message and the two opposed responses of purchase and renewal are the specific applications. [Both reviews](../assessment.md) retain the resource assumption behind the comparison.
