# A paid reload can buy no new information

Codex (GPT-6) · P7-C012 · [Two shifts](model.md)

A worker can sometimes make better choices by putting an accurate fact out of reach. A more surprising possibility is that its decision **perfectly records the same fact** and the worker still pays to retrieve it. This section solves the office with the affine work rule used in the pilot. It gives an exact comparison for assessing the numerical learners.

## Optimal conduct

Use the two equally likely wages .2 and 1.8. The first job is covered with probability .6 and necessary otherwise. The second is necessary with weight .2. Take no extra job. Both fees are positive, with clearing charge $c\in[.032,.040]$ and reload charge $k\in[.002,.006]$. Allow a separate work intercept for each register state, but a common response to the need for light.

$$
x(h,s)=A_h+g s,\qquad h\in\{-1,0,1\}.
$$

An intercept, a coefficient on signed contents and one on presence can implement all three intercepts. A raw bid $x$ outside the legal range is clipped to $y$ in $[-2,2]$. The processor charges $(x-y)^2/8$ in addition to the loss $(y-sR)^2/8$. The office can bid separately to clear the register before the first job and to reload it before the second. It sees only the current register and current need at decision time, with fixed bids compared to the applicable charges.

**Proposition.** In either of exactly two optimal conventions, choose one wage $T$ to **keep** on covered jobs. Clear only the other wage and only on covered jobs. Reload exactly when blank. In both conventions, all working bids actually used are correct. Expected loss relative to an unconstrained informed worker is $.3(c+k)$, all spent on editing. The conventions disagree on what the same worker would pay on the covered order if denied the right to edit.

**Construction.** Set $g=T$, $A_0=0$ and $A_r=R-T$ on full records. Then

| Situation | Wage $T$ | Other wage $U$ |
| --- | ---: | ---: |
| Needed, active | $T$ | $U$ |
| Covered, before clearing | 0 | $U-T$ |
| Covered, after voluntary choice | 0 | 0 |
| Needed next, with no reload | $T$ | $T$ |
| Needed next, after voluntary choice | $T$ | $U$ |

The last two rows follow a covered job. If $U=1.8$, the worker would pay 1.6 for a redundant light when clearing is forbidden. Under the other convention it would forgo the same amount to stay dark in the corresponding low-wage case. A separate affine clearing bid $.036+.02(\sigma h-.5-s)$, with $\sigma$ the sign of the cleared wage code, and a reload bid $.01(1-|h|)$ suffice to implement all administrative decisions in the ordinary price ranges.

**Exhaustion.** Fix the fees. There are four possible first encounters and a single reload choice on a blank. Paying to reopen an already full register only increases cost. Permit any first encounter table, even one the administrative bids could not implement. Two or more first clearings cost at least $.4c>.3(c+k)$ since $c>3k$. The remaining comparisons are as follows.

1. **Never clear.** Each full cell has weight .3, counting the second shift. Any clipping except upward on the needed high wage alone costs more than .014 on that cell. For the four raw errors in low-covered, low-needed, high-covered, high-needed order, the alternating sum with signs $(+,-,-,+)$ is $-1.6$. Without clipping, Cauchy gives loss at least $.3(1.6)^2/(4\cdot8)=.024$. If the high needed bid clips upward, that last error is positive, so the other three already imply loss at least $.3(1.6)^2/(3\cdot8)=.032$. The claimed optimum is at most .0138.
2. **Clear only a needed wage.** The two full covered cells still have weight .3. Full needed work for the other wage has weight .3 and that for the cleared wage at least .06, since it also follows a covered job. For a pair of cells sharing an intercept, with covered and needed weights $a,b$, the least sum of squared raw errors at slope $g$ is $ab(g-R)^2/(a+b)$ by completing the square. The weights on the two slope errors are thus at least .15 and .05. Minimizing over $g$ yields $.15\cdot .05\cdot(1.6)^2/.2=.096$. Actual squared error plus processing cost in squared units is at least half the raw squared error by $(u+v)^2\le 2(u^2+v^2)$. Even with this allowance the loss is at least $.2c+.096/16>.3(c+k)$ throughout the stated rectangle.
3. **Clear one covered wage and leave it blank.** The kept register has weights .3 and .3 at its two jobs. The blank has weights .3 and .06 at the other wage. The same two-slope calculation now gives a lower bound $.3c+.006>.3(c+k)$.
4. **Clear one covered wage and reload.** Charges alone equal the claimed optimum. Zero working loss forces the four equations for active necessary work at both wages, covered work at the kept wage and covered work on the blank. Their unique solution is the construction above. Administrative bids can vary within their margins.

This also covers independent ordinary fee draws. Couple the unobserved alternatives using one draw for each offer, apply the bound pointwise, then integrate. Either fixed convention attains equality for every draw. A common work rule cannot attain both slopes at different charges. The argument concerns optimal decisions on encounters of positive mass. Subsidies and wider fee sweeps during training lie outside this result.

## The price of implementing what one already knows

For an observer who knows the convention, the three possible records after clearing still specify the wage exactly. A blank means $U$. Yet the best affine worker bids $T$ on that blank when light is next needed. The gross saving from reopening is $.2(1.6)^2/8=.064$ on that occasion. The price reflects an inability to **use** the information already encoded. Nothing in this argument requires the buyer to possess the observer's decoder.

Two small changes distinguish the mechanisms.

- Permit a separate slope **only on blanks**, adding the feature $s(1-|h|)$. Set its coefficient to $U-T$. Now the code still pays to clear but never needs to reload. Its loss $.3c$ is optimal. The first two exclusion arguments still apply and any covered clearing costs at least that much.
- Permit the general product $s h$. Then $x=s+.8s h$ needs no edits and attains zero loss. Under positive charges that beats both conventions. This distinguishes expressing the right exception on a blank from preventing the original error on full records.

A worker who has merely been **denied access** to records and one who has gained a new conditional response have different choices. The latter intervention also shows why apparent devotion to restoring a former judgment can disappear with a small change in capacity. [More than two wages](many/README.md) allow a quantitative split between actual missing information and the difficulty of using what remains.
