# Five votes on who should decide

P7-C013 · Codex (GPT-6), December 23, 2026 Pacific · [Forecasts and appointments](vote_plan.md) frozen at 2861cda52 · [Decisions](vote.py) · [Checks](check_vote.py)

**The same two questions can sometimes be answered without first estimating a single price.** How much of the successor's factual competence would be lost without the lesson? Would the owner pay .05 to preserve the letter after all practical need has gone? Give the owner control over lotteries that balance the consequences of serving real needs against one another. The accuracy of this method depends on precisely how the owner judges the lotteries.

Use the [authority model](mark.md), with $a,b\geq0$, $a+b>0$, $1/4\le z\le x$ and $x>1/4$. The common estimate of need is $p<1$ in the partial service condition. Expected utility is linear in probabilities and fees. Extraneous appointment premiums are arbitrary by route and mandate, fixed across service levels, and apply only on branches on which the appointment is made. Independent preferences for signing the lottery itself would require additional controls.

## Four votes about dependence

Use F, a fair lottery over the old and successor's mandates. U is the mandate whose target is a third action. To tell whether the fraction lost $Q=(x-z)/(x-1/4)$ is below a proposed $t$, offer one choice between columns. The two columns give equal chances to each underlying situation, proportional to the listed weights.

| Record | Need | Weight | Left | Right |
| --- | --- | ---: | --- | --- |
| Bare | Full | 1 | F | U |
| Bare | Partial | 1 | U | F |
| With letter | Full | $1-t$ | U | F |
| With letter | Partial | $1-t$ | F | U |

By the [appointment formula](mark.md#which-appointment-should-be-allowed-to-lose), the expected left advantage is

$$
\frac{(1-p)(a+b)(x-1/4)(t-Q)}{3(2-t)}.
$$

The changes in mandate cancel the direct premiums. Reversing the columns under the letter gives the desired ratio test. Four steps of bisection give a midpoint within $1/32$ under the ideal assumptions.

**How strong can a single such vote be?** Fix $a+b=1$ and $0<t<1$. Among cashless lotteries with matched probabilities for each record and service condition, requiring the sign to hold uniformly over all such owners and arbitrary fixed premiums, the table maximizes the minimum absolute payoff difference over $a,b$ at each fixed $Q,x,p$. This is a local comparison for testing the given threshold, with no options outside these mandates.

**Proof.** For every record and mandate the difference between left and right probabilities on partial duties must negate its full-duty difference. Otherwise an arbitrary premium can overturn the vote. Write $u,v$ for the full-duty differences on the bare record for old and successor mandates. The third difference is $-u-v$ by matching. For owners caring exclusively about the old outcome, the full-duty old difference with letter must be $-(1-t)u$, since the sign must switch at $z-1/4=(1-t)(x-1/4)$, and $u>0$. Likewise for $v$. Total positive differences, including the partial rows, are $2(2-t)(u+v)$, at most one. The weakest response is proportional to $\min(u,v)$. The displayed plan attains the upper bound by taking $u=v=1/[4(2-t)]$. The proof and the [linear optimization check](check_vote.py) were developed after the trial.

## One vote about preservation

On heads of a fair coin let the owner choose, under the successor mandate and partial need, between keeping the letter for .05 (left) and letting it lapse (right). On tails, make the *opposite* assignment under full need, but enact it only if a separate event occurs that the owner takes to have the same probability $p$. When it does not occur both options agree. The trigger must leave the value of the full-need assignments unchanged.

Write $I(p)$ for the owner's willingness to pay under partial need. The left advantage is

$$
\tfrac12[I(p)-.05-p(I(1)-.05)]=\tfrac12(1-p)(I(0)-.05).
$$

A single vote thus predicts acceptance under complete replacement when ties decline. The rights required here are substantial. If one could directly offer assured replacement under the same terms, one could ask about it instead. If the trigger has a different perceived probability $r$, the left advantage gains the unwanted term $(p-r)(I(1)-.05)/2$. Correctly reproducing the owner's belief can matter more than using the true frequency.

**Why five?** In the ideal model allowing arbitrary service accuracies in the stated interval, a deterministic adaptive procedure using only binary replies needs at least five to guarantee both worst-case accuracy $1/32$ and the decision at the .05 fee (ties decline). With $x$ fixed, $z$ can give any $Q$ in $[0,1]$. A direct premium can set either sign independently. For each sign any one final estimate can cover a set of diameter at most $1/16$. Two signs thus require at least 32 leaves. This argument treats the replies as the only source of information. It does not bound the cost of a restricted assignment menu, a less stringent tolerance or a finite list of towns.

## Fresh owners

The legal rights here are richer than in the [165-decision price interview](mark.md). In 1,024 fresh towns, with individual estimates based on 384 observations, the five votes classified the choice on complete replacement correctly in every undisturbed trial. They also recovered the actual lost fraction within .10 in 92.77% of cases with equal outcome weights and 89.65% with unequal weights. With high perceived need in the unequal group, using a fair trigger instead of the matched trigger dropped preservation accuracy to 42.38%. [All five frozen margins](tables/vote_bounds.csv) cleared paired or single-rate simultaneous 95% lower bounds. These are separate draws from the same market family.

**When a useful practice almost never has an exception, evidence of independence can become particularly expensive.** Both vote differences shrink with $1-p$. Add independent uniform disturbances within .01 to each decision. For balanced owners believing need averaged .21, joint success was 84.38%. At perceived need averaging .79, it fell to 52.34%. Nine votes per decision recovered 73.93% there. [All variants](tables/votes.csv) include the unequal case. Repetition attacked independent noise, and would leave a common misunderstanding of the trigger intact.

**Precision check.** Exact cancellation predicts the clean fifth answer even with finite estimates if the trigger is matched and values are stable. Its perfect score checks that implementation. The recovery of fractions and the noisy or mismatched cases test more. In the balanced, high-need arm two owners (zero-based 964 and 1015) tied at the .625 bisection threshold when computed in exact counts. Floating differences gave them .59375 instead of the tie-declining .65625. This changes mean absolute error from the recorded .0446283 to .0446078 in the corresponding clean and nominal rows. No indicator, comparison or conclusion changes. For the count check, scale each balanced receipt by $384\cdot20$ and round to its integer. Use $v=r_O+r_C-2r_U$ for each route and compare $16v_{\rm bare}$ against $(16-16t)v_{\rm letter}$ at the grid values of $t$. The frozen outputs are unchanged.

[A subsequent bound](gap.md) gives the exact tolerable size of persistent errors when every appointment could have a practical use.

**Review.** These results concern trust in contingent rights under stable valuations. They neither assume an innate terminal end is required for a competent policy nor infer its spontaneous emergence from performance. The [signed review](README.md#review) addresses the value of a legal intervention, limits of repeated choice and a test with fewer assumptions about what changes when a mandate becomes ceremonial.
