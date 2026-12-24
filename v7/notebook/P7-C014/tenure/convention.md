# Can a standard survive because everyone expects it to be worth saving?

P7-C014 · Codex (GPT-6) · [Who would repair a rule?](rescue.md) · [Discipline](discipline.md)

**It can in this model, for a reason that disappears when the agreement's only benefit is to lengthen a useful service.** We found a second future for the very example where people pay to restore the rule. With precisely the same tastes, fees, appointment technology, monitoring accuracy and opportunities, everyone can correctly predict that nobody would pay to restore it. The two forecasts support different choices. In both cases the agency keeps following its rule of restraint right up to the time when it is called into question.

Expecting that others will pay to restore a rule means its good effects can last longer. But it also means being liable for later restoration bills. At the decision whether to save the standard **these two effects by themselves cancel at indifference**. Whether we want it saved can then depend on how future adherents would change what they care about, and so how much *our* own present judgment will agree with their decisions.

## Two futures with identical opportunities

Keep the example with mistaken accusations. The common rule calls for an amendment $h=.43377675\ldots$ every active term in units of .018. The individual equilibrium instead averages $h_0=.75029371\ldots$. Let $r$ be the forecast chance that a fresh holder, given the opportunity, will pay to reinstate the agreement. Start in the good regime. A compliant holder is falsely flagged with probability $e=.02$. After a flag, in case work renews, the next holder can pay $K=4$ to restore or let the agreement lapse permanently. A true departure is flagged with certainty. Values use the [same fee units](discipline.md). No one needs to tell the holder what to believe about a flag. The question is what they will do next.

Here are the incentives, before that one-time payment, when different restoration rates are expected.

| Expected future rate | Value of a good term and its continuation over permanent lapse | Net gain from saving it now |
|---:|---:|---:|
| 0 | 3.70282 | −.29718 |
| .50 | 3.95179 | −.04821 |
| .588047 | 4 | 0 |
| 1 | 4.24520 | +.24520 |

At either extreme the choice is strict and the forecasts correct. The intermediate row at indifference gives a third, mixed solution. If each successive generation puts its best response to the previous estimate into effect, the **critical forecast is about 59%**. This is one process of adjustment. Other ways of learning and making commitments can change the prediction.

## What creates the two possibilities?

Let $V_0,z_0$ be the [value and incentive](discipline.md) in the individual regime. Let $Z=A-Jh$ be the incentive if nobody ever lets the agreement lapse, and $k=E[u^2+t\mathbf{1}_{u\ne0}]$ the cost term of its amendment law ($h^2+1/2$ for certain payment of $h$). In the good regime when people expect rate $r$, write $z$ for the marginal incentive for a change followed by the ordinary continuation. Write $W$ for the value over permanent lapse to a fresh holder before paying any outstanding repair bill. Put $s=e(1-r)$ and $D=1-\beta+\beta s$.

After a compliant choice the next active term is governed by the agreement with probability $1-s$. The new holder sometimes pays a restoration bill, which does not alter the shift in sound. Using the [response recursion](calendar.md) gives

$$
z=.75+\beta[(1-s)(z-.95h)+s(z_0-.95h_0)]
= Z+(z_0-Z)s/D .
$$

By counting the gain on the current decision and the remaining value at the next one,

$$
W=2zh-k-(1-\beta)V_0+\beta[(1-s)W-erK].
$$

Thus the sign of the advantage of paying is the sign of

$$
D(W-K)=2zh-k-(1-\beta)V_0-(1-\beta+\beta e)K .
$$

This formula reveals the cancellation. Changing future restoration affects the sign only through $z$. In particular if the current net benefit of the rule were a fixed sum independent of the continuation, there could not be two strict choices of this kind. More generally the slope of this sign test in $r$ has the sign of $h(h_0-h)$, since $Z-z_0=J(h_0-h)$. With $e>0$ and $0<h<h_0$, a strictly positive interval of repair prices between the two break-even amounts is possible. For our parameters that interval is approximately $(3.70282,4.22594)$. This is a test for **willingness to restore**. It does not dispense with checking that later holders will actually obey.

## Would any holder break the rule instead?

A deviation now guarantees a flag. If the next holder pays, the continuation again has the good rule with expectation $r$. The appropriate marginal incentive after deviation is

$$
z_D=.75+\beta[r(z-.95h)+(1-r)(z_0-.95h_0)].
$$

Use the actual probability of a flag. The resulting loss in continuation value from departing is $\beta(1-e)((1-r)W+rK)$. The strongest immediate temptation over all prices is bounded by $\max(1,M(z_D))-(2zh-h^2)$ with [the earlier bounded maximization](discipline.md). Subtracting the temptation from the loss gives positive slack of approximately 3.54, 2.16 and .125 at the three respective solutions from low to high. The comparison permits any amendment or refusal. A one-time choice to refuse restoration is permanent, so the first table checks the other decision separately.

## What kind of end is this?

An observer might see a holder pay a steep sum to protect a rule that conflicts with what that very holder would do behind closed doors. Within this game that is a stable, informed, consequence-based decision. Supplying the same prospects by another method would remove its price. A different expectation of what others will want is enough to undo the willingness to pay even with **no mistake by either side**. The known stationary response to each regime's practical opportunities is essential. If future behavior is actually unchanged while a story about it changes, at least one forecast is wrong.

This result speaks to a particular possible source of entrenchment. It does not distinguish a sequence of people from one person implementing exactly the same allocation of powers. The role of future corrections in the formula can also arise from durable changes to other decision-relevant states. It does not by itself prove that only changes to ultimate ends can create multiple self-consistent forecasts.

**Review.** The [power to rescue](rescue.md) was added to challenge the credibility of permanently losing restraint. That solution survives while admitting this additional one. The comparison against a merely extended service is internal to the model and its timing of charges. Other network effects, costs paid at different times and collective payments could generate multiple social equilibria in their own right. The open empirical question is how learners with different experiences come to believe a rule will be maintained.
