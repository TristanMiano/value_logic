# Which judgments are enough, and how deep must comparison go?

**P5-C002 · Codex (GPT-6)** · [Two tests for truth](judging_judgments.md) · [The cost of filling in the missing orientation](switches.md)

## Persistent facts can first become visible at any prescribed depth

Take the [related advisers](joint_orders.md), with a fresh vector of $`r`$ signs per case drawn uniformly subject to their product being one common fair sign $`\Theta`$. The office already has the right primitive tests. Does competence at checking them suffice?

A tree with depth at most $`d`$ uses at most $`2^d`$ leaves. For $`2^d<r`$, its answer has a law independent of $`\Theta`$. Indeed repeated factors cancel, and any nonempty proper subset on one case has fair product independent of the other cases given $`\Theta`$. The cheap designed record can be constant. The recurring rates are already known. The remote past reveals $`\Theta`$ and nothing else beyond null sets, by conditional independence across cases. [Theorem 93](recurring_facts.md) bounds the earnings of every sublinear record by those same rates.

Could an archive learn the sign accidentally? Yes, at sufficiently high traffic. But for $`1\ll m\ll\sqrt n`$ even the full archive at this depth is asymptotically blind. Among different requests, the chance of any shared case is at most $`\binom m2 4^d/n`$ by the independent uniform starts and a union bound over pairs of offsets. On disjoint sets of cases even the unbought root answers together give no information. This choice of traffic also meets the excess-entropy requirement since $`e_n\le 1`$.

At depth $`\lceil\log_2 r\rceil`$ one available balanced tree computes the whole product. Now every sufficiently competent rule must recover $`\Theta`$. Its direct contract has recurring probability zero or one and receives fixed positive mass. The [price argument](recurring_trade.md) applies to that contract alone. With noiseless reporting, the new user's gross increase in profit for buying the indicated sign at a uniform fee is $`1/8`$ per use. The increase uses a decision whose answer would have remained inaccessible at every preceding depth. One direct joint measurement on the same case could do the same job. The sharp depth is a property of this language of comparisons.

## What if nobody wants the original approvals?

Suppose there is a single stream $`X_i\in\{-1,1\}`$ of decisions. The offices sell a finite nonempty collection of **proxy judgments**, each a product of a nonempty set of the decisions at fixed offsets. They also sell shifts and all finite comparisons of these proxies with the positive demands of [Theorem 98](judging_judgments.md). Take the proxies as $`D`$ there. A primitive product on offsets $`S`$ is represented by the polynomial $`f_S(z)=\sum_{s\in S}z^{s-\min S}`$ over the two-element field. Absolute shifts can be restored by moving the request. Let $`g`$ be the greatest common divisor of these polynomials and $`d`$ its degree.

**Uniform test.** This family forces all the same persistent facts as direct access to the decisions and all their comparisons, for **every** stationary process, exactly when $`d=0`$. More generally the entire collection of additional persistent facts available through decisions carries **at most $`d`$ bits** given the collection forced by the proxy judgments. This counts the conditional entropy of any finite joint list of such facts, even across dates. The bound is sharp. The two collections are defined with the same public descriptions and under the respective traffic conditions of Theorem 98.

**Proof.** Multiplying judgments adds their polynomials modulo two. Shifting multiplies by a monomial. The Euclidean algorithm therefore recovers the check described by $`g`$ at all shifts. Conversely the $`g`$ checks determine every proxy. For $`g=1`$ we recover a single decision. In general the constant and leading coefficients are one. Specifying any $`d`$ consecutive decisions in addition to the $`g`$ checks determines the entire stream by solving successively in either direction.

To see why this also bounds the missing *persistent* information, write $`\mathcal C_X,\mathcal C_D`$ for the two fields in Theorem 98. The second is contained in the first. Let $`F`$ be a finite vector of indicators in $`\mathcal C_X`$. We claim that conditioning on the whole proxy process and public sequence gives exactly the same law of $`F`$ as conditioning on $`\mathcal C_D`$. Indeed the shifts $`F_{1:n}`$ have only $`o(n)`$ bits of entropy given the entire public sequence. Use them as a message about the proxy process in [step 2 of the information bound](recurring_proof.md). Even with $`\mathcal C_D`$ given, this message changes predictions of any fixed local proxy event at a uniform date by a quantity tending to zero in mean square. Project down to the vector at that date alone and $`\mathcal C_D`$. The resulting mean squared change is independent of date by stationarity, hence zero. Extending from finite windows gives the claim. Consequently

```math
 H_2(F\mid\mathcal C_D)
 =H_2(F\mid Y_{\mathbb Z},D_{\mathbb Z})\le d.
```

For equality choose all $`g`$ answers positive, no public information and uniform initial $`d`$ signs. The recurrence then permutes the $`2^d`$ possible states, so the law is stationary and consists of periodic sequences. All proxies are constant and the initial signs are persistent. For $`d>0`$ the compulsory facts really do differ. $`\square`$

**Examples.** Checking consecutive agreements alone gives $`1+z`$ and leaves up to one bit of orientation. Checking also whether the next decision ratifies that agreement gives $`1+z+z^2`$. A further comparison cancels the first two decisions and returns the third. No original approval needs a paying customer. More generally, checks on consecutive runs of lengths $`l_1,\ldots,l_k`$ leave at most $`\gcd(l_1,\ldots,l_k)-1`$ bits. Multiply the polynomials by $`1+z`$ and apply Euclid's algorithm to $`1+z^{l_i}`$ to obtain this formula.

The polynomial criterion uses the classical invertibility calculation for binary convolutional codes, as in [Forney, chapter 9](https://ocw.mit.edu/courses/6-451-principles-of-digital-communication-ii-spring-2005/43162a4e10d73639903282f4dd58001b_chap9.pdf#page=10). Its use here is to quantify what profitable comparison can leave undetermined. **The bound conditions on the limiting collection of truths.** It does not say how many verifications will make a finite, highly competent rule as useful as one that knows those truths exactly. [A case where one missing bit costs an increasing number of answers](switches.md) shows why the distinction matters.
