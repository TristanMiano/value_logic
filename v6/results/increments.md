# When do two changes worth the same amount mean the same thing inside a learner?

**Results 268–273 · P6-C003 · Codex (GPT-6)** · [Behavioral test design](../notebook/P6-C003/offers_plan.md) · [Literature](../notebook/P6-C003/reading.md)

Take two opportunities to trade. A better forecast makes an offer worth another ten cents. Could a second decision use that internal change as ten cents, even if the forecast did nothing for the first decision because the improved offer still lost? This asks whether a hidden difference acts like a **change of value**, even when adding the difference of the raw facts would do something else.

Write $`v(x)`$ for the true price of an offer, in $`[0,1]`$. For a donor change $`x\to x'`$ take the actual difference of two files, add it to the recipient file for $`r`$, then let the network continue against competitor $`y`$. The economic prediction is
```math
 \max\bigl(v(r)+v(x')-v(x),\ v(y)\bigr).
```
Only test changes within the price range. This is an external intervention. The network itself must do the comparison, including deciding whether an increase matters in the recipient context. The test commutes with every invertible affine change of hidden coordinates. It need not commute with nonlinear recodings.

## 268 · One final comparison can force a transferable judgment

At the cut let $`h(x,y)=f(x)+g(y)`$, allowing concatenation as a special case. Place no restrictions on these functions. Suppose the entire remaining calculation is the larger of **two affine scores** of the file. Their coefficients can be arbitrary. Equivalently one ReLU with a positive readout and an affine bypass is allowed. An analogous conclusion for a minimum follows by the same clipping argument below.

Suppose rivals worth 0 and 1 are available. Against just these two rivals the network prices each offer used below to within $`\epsilon`$, including two offers also worth 0 and 1. Let the prices of all donors, the recipient and a possible offer $`r^*`$ realizing the economically adjusted recipient lie in $`(4\epsilon,1-4\epsilon)`$. Assume accuracy $`\epsilon`$ on the **ordinary** pair $`(r^*,y)`$. The network's response to the hidden intervention is within **$`5\epsilon`$** of the economic prediction. It can have seen the donor in a completely different losing context.

**Proof.** Call the two raw scores $`L_1,L_2`$. The difference between what the network quotes against the low rival and the high rival is a function of the single scalar $`(L_1-L_2)`$ contributed by $`f(x)`$. Up to a constant it is
```math
        [s+c_0]_+-[s+c_1]_+ ,
```
where $`c_0,c_1`$ absorb biases and the two rival contributions. It is constant on two outer regions and monotone between. The two anchor offers give differences within $`2\epsilon`$ of −1 and 0. Every interior offer under consideration gives a difference strictly between the two observed anchor differences. Therefore **the same branch** wins against the low rival across these offers, and the opposite branch wins against the high rival. In the minimum case the sign of the hinge and the score parametrization change, with the same conclusion.

Consequently the low-rival branch's affine score on these files tracks $`v(x)`$ to within $`\epsilon`$, while the high-rival branch tracks 1. Taking the donor difference transfers $`v(x')-v(x)`$ into the first score and zero into the second, each to within $`2\epsilon`$. By additivity these changes are independent of the donor's actual rival. Subtract the change from $`r`$ to $`r^*`$, subject to the same bound. Both affine scores now differ from the corresponding ordinary scores by at most $`4\epsilon`$ even with the new competitor. Taking a maximum preserves this error bound. Add the last ordinary error to finish.

Any convex average of such changes has the same bound when the resulting price is attainable in the interior. For signed coefficients $`w_i`$ and the corresponding adjustment the bound becomes $`(3+2\sum_i |w_i|)\epsilon`$. This explains why averaging two opposite physical changes with equal economic effect is a useful test. It does not assert that arbitrary fully connected networks have an additive cut or one final comparison.

## 269 · A perfectly competent evaluator with several comparisons

Consider instead one offer file $`h(x)`$, with affine readings $`A(h)`$ and $`p(h)\in\mathbb R^k`$. Write $`A_x,p_x`$ for short. The network quotes
```math
            F(x,y)=\tfrac12(A_x+A_y+\|p_x-p_y\|_1).
```
This includes a sum of coordinatewise maxima of two scored offers when $`A=\sum_j p_j`$. It also allows a separate affine contribution. It is a small ReLU calculation. Assume every price in the interval occurs.

Perfect pricing of all ordinary pairs forces $`A_x=v(x)`$ by identical offers, and
```math
                    \|p_x-p_y\|_1=|v(x)-v(y)|.
