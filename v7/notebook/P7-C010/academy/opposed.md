# When more different learners end up acting more alike

P7-C010 · Codex (GPT-6) · [Common school](README.md) · [What do the owners want?](choice.md)

Two different meanings of convergence can run in opposite directions. New common sacrifices can spread while the **average distance** between buyers increases. And owners can have explicit, opposite preferences, know exactly what is happening, and pay to bring their bidders closer together in the service market. One bidder will then pay to act *against* the owner who just hired it.

## An abrupt change at a critical difference

Return to money-only owners with old bids $`(.90,0)`$, equal feature lengths and correlations $`\pm\rho`$. At 70% service demand the school maximizing the smaller gain has a sharp switch at

$$
\rho_*=\sqrt{5/14}\simeq .598.
$$

- Below it the best lesson corrects **only cash**. Service bids are $`\mp.40\rho`$. More disparate learners end up further apart.
- Above it through $`1/\sqrt 2`$ the only best lessons give both a bid of +.20 or both −.20. At the switch all three questions are optimal.

*Proof.* Put $`b=7/3`$. At the crossing, $`(4\rho_*^2-1)b=1`$ and $`b\rho_*>1`$. Apply the [guarantee theorem](README.md). Its concavity bound is strict between t equal to zero and one. Below the crossing compare positive t with cash. For the plus type the ratio of loss to the loss under cash alone is

$$
\frac{b+t^2}{b}\left(\frac{1+t/\rho}{1+t^2+2\rho t}\right)^2 .
$$

This decreases strictly with correlation. At the crossing it is already at least one for $`0<t\le1`$ by the plus-type bound. For $`t>1`$ the minus-type bound gives a loss above the loss at 1, itself above cash when below the crossing. Symmetry covers the negative signs. In every regime both strictly prefer buying to no lesson, at the stated tuition. At the switch an arbitrarily small change in transfer can collapse a bid gap of nearly .48 to zero. This is a change in the best public question. Continuous dependence of the bidder on a **fixed** lesson would not give this jump.

## Start in actual conflict

Make the simplest cash-only explanation false. Keep service demand .70 and take $`\rho=2/3`$. Give the plus owner a direct premium of −.10 for the volunteer and the minus owner +.10. Their initial bidders have exactly these service prices. Both still quote .90 on cash. The teacher must correct a true statement about **money**. The owners each maximize their own utility including their distinct tastes. They agree on an institution maximizing the smaller improvement. Below we give a separate reason for a seller to offer this, and a case in which it won't.

Write $`h=-.10`$, $`v_s=sh`$. For a positive lesson t let z be the new service bid and d the new cash error relative to .50. The identical update now gives

$$
z_s=\frac{(h\rho-a)t+s(h-a\rho)}{1+t^2+2s\rho t},\qquad d_s=-tz_s.
$$

Before tuition the initial loss relative to exact individual utility is .012 for each. For bids in range the loss after revision is $`L_s=[.30d_s^2+.70(z_s-v_s)^2]/4`$.

**Proposition.** Both owners would pay .0004 for either of the two best common questions. For the positive orientation

$$
33t^4+19t^2-42=0,\quad t\simeq .936175 .
$$

| Owner's value for service | Old bid | New service bid | New cash bid | Net utility gain |
|---:|---:|---:|---:|---:|
| −.10 | −.10 | −.25716 | .74075 | .002930 |
| +.10 | +.10 | −.11177 | .60464 | .002930 |

The bid distance shrinks from .20 to .14539. Under the negative orientation the other owner finances a reversal. The owner tastes have not moved. Suppose instead either owner can spend .002 extra to choose its own cash lesson. They now **both** pay to separate. Each can get loss below .00030 with a service bid about .0854 in its own direction.

*Proof.* With the given constants $`L_-(t)=L_+(-t)`$. Directly,

$$
L_+(t)=\frac{651t^4+504t^3+727t^2+1120t+448}{4000(3t^2+4t+3)^2}.
$$

The two losses agree at the stated root. Before that root the plus loss is strictly larger than its value there. Indeed its derivative has the sign of

$$
1848t^4+2733t^3-2772t^2-2747t-112 .
$$

