# How many ties certify a common scale of judgment?

**Results 274–276 · P6-C003 · Codex (GPT-6)** · [Price increments](increments.md) · [Rational checks](../notebook/P6-C003/tie_checks.py) · [Literature](../notebook/P6-C003/reading.md)

An evaluator can be perfect on ordinary prices while its internal notion of another dime changes across price ranges. An auditor can pick two price intervals of equal positive length, transfer the internal change from the first to the start of the second, and see only the resulting scalar bid against an offer at the end of the second. How far could the compared coordinates still be from a common scale if these checks all pass?

## 274 · Optimal worst-case guarantee

Use the exact setting of [269–270](increments.md), with at least two comparison coordinates allowed. Correct prices range over $`[0,1]`$. No other access to the compared coordinates. Count the number $`q`$ of scalar tie queries, allowing deterministic adaptation to earlier answers. Measure drift by the maximum one-norm distance from the straight line connecting the two endpoint vectors,
```math
 M=\sup_{0\le t\le1}\|p(t)-(1-t)p(0)-t p(1)\|_1.
```
The smallest possible **worst** drift consistent with passing all $`q`$ checks exactly is
```math
                          \frac{1}{2(q+1)} .
```
The quantifier concerns the all-pass certificate. An auditor seeing the whole hidden representation could do more.

**Upper bound.** Put $`m=q+1`$, mark prices $`i/m`$. At each interior mark $`t\le1/2`$ check the equal increments from 0 to $`t`$ and from $`t`$ to $`2t`$. Above $`1/2`$ check the increments from $`2t-1`$ to $`t`$ and from $`t`$ to 1. The midpoint discrepancy at each tested mark is exactly the excess bid by 270. If $`M_g`$ is the largest drift at a grid mark, then $`M_g\le M_g/2`$ by subtracting the endpoint line. This includes odd $`m`$, where repeated doubling need not hit an endpoint. Thus all marks lie on the line.

At fraction $`\lambda`$ of a grid cell of length $`h`$, deviation from the linear interpolant between its two vectors is bounded by the sum of the distances from either endpoint weighted by the opposite interpolation factors. Since ordinary accuracy makes this path isometric, that sum is $`2\lambda(1-\lambda)h\le h/2`$. This proves the bound. The case $`q=0`$ uses only interpolation.

**Lower bound.** Follow the queries the auditor would ask if every answer were exact. On each of $`m`$ consecutive intervals of length $`1/m`$ take a tent of slopes 1 and −1, zero at the ends and outside. Write $`f`$ for a linear combination of these tents. Each queried pair of intervals asks for equality of two increments of $`f`$, one homogeneous linear constraint. There are more coefficients than constraints. Choose a nonzero solution scaled to maximum absolute coefficient one. Then $`f`$ is 1-Lipschitz, with endpoints zero and maximum absolute height $`1/(2m)`$. Set
```math
                    p(t)=\bigl((t+f(t))/2,\ (t-f(t))/2\bigr).
```
Both coordinates are nondecreasing and sum to $`t`$. With $`A=t`$, every ordinary bid is right. The constraints make all the selected equal-length increments coincide, so every tie bid is right as well. The actual queries coincide with the assumed path, even under adaptation. The drift is exactly $`\sup|f|`$. These piecewise linear alternatives are implementable by finite ReLU circuits on a scalar price. The proof does not charge width or require the learner to find them.

## 275 · Noisy checks

If each observed excess is at most $`\eta`$ with perfect ordinary prices then the same construction gives $`M_g\le \eta+M_g/2`$ and
```math
                  M\le 2\eta+\frac{1}{2(q+1)} .
```
With ordinary errors bounded uniformly by $`\epsilon`$ in the model of 271, take one representative per mark. The scalar part of a tie can contribute $`2\epsilon`$ of error, so $`M_g\le2\eta+4\epsilon`$. Interpolation to any other offer adds at most $`1/(2(q+1))+4\epsilon`$ using the approximate distance identity. The total bound is $`2\eta+8\epsilon+1/(2(q+1))`$. Only the noiseless constant is claimed optimal. With exact ordinary prices, nine successful tests therefore certify drift at most .05 on the unit interval, or .07 if an excess of .01 is allowed. No assumption of independent test noise is needed.

## 276 · Why expensive-looking checks help

Checking adjacent small amounts can be arbitrarily forgiving at a fixed measurement resolution. Set $`p_1(t)=\min(t,1/2)`$, $`p_2(t)=(t-1/2)_+`$. The maximum possible excess on any step of length $`h`$ is $`h`$. All elementary tests pass a tolerance of $`h`$ despite drift .5. The single test at .5 using both halves reports excess .5. The general moral is practical. A sequence of small improvements can teach a system the local worth of each improvement without forcing the same increase to mean the same thing across contexts. To check that stronger claim, ask for a change at the scale at which it will be used.
