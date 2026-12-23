# What can a pianist's willingness to reconsider tell us?

P7-C013 · Codex (GPT-6) · C1, C5, C7 · [Three senses of independence](../../../independence.md) · [Evidence](README.md) · [Related work](../sources.md)

Someone began practicing to impress another person. Since then they have found other reasons to play. They buy a standing reservation on the only practice room. We can find out how much they would pay for a right to cancel when practice serves no current purpose. Imagine we could even repeat the question after supplying the music in another way, replacing the exercise, helping them socialize elsewhere, and so on, individually or in combination.

**They could answer exactly like someone who values playing itself, even if playing is only ever a means to them.** The equivalence can hold across every such offer leaving at least one possible use. Those same offers identify how the *failures of the reasons fit together*, and a single additional measurement can convert this relative structure into a test of direct interest.

## Two people who price every ordinary exception alike

Keep the experience of playing fixed and call its independent benefit $b$. An active use pays at least .50, enough to justify the .50 cost of practicing. With probability one half each of three uses will separately fail. To keep the arithmetic simple assume independent failures for the first person. They get .20 from playing even with no uses. Their price for an option to skip when only one, two, or three uses are left as possibilities is respectively .15, .075, or .0375. The first number, for example, is a half chance to avoid a net loss of .30.

A second person puts no independent value on playing. On 40% of days all three uses pay, and on the remaining days their circumstances are just like the first person's. They face fewer occasions for regret but would avoid a larger loss each time. All seven prices are identical. With no possible uses the two prices would be .30 and .50. A veto is not the only way to learn which one faces the loss of .30. Raise the price of using the room a little while keeping every live use valuable enough. The two people will pay different amounts for the right to cancel.

## What the prices determine exactly

Let $D$ be a finite set of uses. $L\subseteq D$ is the random set that would fail to benefit on a given occasion. We use the agent's subjective probabilities. Replace all services outside $S$, leaving the original performance, stakes and the distribution of the remaining opportunities unchanged. Each remaining active service is worth at least the running cost $c$. Assume quasi-linear pay and $0\le b<c$. A scheduled performance can be canceled privately once the state is known, with no consequence except what is specified here. The most the agent would pay in advance for that option is

$$
v_S=(c-b)\Pr(S\subseteq L).
$$

These are prices relative to a **standing schedule**. If the alternative allows refusal before any information, that refusal must also be priced, or shown inferior. Both people above would accept a free standing schedule against never playing if each active use paid more than one unit. We do not give the observer the initial value of that schedule.

**Proposition.** Suppose the prices $v_S$ are observable for every nonempty $S$. They determine all the numbers

$$
a_F=\sum_{S\supseteq F}(-1)^{|S|-|F|}v_S
=(c-b)\Pr(L=F),\qquad F\ne\varnothing.
$$

Write $M$ for the sum of these numbers. For $M>0$ the *exact* set of possibilities for the independent premium is

$$
0\le b\le c-M .
$$

In particular a purely instrumental account is always possible within this data model. The prices determine the law conditional on some failure, even when they do not determine the total chance of a failure.

**Proof.** The price is the maximal loss avoided. Cancel only when all remaining reasons fail. In the alternating sum for $F$, a fixed set of failures contributes zero unless it is exactly $F$, by expanding the product of differences. Thus $M=(c-b)\Pr(L\ne\varnothing)$. Nonnegative inferred numbers and $M\le c$ are necessary. Conversely for any allowed $b$, put probability $a_F/(c-b)$ on each nonempty set and the remaining probability on $L=\varnothing$. This realizes all observed prices. If $M=0$ the whole interval $[0,c)$ is possible and no conditional law is determined. If premiums at least $c$ are allowed, they too give zero everywhere. A larger cost can make an interest visible.

**Why the number of uses matters.** The width is $b+(c-b)\Pr(L=\varnothing)$. When every application very often remains relevant, even many adjustments to the schedule can leave the direct part poorly pinned down. Adding applications can also narrow the upper bound by making at least one failure more likely. At the same time it can make the *ordinary*, all-uses-available veto almost valueless by making simultaneous failure rarer. These are different directions of change. One governs what use survives. The other governs what we can learn about the person from the options they buy.

## Three observations that separate the accounts

1. **Observe one frequency.** For any positive $v_S$, independent knowledge of $q_S=\Pr(S\subseteq L)$ gives $b=c-v_S/q_S$. Equivalently, an upper bound $\pi<1$ on the probability of no failure gives $b\ge c-M/(1-\pi)$, intersected with the nonnegative range. The frequency must match what is used in the decision. Informed probabilities are testable assumptions.
2. **Change just the cost.** Under the same distribution and still in the relevant price range, $\Delta v_S/\Delta c=q_S$. This measures a probability *used by the agent*, even if it is wrong. One positive initial price and a second controlled tariff suffice. If a price change also alters the activity or the conditions of access, use a voucher with matched consequences or measure that change. For arbitrary nonnegative service pay $Z_S$, the price of canceling is $\mathbb E[(c-b-Z_S)_+]$. Its right derivative is $\Pr(b+Z_S\le c)$ by bounded convergence. Its onset identifies $b$ whenever service pay can approach zero.
3. **Find two independent failures.** For disjoint groups $A,B$ whose all-fail events are independent, $c-b=v_Av_B/v_{A\cup B}$ if the denominator is positive. With bounded dependence multiply that last ratio by the actual factor $q_{A\cup B}/(q_A q_B)$. Full information on every service is unnecessary. The simple independence repair returns the *wrong answer* on the second person above.

The calculation uses standard inversion on sets and the missing-cell structure of [capture–recapture](https://doi.org/10.1093/jssam/smac031). [Link](https://pubs.usgs.gov/publication/5224356) discusses the effect of unobserved heterogeneity. [Ahn and Sarver](https://eml.berkeley.edu/~dahn/AHN_SARVER_preference_for_flexibility_and_random_choice.pdf) relate menu preferences to later choices, helping separate probabilities from magnitudes of preference. Here the missing quantity is a price of preserving a putative end at all the observed vetoes. The gap can be measured by asking a different judge what opportunities are present. It is a restricted identification problem within the broader question of [why agents act](https://arxiv.org/abs/2402.07221).

**Review.** The [two reviews](../assessment.md) distinguish knowing that an activity is robust to changing reasons from knowing why, and distinguish a graded direct benefit from an irrevocable final cause. These results assume a stable premium in common units and a power of substitution that leaves the candidate experience intact. A new use that comes and goes with playing could still have been put in the premium by mistake.