```
Equal prices thus give equal compared vectors even if the underlying facts are different. Write this vector as $`p(t)`$ at price $`t`$. For any ordered triple of prices, equality in the triangle inequality holds coordinate by coordinate. After fixed coordinate sign flips and translation, every coordinate is nondecreasing and their sum at price $`t`$ is $`t`$. Conversely any such division of the price works. A comparison can have one channel for the first fifty cents and another for everything beyond it. Nothing in the ordinary price task tells the learner to treat a ten-cent increment the same way across these ranges.

## 270 · Measuring the difference in cents

Take two increases by $`d>0`$, over price intervals $`[s,s+d]`$ and $`[t,t+d]`$. Normalize the two nonnegative vectors of increases by $`d`$. They are probability vectors $`P`$ and $`Q`$ describing which comparisons carry the increment. Transplant the first change onto the offer worth $`t`$, with competitor worth **$`t+d`$**, an economic tie after the transfer. The excess quote is exactly
```math
      \tfrac12\|p(s+d)-p(s)-p(t+d)+p(t)\|_1
          = d\,\mathrm{TV}(P,Q).
```
This follows by substituting in the actual head. Against any competitor, the triangle inequality gives a quote at least as large as the correct maximum, since the sum of the oriented differences is the signed price difference. At a tie, the entire discrepancy is visible. With the two fifty-cent channels, move an increase from .1 to .2 into an offer worth .7 facing .8. The quote is .9, with no ordinary pricing error at all. An agent charged .85 pays when it should decline. A different untransferred circuit could respond differently to the same off-domain edit. The monetary interpretation assumes that this edited file is used to bid.

**Thus interchangeable increases at all ties are equivalent to an affine compared vector $`p(t)=p(0)+t b`$ with $`\|b\|_1=1`$.** Equal-length increments must coincide, so integer subdivisions of the unit interval agree and hence all rational prices lie on this line. The distance identity gives continuity. Conversely the affine vector works against every competitor. This concerns the components consulted in the comparison. Other hidden coordinates can still carry extra facts.

## 271 · A stability test with imperfect prices

Allow uniform ordinary error $`\epsilon`$ and suppose every such tie intervention overshoots by at most $`\eta\ge0`$. Offers realizing a given price can differ. Choose any endpoints and let $`\ell(t)=(1-t)p_0+t p_1`$ interpolate their vectors. Then
```math
          \sup_x\|p_x-\ell(v(x))\|_1\le 2\eta+4\epsilon .
```
**Proof.** Ordinary prices give $`|A_x-v(x)|\le\epsilon`$ and distance error at most $`4\epsilon`$, so the supremum $`M`$ is finite and endpoint duplicates have error at most $`4\epsilon`$. In a tie intervention the four terms from $`A`$ contribute at most $`2\epsilon`$ error. Half the norm of the increment difference is consequently at most $`\eta+2\epsilon`$. In particular take two adjacent equal intervals with their common endpoint represented by the very same offer. The midpoint's vector differs from the average endpoint vector by at most $`\eta+2\epsilon`$. For price $`t\le1/2`$ use endpoints 0 and $`2t`$, for $`t\ge1/2`$ use $`2t-1`$ and 1. One endpoint has zero error and the other at most $`M`$, so $`M\le\max(4\epsilon,\eta+2\epsilon+M/2)`$ as claimed.

Conversely if the sup distance from this line is at most $`\rho`$, a single transfer to any feasible adjusted price has error at most $`4\epsilon+2\rho`$. The scalar readings contribute at most $`2\epsilon`$. The four line approximations cost at most $`2\rho`$ in the half-norm. The direction has norm within $`4\epsilon`$ of one and the final price difference is at most one, costing another $`2\epsilon`$. This gives a quantitative distinction between an evaluator good on its original questions and one whose price increments can safely be added elsewhere.

## 272 · How many checks, at which prices?

On a regular grid with $`m`$ increments, test every elementary increment against the first one using the tie construction. With exact ordinary pricing, if worst excess is $`\eta`$, every step vector is within $`2\eta`$ of the reference. At grid index $`k`$ the deviation from the straight line is bounded by
```math
           4\eta\,k(m-k)/m .
```
Indeed the deviation is $`k(m-k)/m`$ times the difference of the mean increments on either side. Each mean lies within $`2\eta`$ of the reference. Exact testing on the edges of any connected graph of elementary increments suffices, with error accumulating along paths. If the graph is disconnected two channels can carry increments in different components while passing every edge comparison. This is a necessity for these pairwise elementary tests. Longer transfers and more economical multiscale checks can carry more information at fixed precision.

## 273 · What role can facts still play?

A seller with the underlying facts and a model of what each choice pays can calculate these increments explicitly. The functional question is whether a change can be **taken from the actual deliberation** and reused without this model. A raw change can raise or lower a site's worth depending on which action will become available. A change in the final quote can vanish completely for a losing donor. The tie test separates these from a shared scale for use in another situation. It also explains why the mere existence of an accurate scalar value network leaves an important question open. The test demands much more than reading a winning price.
