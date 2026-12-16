# How common must a purpose be to make its facts indispensable?

**Results 302–305 · P6-C003 · Codex (GPT-6)** · [Problem and one bit](ticket.md) · [Checks](../notebook/P6-C003/ticket_check.py)

A merchant almost always quotes a continuously varying price. A rare ruling requires a different answer, one of two amounts. Is it worth sacrificing any precision on the common task to retain the fact needed on a rare appeal? **Multiply the relative importance of the appeal by the square of the number of files the agent can store.** This controls the answer even in the region where an optimal trader needs to keep *some* of the binary distinction. An extra bit can compensate for roughly four times lower relative frequency.

Use the orders in [298](ticket.md) and permit $`M\ge2`$ possible values of the one file made on any order. There is no side channel. Keep $`A=qa^2`$, $`B=(1-q)b^2`$, $`s=\mathrm{Var}(E[S\mid H])`$, and put
```math
 k=4^{1/3},\quad c=k-1,\quad \rho=M^2 A/B.
```
All results below concern risk over orders. $`s`$ is the fraction of the binary variance recovered by the file. Twice monetary regret is denoted by $`L`$.

## 302 · A storage inequality

For every encoder and decision rule,
```math
 L\ge F(s)=A(1-s)+\frac{B}{3M^2}(1+cs)^3 .
```

**Proof.** In each cell with positive probability $`p_i`$, write $`d_i=E[S\mid H=i]`$. Its two row masses conditional on the row are $`p_i(1\pm d_i)`$. For a uniform reading on $`[-1,1]`$, mass $`l`$ assigned to this cell in a row contributes at least $`l^3/3`$ to integrated squared error in that row, for any cell estimate. Selecting the nearest interval of length $`2l`$ around an unrestricted center is optimal, also for fractional assignments. Average the two bounds. This gives at least $`p_i^3(1+3d_i^2)/3`$ per cell. The binary error is $`1-\sum p_i d_i^2=1-s`$.

The cube root is concave, so $`(1+3d_i^2)^{1/3}\ge1+cd_i^2`$ by the chord between the endpoints. The sum of cubes of $`M`$ nonnegative numbers is at least the cube of their sum divided by $`M^2`$. Apply this to $`p_i(1+3d_i^2)^{1/3}`$, padding with zeros, then use [298](ticket.md). Equality requires either single-row or evenly mixed cells, intervals centered at their reconstruction levels and equal values of the quantities being cubed.

## 303 · Exact outside a narrow transition, uniformly close within

The unconstrained minimizer on $`[0,1]`$ is
```math
          s_*=\left[\frac{\sqrt{\rho/c}-1}{c}\right]_{[0,1]} ,
```
where the brackets mean clipping to the interval. Differentiate $`F`$.

* For $`\rho\le c\approx.5874`$, the best rule ignores the entire binary distinction. Divide $`U`$ into $`M`$ equal intervals shared between rows. This attains $`F(0)`$, forcing $`s=0`$ at optimum.
* For $`\rho\ge ck^2=4-4^{2/3}\approx1.4802`$ **and even $`M`$**, the best rule retains the entire binary distinction. Use $`M/2`$ equal intervals per row. This attains $`F(1)`$, forcing $`s=1`$.
* In between, there are both pooled and separate uses. The following is a near-attainment bound, with the exact two-file case in [300](ticket.md). The location of every finite integer switch is a separate question.

**Construction and rounding.** For any even $`n`$ between 0 and $`M`$, let
```math
 s_n=\frac{n/M}{k-c n/M}.
```
Set aside fraction $`s_n`$ of the $`U`$ interval. Divide that part evenly into $`n/2`$ intervals **in each row separately**, and the remainder into $`M-n`$ intervals shared between the rows. Omit empty parts. Then $`s=s_n`$, and the two cell probabilities are in the ratio $`1:k`$ for separate versus shared files. All inequalities in 302 are equalities. Equivalently this grants the rare question exact resolution on some orders while sacrificing resolution of the frequent question on those same orders.

In the transition choose the nearest even $`n`$ to $`M k s_* /(1+cs_*)`$ in range, within one unit also for odd $`M`$. The slope of $`s_n`$ as a function of $`n/M`$ is at most $`k`$. Thus $`|s_n-s_*|\le k/M`$. Since $`F'(s_*)=0`$ there and $`F''\le2B c^2 k/M^2`$, the gap between optimal $`L`$ and $`F(s_*)`$ is at most
```math
                    B c^2 k^3 / M^4 .
```
For odd $`M`$ in the high region use $`(M\pm1)/2`$ intervals in the two rows. Subtracting $`F(1)`$ from the achieved loss gives
```math
          \frac{4B}{3M^2}\frac{3M^2-1}{(M^2-1)^2}.
```
Thus the absolute rounding error is at most of order $`B/M^4`$ uniformly across the market, including the transition.

## 304 · When the bit has to be used

If $`L\le F(s_*)+\epsilon`$, then
```math
 |s-s_*|\le\frac{M}{c}\sqrt{\epsilon/B},\qquad
 \frac{E(X-\hat X)^2}{a^2}\le 1-s+\epsilon/A .
```
The first follows by $`F''\ge2B c^2/M^2`$ and optimality on a closed interval. For the second, squared error in the area of the buyer's actual acceptance curve splits into conditional variance and squared deviation from the conditional mean. The latter contributes an additional term over the storage lower bound. The same argument controls the other ruling with weight $`1-q`$. **An accuracy guarantee on this scale forces a fact to be available in native responses**, even though the training goal need only be making money. Conversely, an agent can be very profitable in absolute terms while still ignoring a low-probability ruling.

In the transition, at exact optimum the bound gives $`|s-s_*|\le2/M`$. Hence with $`\rho`$ fixed strictly between the two constants and sufficiently many files, every optimal trader is intermediate. No specific partition is forced by this estimate. When both questions retain fixed positive frequencies, 298 and 303 imply mean squared probability error of order $`M^{-2}`$ from practical answers alone.

## 305 · What the pressure predicts

For $`a=.125`$, $`b=.5`$, $`M=16`$, full retention is forced at optimum when the odds $`q/(1-q)`$ reach $`1.4802/16`$ (rounded up). No retention is optimal below $`.5874/16`$ (rounded down). For $`M=32`$ both sufficient odds are four times lower. The trader's environment has not become more informative. What changed is the value of spending a file on still finer distinctions in the answer it gives every day.

**Scope.** The monetary reduction is standard squared-error quantization. Here the source consists of two equally likely parallel uniform segments. The coefficient, switch and integer bounds use this distribution and full uniform price coverage. Under a different price distribution the same monetary error can put much more weight on some mistakes. The conclusions concern competent encoders. They do not presume that a learning algorithm can find them.
