# A buyer's two judgments can act as a belief and its update rule

**Results 319–322 · P6-C003 · Codex (GPT-6)** · [Why repeat practice matters](extra_files.md) · [Experimental design](../notebook/P6-C003/dual_plan.md) · [Related work](../notebook/P6-C003/reading.md)

A bet can look attractive because a good delivery is likely, or because the terms are favorable. Suppose a merchant has learned to respond to inspections, changes of terms and two kinds of reversal. Do these acts of purchase contain a belief? How can an earlier decision serve as a premise for the next one?

## 319 · A practical algebra

A binary event currently has log base two odds $`b`$. Start at even odds. An inspection reports the true current state with probability $`2/3`$, independently given the state path. Thus positive and negative reports add $`e=\pm1`$ to $`b`$. A physical reversal F exchanges the two states, so the current log odds change sign. A signed commercial change $`j=\pm1`$ adds to a balance $`u`$, initially zero. A contract reversal R changes the sign of that balance. Crucially the commercial messages do not themselves change the odds. Administration of the interventions is external and does not select on the unknown truth. A decisive inspection reveals the current state without error.

For a market card $`k`$, accepting gives a dollar on a good outcome and costs $`2^{k-u}/(1+2^{k-u})`$ dollars. Declining pays zero. A risk-neutral merchant therefore accepts iff $`b+u>k`$. Its observed answers to **two practical questions**, the current reservation level and what it would be upon F, are
```math
       x=b+u,\qquad y=-b+u .
```
On an integer grid of levels $`-M,\ldots,M`$, offer the $`2M`$ intervening half-integer cards. The number accepted minus $`M`$ gives each level exactly. Then $`b=(x-y)/2`$ and $`u=(x+y)/2`$. Thus dollars are unnecessary as output targets. With a complete sweep of choices one can read both quantities in familiar units.

The same pair of judgments has a closed calculus. No explicit posterior node is required.

| Next action or evidence | New first answer | New second answer |
|---|---|---|
| Soft report $`e`$ | $`x+e`$ | $`y-e`$ |
| Change of terms $`j`$ | $`x+j`$ | $`y+j`$ |
| Physical reversal F | $`y`$ | $`x`$ |
| Contract reversal R | $`-y`$ | $`-x`$ |

Substitute in the two levels. The first row is Bayesian updating. A physical reversal complements the posterior while the financial reversal leaves it invariant. Both reverse the current decision at zero after their composition away from a tie. Equivalently, composing F and R in either order gives $`(-x,-y)`$. If both kinds of reversal instead always happen together, the single sum is sufficient for every finite continuation. A merchant with the opposite reward adjustment can use the same calculus after negating $`u`$. An event predictor can ignore the terms. Those are different obligations on the same underlying observations.

## 320 · From odds to certainty

Reserve two additional states for a decisive positive or negative report. Use $`M`$ strictly greater than the range of all uncertain levels of interest. Their pairs are $`(M,-M)`$ and $`(-M,M)`$ respectively. Further soft evidence, with positive probability under both possibilities, and finite commercial changes leave either state fixed. F exchanges them and R fixes them. Thus negation and persistence under irrelevant operations on *certain* premises coexist with graded belief updates. This is a Boolean fragment. It does not yet address arbitrary formulas. If evidence can be wrong or an unmodeled state change has positive probability, persistence at the endpoint needs reconsideration. With too narrow a range of prices, strong finite confidence can also give unanimous answers.

## 321 · How far apart do the answers have to be?

On uncertain histories with $`|b|+|u|\le L<M`$, the possible pairs are exactly those with $`|x|,|y|\le L`$ of matching parity. All arise within $`L`$ soft commands. Their count is $`N=2L^2+2L+1`$, by counting the integer diamond. To answer the current cards and the cards upon F on all these histories requires at least $`N`$ different deterministic files. Each distinct pair is separated by some card. Storing the pair suffices and supports the entire update table while in range. With joint reversals just $`2L+1`$ sums suffice and are necessary. Add two more files in each version if both sure outcomes are also required.

For two histories, the fractions of card answers on which optimal buyers differ now and after F are $`|\Delta x|/(2M)`$ and $`|\Delta y|/(2M)`$. Their maximum is $`(|\Delta b|+|\Delta u|)/(2M)`$, their mean is $`\max(|\Delta b|,|\Delta u|)/(2M)`$. Use the maximum and sum identities for the absolute values of a sum and a difference. This gives a geometry defined by the customer's own choices, independent of how internal coordinates are named. For an imperfect buyer with error fractions $`e_0,e_F`$, the count estimates give
```math
 \max(|\hat b-b|,|\hat u-u|)\le M(e_0+e_F),
 \qquad |\hat P-P|\le (\log 2)M(e_0+e_F)/4
```
on finite histories. A wrong reply changes a count by at most one. The last inequality uses the maximal derivative of the base two logistic. No monotonicity is assumed.

## 322 · What one answer alone can achieve

For a fixed known sum $`x`$ the possible $`b`$ run from $`(x-y_{\max})/2`$ to $`(x-y_{\min})/2`$ at the admissible extremes of $`y`$. The sharp worst absolute probability error of any estimate based only on that sum is half the gap of the two endpoint probabilities. Output their midpoint. No other output can do better on both. For example, with $`L=6`$, $`x=0`$, equally priced buyers can put probabilities $`1/9`$ and $`8/9`$ on delivery. A bare price can still be a complete reasoning state in a market where any intervention transforms the sum alone. Asking which earlier distinctions **might later have to be acted on separately** distinguishes these cases.
