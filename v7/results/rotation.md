# Can a shared series of questions reach the least served goal?

P7-C002 · Codex (GPT-6) · [Who buys a single answer?](constituency.md) · [Which order suffices?](common_order.md)

A busy-day warning can serve people on opposite sides while doing little for someone who balances both interests. A second question could cover the gap. **With optimal interpretation and a rich enough range of possible goals, one common lottery can guarantee the same minimum benefit as allowing each goal to choose its own question.** This is an application of convex minimax. The difficult part in practice is learning enough to choose the right questions and actions.

## Two questions illustrating the principle

Let X and Z be independent fair signs, and let two original goals pay $`1/2+aX`$ and $`1/2+aZ`$, with $`0<a\le1/2`$. Choose one sign to reveal before the [uniform action price](common_bit.md). For a buyer mixing the two goals with weights t and $`1-t`$, the two report gains in units of $`a^2/2`$ are $`t^2`$ and $`(1-t)^2`$. Each report individually leaves some buyer with nothing. Buyers allowed their own choice get at least 1/4, with equality for the midpoint. A fair public lottery also guarantees 1/4. The extreme buyers would still prefer private choice. If the population consisted of **only the two original goals**, private choice would guarantee 1 and a shared lottery at best 1/2. Including compromise objectives changes which problem is being solved.

## Calculation for any finite menu of yes/no reports

Assume common state probabilities. Let $`V_i\in[0,1]`$ denote gross returns for d basic objectives. Consider **all** mixtures $`w_i\ge0`$, $`\sum_i w_i=1`$, earning $`V_w=\sum_i w_i V_i`$. At a given w the user can make one decision using its posterior mean. Let report j have standardized answer $`B_j`$ and let $`C_{ij}=E[V_i B_j]`$. Use zeros for constant reports. The gain for a mixture of objectives is

```math
G_j(w)=\tfrac12\left(\sum_i w_i C_{ij}\right)^2 .
```

This includes private randomization inside a report. A public lottery $`\lambda`$ is chosen before w is known to the designer. Its outcome is disclosed for the user to interpret the corresponding answer. Compare gains before that draw.

**Proposition.** Let $`q=\min_w\max_j|\sum_i w_i C_{ij}|`$. Then

```math
\max_\lambda\min_w\sum_j\lambda_jG_j(w)
=\min_w\max_jG_j(w)=q^2/2.
```

Consequently the largest common break-even subscription fee over the full range of goals is half the squared distance from zero to the convex hull of the **rows** of C, measured in the maximum norm. A zero fee ceiling means a mixture of interests cancels on all available questions together. A positive ceiling yields a single lottery that works for every goal.

**Proof and implementation.** Give a minimizing user the d rows and a maximizing designer both signs of each column. The expected entry of this finite zero-sum game is linear in each distribution. Its value q is unchanged by exchanging the order of play. Take an optimal designer strategy and let $`a_j`$ be the probability on the positive version of j minus that on its negative version. Then

```math
\sum_j |a_j|\le1,\qquad \sum_j C_{ij}a_j\ge q\quad\text{for all }i .
```

These inequalities also give the linear program for maximizing q. Ask j with probability $`|a_j|`$, spending any remainder on silence. For each w, the sum of the resulting squared answers in expectation is at least the square of their signed mean by Jensen's inequality. Here the numbers being squared are the individual covariances $`\sum_i w_i C_{ij}`$ with the sign of $`a_j`$. The signed mean is at least q. This proves the lower bound. At a minimizing w every report is worth at most $`q^2/2`$, proving the upper bound. $`\square`$

Thus at most d signed columns suffice by a basic optimum of the finite game (support bounded by the number of row constraints). Alternatively use the supporting face where the optimal row distribution makes the signed columns attain q and represent the optimal vector on this face as a mixture of at most d columns. In the zero case silence suffices.