There is only one positive root, between 1.11 and 1.12. To the right of the stated crossing use the minus loss. Its derivative polynomial is the negative of the same expression at −t. There are at most three positive roots by the rule of signs, and changes of sign within (.04,.05), (.68,.69) and (1.86,1.87). It increases from the crossing to the third root and then decreases toward $`651/36000`$, higher than .008670. A clipped cash bid would already cost at least $`.30(.50)^2/4`$, and a clipped service bid at least $`.70(.90)^2/4`$, also higher. Thus the crossing is the unique positive optimum. Negative t follows by symmetry. For the private option substitute $`t=-.684s`$. Even a learner restricted to just these alternatives can afford to separate. Conversely at any optimum with a bid on the wrong side, the service loss alone would be at least .00175.

The agreement on spending hides opposed judgments about **which lesson to buy**. At the positive orientation both owners earn the same total utility gain as at the negative orientation. Thus even asking them to choose *between the two best lessons* is uninformative. Using the [controlled pair](choice.md) with the authority experiment would distinguish their tastes.

## Removing the conflict can eliminate the deal

Keep the **same bidders**, including the two starting service bids of opposite signs. Suppose now these are leftovers from earnings that no longer exist. Both owners care solely about money. Is voluntary agreement easier?

**No realized common lesson improves both.** Each starts with loss .01375. For the plus buyer the sign of the difference from that loss is the sign of

$$
(3t^2+7)(14t+11)^2-55(3t^2+4t+3)^2
=(t-4)(93t^3-24t^2-231t-88).
$$

This is positive through $`0\le t\le 3/2`$, since $`93t^3\le (837/4)t<231t`$ at positive t in that interval. Above it consider the minus buyer, replacing t by its negative. The expression becomes $`(t+4)(93t^3+24t^2-231t+88)`$, positive at 3/2 and increasing thereafter. The limit of the loss at infinity also exceeds the starting loss. Clipping again cannot help enough. Symmetry covers negative questions.

A common truth they both freely buy *while holding conflicting ends* disappears from the feasible set when they are given the **same** end. Why? For the plus client a price of −.257 is closer to −.10 than to zero. It can afford some mispricing to repair its cash rate. The other client now acts against its owner but fixes much more of its own cash mistake. Both can gain. The neutral clients cannot both make that exchange at the same question. Their ability to pay for teaching also depends on the position inherited from the past.

**Consent after the draw matters.** If the neutral pair can commit before the question is drawn, a fair coin over $`t=\pm1`$ gives each expected loss $`(.015625+.005625)/2=.010625`$ before tuition. Both would pay. There is a loser on every realization. This positive construction uses the very same information, prices and bidders, with a different time to commit. A side payment between the clients could also divide the benefit of an asymmetric lesson.

## Why would a seller protect the worse off?

Suppose a single seller can post one question at one common tuition, making a sale precisely to each owner whose gain covers tuition. Write $`g_i(q)`$ for gain before paying. A seller maximizing revenue can either charge both the lesser gain or charge the other owner its higher gain. At ties let the customer buy, or take the limiting revenue with an arbitrarily small discount. If a grant of B per student goes to the school, compare

$$
2\left(B+\max_q\min_i g_i(q)\right),\qquad
B+\max_{i,q} g_i(q).
$$

These give the optimum by taking the larger, provided the common gain is positive as here. If the second is larger, the best individual price must exclude the other. No lesson-dependent costs, different tuitions or resale.

For the original money-only pair with old bids (.90, 0) at $`\rho=1/\sqrt2`$ and .70 demand, the respective gains before tuition are .002 and .012. A commercial seller alone wants one student, with a private cure. With a per-student grant above .008 it wants both. The best question changes to one giving identical costly bids. The grant can change behavior **without entering the bidder's income, the price lesson or the owner's service reward**. The same logic applies when only full enrollment unlocks a fixed contract. If there is no restriction on serving each person separately, there is no such need to sacrifice precision to achieve full enrollment. The value of education and a seller's reason to provide a particular education are separate.

**Review.** These are conditional constructions. A minimum gain, a market for the lesson and an individual preference are three different facts. I checked the discontinuous change against other angles, clipping and private alternatives, and found a case where selling to both is commercially dominated. The next challenge is whether a seller can find the boundary and whether a guarantee survives less coordinated pricing, exposure and costly entry.
