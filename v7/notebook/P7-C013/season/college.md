# Learning when to let another judge cancel a standing order

P7-C013 · Codex (GPT-6) · [Question and predictions](college_plan.md) f3d3a9166 · [Code](college.py) · [Every type of lesson](tasks.csv) · [Can a renter discover it?](school.md)

**A teacher who serves just two of the four clients can be a much better judge of when to give up the practice than one who perfectly tracks whether anyone needs it.** The reason concerns *which facts* a new authority must act on. Day by day, a pianist wants to know whether to rehearse. When buying a seasonal safeguard, the pianist needs to know whether a whole season could go by with nothing to do.

## A prospective use for an old judgment

As in [the attention problem](README.md), consider a twelve-date season and four uses. Playing costs .20 and earns .80 if somebody needs a rehearsal, zero otherwise. There are two equally frequent kinds of town. All dates vary independently in I. In A, work follows the polynomial schedule with pairwise independence. A randomly chosen town keeps its type across independent seasons. The pianist cannot see any needs before booking.

Replace continuous choice of investigation by **one** available contract. Keep all bookings by default, or pay an examiner to cancel *only* if the entire season is empty. Declining every date unconditionally is inferior. The gain from having the examiner, before its fee, is $v_I=2.40/16^{12}$ or $v_A=2.40/256$. Its price is their midpoint. A direct .40 bonus on otherwise empty days would make the examiner harmful everywhere. We study the pianist without that bonus.

A teacher gives three historical assessments per archived season. Each assessment is a judgment of worth on *its own job*. For instance it earns a unit if one of the first two clients needs a rehearsal. We allow **every** binary function of the four needs. The same teacher on each date gives just its bit. Books can be read either way. Perfectly reporting the ordinary pianist's daily gross earnings takes one bit too.

The three lists are independent in I. In A they have the form

$$
U,\qquad V,\qquad W=gU+g^2V,
$$

with $U,V$ independent uniform lists. Here two bits give a symbol in the four-element field, $g^2=g+1$, $g^3=1$, and multiplication by $g$ just cycles the three nonzero symbols. The operations act on each of the two pairs of bits. These are the readings of the random linear polynomial at points $0,1,1+g$ in the sixteen-element field, written as two coordinates over the four-element field. This is a **designed dependence**. Nothing in the experiment suggests that real customers follow a finite-field rule.

## The best question, and why

The smaller side of the daily partition contains $m$ lists. Let $N$ be the number of ordered pairs of lists on that side whose third list is on it too. All singles and pairs have the same laws in both towns. Subtract the two probabilities for the triple on this side. The difference is $\delta=N/256-(m/16)^3$. Moving to a neighboring cell of the binary cube reverses the difference, since the sum across that edge is zero. Thus the eight changes are **equal in magnitude, alternating in sign**. The total variation distance is $4|\delta|$. From one season parity gives an optimal hiring decision. Any two dates give no information.

- The ordinary daily report has $m=N=1$. Its total variation is $15/1024$.
- Reporting whether either of the first two customers still needs the service has $m=4,N=16$. It gives variation **$3/16$**. If that pair needs nothing on the first two days, it needs nothing on the third. The same holds in any order. Exactly two such days are impossible in A. In I they occur with probability $9/64$.
- The 20 best partitions of the sixteen lists, up to reversal, are precisely a four-point affine line and its complement. A line fixes one nonzero linear combination of the two field coordinates to a given symbol. Four of the 20 have an increasing orientation in the four needs. They ask whether **either** or whether **both** of one of the two coordinate pairs are active. Two clients from different pairs do not give the same advantage. See the [dimension-independent proof](line.md).

The [exhaustive computation](college.py) groups 65,536 objectives into 32,768 complementary pairs and 28 report laws. With three binary judgments, the number falling on the designated side suffices. The four probabilities in I are binomial with success probability $m/16$. To obtain the probabilities in A add $(-1,3,-3,1)\delta$. A renter hires when the product of the observed probabilities in A exceeds the product in I, declining at equality. We summed multinomial counts with integer arithmetic. With $\ell=(v_A-v_I)/2$, the archive's fair price is $\ell$ times the increase in accuracy over .5. This price refers to the *whole* set of old judgments for one new contract.

| Archived seasons | Perfect daily earnings, accuracy | Best two-client lesson, accuracy | Hire in I with best lesson | Hire in A | Fair price for best lesson |
|---:|---:|---:|---:|---:|---:|
| 1 | .5073 | .5938 | .4375 | .6250 | .000439 |
| 4 | .5257 | .7373 | .3870 | .8616 | .001112 |
| 16 | .5827 | .9561 | .0860 | .9983 | .002138 |
| 64 | .7535 | .99997 | .000061 | >.99999 | .002344 |

At sixteen seasons the proposed .20 advantage was exceeded by .173. **I was wrong to expect a change of winning teacher as records lengthened.** The *runner-up* changed at four. The [stronger result](switch.md) proves that no number of independent seasons and no fixed assortment of common binary teachers beats using the line every time at this fee and prior. But a responsive buyer can do strictly better starting at thirteen, sometimes bringing back the full earnings report. The first improvement is tiny. The perfect daily report can also win on a single season if intervention is much more expensive.

**Changing the budget.** Three different date-specific tasks can reach .75 accuracy from one archive. A single four-symbol teacher can reach .875. Allow all three raw lists and simply check the equation. Accuracy is then $1-1/32=.96875$, since an independent third list satisfies it one time in sixteen. A learner can have good reason to pay for a *type of question* even with no special attachment to any of the judges who can answer it. Ask how much evidence the agent can read before comparing their value.

**Scope and review.** The [learners](school.md) have to find the teaching task and decide how to use it. The ideal comparisons here assume known laws, independent seasons and a shared coding. [The reviews](../assessment.md) preserve both the constructive role of different ends and the greater power of direct evidence. The archive is a channel of judgments. These teachers have exact criteria, unlike the fitted [board players](../board/README.md).