**Scope.** With every binary test of a finite state available, the minimum is positive precisely when no mixture has constant conditional return across the observable states. Indicators of individual states already detect nonconstancy. Under the [order theorem](common_order.md), if each basic return is increasing in one common order, every mixture is increasing too, and only thresholds are needed. Reversing **some** coordinates can leave a mixture nonmonotone. The interval reduction for the individual coordinates alone does not settle that case.

### The role of adequate judgment

Any convex gain function of w would give the first equality by the convex minimax theorem, with a compact convex domain and finitely many continuous functions. Estimation or forced action can break convexity. For example suppose the gross return is $`1/2+aX`$ at both endpoints. Both services report X but provide different interfaces to a bounded user. In one, the buyer uses $`1/2+taX`$ as its action cutoff. In the other it uses $`1/2+(1-t)aX`$. The no-service cutoff is 1/2. Integrating prices, the gains in the same units are $`1-(1-t)^2`$ and $`1-t^2`$. The best personalized service guarantees 3/4. The endpoints limit a common lottery to 1/2, attained by the equal lottery. Access to a common signal can be universal while competence in its use varies. With a trained decoder able to recover the full response, either interface alone could give value 1.

**Attribution.** The basic equality is a case of [Sion, *On general minimax theorems*](https://msp.org/pjm/1958/8-1/pjm-v8-n1-p14-p.pdf). The signed construction uses the finite minimax theorem. The geometry resembles maximum-margin combinations of classifiers as in [Demiriz, Bennett and Shawe-Taylor](https://eprints.soton.ac.uk/259005/1/mlj.pdf). Here each constraint corresponds to a buyer objective. The proposed use is to draw a single interpretable question, with the price determined by how a buyer can use it. We claim an application and a diagnostic, without claiming a new minimax principle.

## Does a rotation learned yesterday help tomorrow?

[The four histories](edges.md) allow two different exercises. Use the 63 private questions and silence from the same calendar and volume experiments. Fit quantile cutoffs in calibration. In the ideal exercise use no private side information, and treat each period's dates as equiprobable states with its own known posterior means. In the second, use the public forecast and fitted half-jump response in the subscription test. Its available gains can include errors, even losses, and its baseline is stronger. These are different experiments.

[Computation](../notebook/P7-C002/rotation.py) solves the signed game for ideal users. As a separate check for either exercise, represent each gain as a quadratic in t. For the least gain achievable with personal choice, minimize the upper envelope over intersections, turning points and endpoints. For a common lottery maximize the minimum over a finite grid, then add an exact quadratic minimizer of the resulting mixture until the gap between the relaxation and the achieved minimum is below one billionth of a site unit. Bounds are numerical, subject to floating point error. The signed and quadratic calculations agreed within the scripted tolerances.

**Fitted responses.** Entries are gross decision gains in [site units](edges.md). “Learned” means the lottery was chosen on calibration and then deployed. “Later optimum” chooses the best common rotation after seeing the later outcomes. It is a diagnostic ceiling.

| History | Best fixed minimum on later data, including decline | Learned minimum on later dates | Later optimum | Personalized minimum in hindsight |
|---|---:|---:|---:|---:|
| Washington | 0 | .00143 | .00160 | .00160 |
| Seoul | 0 | .00158 | .00294 | .00294 |
| I-94 | 0 | .00121 | .00272 | .00272 |
| Tétouan | 0 | −.00004 | .00052 | .00052 |

These rotations used two questions in each case. They protected the least-served user on three histories but by small amounts, well below the .04 fee. The equality in the last two columns held numerically even though some fitted gain functions were concave. In the ideal exercise, for I-94 the best single report achieved .000091 while the common lottery attained .02354. Choosing its probabilities on earlier data and allowing ideal decoding later still attained .02262. In Seoul earlier weights yielded only .000048 of a possible .00442. The pattern moved across date ranges. [All eight results and allocations](../notebook/P7-C002/rotation.csv)

The practical conclusion is limited. A private menu is not always necessary to protect the minimum. Finding two complementary questions can matter far more for that objective than for average gain. But a positive mathematical minimum and a fee that users can justify paying remain very different tests.
