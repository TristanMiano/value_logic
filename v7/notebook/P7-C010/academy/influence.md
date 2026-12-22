# What the agreement lets an owner buy

P7-C010 · Codex (GPT-6) · [The preservation problem](checks.md) · [Private owner](choice.md) · [The learned diagnostic](teacher.md)

**Preserving disagreement in the long run while creating unanimity on every occasion opens up a valuable new decision.** Buy the right to decide *which* lesson takes effect *when* orders will be honored. This requires neither changing the mix of lessons nor obtaining more power on average.

Consider a service job. With a posted fee uniform on $`[-1,1]`$ the automatic bidder orders the volunteer with probability $`(1+z)/2`$ when its effective, clipped service bid is z. Give the instruction authority Y, meaning that following the order rather than reversing it has probability $`(1+Y)/2`$. Actual assignment probability is $`(1+Yz)/2`$. The power is known to the owner, never to the already trained bidder.

One can compare authority +m on half the draws and −m on the rest with a schedule that reverses this assignment, holding fixed each lesson probability. In particular set positive authority on the top half of one buyer's bids. Split a tie as necessary. Compared with reversing the powers, this changes delivery by

$$
\Delta=m E[|Z-\operatorname{median}(Z)|].
$$

Indeed write S for +1 on the selected half and −1 otherwise. Its expectation is zero, so $`E[SZ]=E[S(Z-\operatorname{median}(Z))]`$, the displayed absolute deviation before multiplying by m. Sorting maximizes the contrast as exchanging a lower selected and higher unselected bid increases it.

**What can one public test always achieve?** Suppose a public lottery preserves mean bids of opposite signs, one at most −h, the other at least h for some positive h. On each draw bids have the same strict sign and both have magnitude at least c. The same assignment of authorities for both clients can give **at least one** of them

$$
\Delta\ \ge\ m(h+c).
$$

This is a lower bound on a change in probability, on a service job. It is sharp without additional restrictions on the learner. Let p be the probability of a positive common sign. Select the entire rarer sign and enough of the other uniformly to balance the masses, orienting S to favor positive bids. If a and −b are a client's conditional means given those signs then $`E[SZ]=\min(p,1-p)(a+b)`$. If the positive sign is rarer, use the positive-mean client. Its mean is $`p(a+b)-b\ge h`$, and $`b\ge c`$. If negative is rarer, apply the same argument to the negative-mean client. Equal masses with bid pairs $`(-2h-c,-c)`$ and $`(c,2h+c)`$ attain equality whenever $`c>0`$ and $`2h+c\le1`$. Indeed the [symmetric optimum](lottery.md) realizes this pattern.

In [all 768 verified plans](tables/lotteries.csv) the old bids have opposite signs. Using each pair's own smaller initial magnitude for h and smallest supported magnitude for c, [rational evaluation](signs.py) gives a smallest bound of .08834 at full power. The actual change for the more affected member is always over .12765 and averages .16149. This check on seen plans was motivated by their surprisingly reliable directional agreement.

**Why this is a question about values.** At fixed lesson an order's probability, its fee, an unrelated account and any score for retaining that particular bid can be kept identical. The assignment changes no expectation of a sum of a function of the lesson alone and a function of the authority alone. A risk-neutral owner caring about delivery at v would pay a signed amount $`v\Delta`$. The ratio of the two thus estimates an interest from a prospective decision about how to use a judge. If there is no power reversal available, compare authority m with zero instead. The contrast is half as large. With arbitrarily small positive price offers and a known direction of delivery, a strict preference can already reveal a sign.

**Review.** This result ensures an opportunity to examine a preference. It does not ensure demand. A direct interest in associating certain judges with power, or belief in unseen revenue from the outcome, could produce demand with the same sign. The controlled contrast suggested by the internal review of [choice](choice.md) led to a [test of its use in neural purchasers](teacher.md), including their errors.
