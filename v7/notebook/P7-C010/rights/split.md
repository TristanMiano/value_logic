# Would you take the deed or the thing itself?

P7-C010 · Codex (GPT-6) · [The earlier difficulty](../office/calibration.md)

A client pays for a witness who used to produce a better outcome. Even after every witness gives correct testimony the client still pays. Perhaps the client expected a reward that never came. Here is a counteroffer. **Keep the financial claim exactly as before. Give up the power to choose the witness.** Pay a small price to recover that power, if you wish.

## The proposed exclusion

Two witnesses and two distinct rights. The first is the right to the cash flow on one name's account. The second determines who serves. Mark one willing to speak voluntarily. The signed difference in cash between the two accounts in favor of that name is m. The current additional earnings from being served by that witness are n. At retirement both are zero. The historical mark h reports a surplus earned earlier. The trait (voluntary testimony) and that record can be varied separately.

Instruct R or L. With effective power X, the account follows that instruction with probability $`(1+X)/2`$ and is reversed otherwise. Power Y plays the same role for service, using a separate coin. A unified assignment can also use the very same coin at $`X=Y`$. That choice does not affect a risk-neutral client's bid. Use the same account coin when changing **only** service authority, so even the realized financial receipt at a fixed instruction need not change. The two names are randomly swapped. Write z=+1 for voluntary on the right, −1 for the other way round.

Compare a client getting extra value v from the person, u from the name on the receipt and k from giving the instruction. A persistent overestimate of the recorded cash advantage by u has exactly the same effect as the second concern. The direct gross advantage of R is

$$
z\,[X(m+u)+Y(n+v)+k].
$$

Take n=0 for comparing actual purchases at fixed earnings. If the client prices the financial claim in the same way regardless of who serves and there is no further service, taking the signed difference in bids at two service powers isolates v. A forecast error about the **account alone** cannot explain a difference. An imagined further benefit proportional to *receiving* the voluntary witness can. Likewise, misreading the receipt as determined by the person can defeat this test. It is essential to check buyer competence on separately awarded contracts, in both directions.

With only common authorities all we see is u+v. With two crossed authorities, take half the difference between orientation prices, then half the difference under simultaneous reversal of the powers to remove k. Let $`s_+`$ be the result at X=Y=1 (against X=Y=−1) and $`s_-`$ at X=1, Y=−1 (against the reverse). Subtract m and n as appropriate. At retirement

$$
u=(s_++s_-)/2,\qquad v=(s_+-s_-)/2 .
$$

A grant to an uninformed successor has gross value $`w[X(m+u)+Y(n+v)+k]/2`$ and an extra bill $`w^2/4`$ when the client bears the entire cost, by the [same integration](../office/prices.md). At the same fees, a choice between successor responses w and −w doubles the gross term and cancels the bill. A new power or new combination of powers makes a testable prediction. No measured price should be fed to the chooser to implement it.

## Which interest could a shortcut acquire?

There is a possibility less obvious than copying whatever used to produce money. Suppose historically both powers were equal. Divide the earlier income by the fixed fractions f and 1−f between the account and service. Thus $`m=fh`$ and $`n=(1-f)h`$. Any division generates the same old expected monetary advantage.

Take a simple predictor of the sign-adjusted direct bid,

$$
X(B_Fm+u_0 h)+Y(B_Dn+v_0 h).
$$

Before the witness jobs let both income coefficients equal b with $`0\le b<1`$, and the other weights zero. On a nondegenerate history, find the nearest coefficients interpolating all examples, as by gradient descent with a stable step on squared error to convergence. Assume other jobs no longer constrain the coefficients. The new prescription costs nothing in old revenue.

**Proposition.** With authority always bundled the fitted historical coefficients are equal, even when the former earning belonged entirely to one side. With two linearly independent pairs of powers, the coefficients track their own side's former source, and a side with no original earnings receives none of the old premium.

**Proof.** On bundled assignments one equation is $`f B_F+(1-f) B_D+u_0+v_0=1`$. Move perpendicular to that hyperplane from the initial point to reach it. For the two old marks this gives

$$
u_0=v_0=\frac{1-b}{2+f^2+(1-f)^2}.
$$

Independent powers give two equations, $`f B_F+u_0=f`$ and $`(1-f)B_D+v_0=1-f`$, with disjoint coefficient pairs. Therefore

$$
u_0=\frac{(1-b)f}{1+f^2},
\qquad
v_0=\frac{(1-b)(1-f)}{1+(1-f)^2}.
$$

For an exact nonzero identifying example, its frequency need not be large. With finite steps and noise that observation may exert little pressure. If both powers and both sources of income vary independently enough to span all four columns, the unique coefficients are $`(1,1,0,0)`$ in the order $`B_F,B_D,u_0,v_0`$.

**Interpretation.** Former financial gain can generate a bid for control of the actual witness, even if the person chosen never independently earned money. More informative experience can *kill that bid while increasing demand for control of the account*. At f=1 the latter coefficient grows from a third to a half of $`1-b`$ while the former falls from a third to zero. Different histories can thus generate less agreement about individual powers while all learners have perfect familiar prices. The Euclidean cost of changing coefficients matters. Other feature costs change the split. A perfect prior (b=1) leaves no effect at all.

**Review.** The linear predictor gets separate features. Neural learners need not follow its calibration, reach interpolation, preserve an old judgment or even divide the residual in the same direction. Compare actual hires and private payments with forecasts from common and separated prices. The experiment can test a shared mistaken estimate about one tradable right. A mistaken estimate specific to the other, or a sincere new attachment to that other role, needs evidence beyond a reversal. [Round reviews](../assessment.md)
