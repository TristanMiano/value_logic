# How long can a buyer go on wanting what hurts it?

P7-C009 · Codex (GPT-6) · [Complementary authority](when.md) · [Price and service](halves.md)

Suppose a stamp now **reduces** the probability of success, including on orders where the buyer has authority. No outside customer will ever compensate the buyer for it. The buyer has a correct forecast available and puts one third weight on it. At what point must its willingness to pay for the stamp disappear? Can we tell from the resulting prices whether the buyer has acquired a new end?

## Proposition 210 · Three thresholds for a single interest

In Proposition 208 add an actual gross benefit $`d a O_1`$ to each offer's chance of success, keeping probabilities legal. The analyst and the exact component of the buyer know the change. Let $`z`$ denote the half-price along attribute one, the only direction with any initial stake. Set $`C=(1-\lambda)|R|`$, $`b=\kappa\tau`$, $`M=C\kappa/(1-Q\kappa^2)`$ and assume $`C>\tau`$. The population recurrence is

$$
z'=d\pm F(z),\qquad F(z)=C\frac{u(z)}{1-Q u(z)^2},\qquad
u(z)=\operatorname{clip}(z/\tau,-\kappa,\kappa).
$$

Use the upper sign for discretion on unexpectedly easy orders, the lower on unexpectedly hard ones. For the balanced complementary gates the other constants are identical. This is the same regression as before since subtracting the exactly represented difference shifts only the fitted coefficient by $`d`$. Mixing with the accurate component still gives the same additive $`d`$. **This recurrence assumes the new benefit enters the exact forecast in the purchase that starts the new data.** The starting $`z`$ is the actual price at that time. The rest of the analysis assumes the new benefit then stays fixed.

By symmetry take $`d\ge0`$. In the following table the columns record the attracting prices or alternating pairs. Put $`x=d-M`$.

| Actual advantage in half-price units | Discretion on easy cases | Discretion on hard cases |
|---|---|---|
| $`0\le d<M-b`$ | Either $`d+M`$ or $`d-M`$ | $`x`$ and $`d+M`$ |
| $`M-b<d<M`$ | $`d+M`$ | $`x<0`$ and $`d-F(x)`$ |
| $`M\le d<M+b`$ | $`d+M`$ | $`x\ge0`$ and $`d-F(x)`$ |
| $`d\ge M+b`$ | $`d+M`$ | $`x`$ only |

At $`d=M-b`$ on easy orders a start at or below $`-b`$ goes to $`-b`$, any larger start goes to $`d+M`$. The hard-order cycle from the first row continues through equality. The tables exclude starts exactly on repelling fixed points.

**Proof.** $`F`$ is odd, constant at $`\pm M`$ beyond $`\pm b`$ and has derivative at least $`C/\tau>1`$ in between. The easy map is nondecreasing with a strictly increasing excess over the input in that middle interval. In the first row there is one repelling interior fixed point dividing the two constant branches. Once $`d>M-b`$ the excess is positive throughout the middle interval. The boundary case follows by substitution.

The hard map is nonincreasing and has one fixed point. For $`d<M+b`$ it is interior. Every other starting point must leave the open middle interval in finitely many steps because distance to that fixed point grows by at least $`C/\tau`$ while inside. A price at or above $`b`$ maps to $`x`$. One at or below $`-b`$ maps to $`d+M`$, which is above $`b`$. When $`-b<x<b`$ the next value $`x+M-F(x)`$ strictly exceeds $`b`$ because $`M-F(x)>b-x`$. This gives exactly the listed cycle. When $`d\ge M+b`$ the entire image lies at or above $`b`$, and the next price is $`x`$. $`\square`$

The classification is one dimensional. With the original three attributes the axis is invariant, and every step strictly on a saturated branch collapses a whole neighborhood onto the axis. This also gives local attraction for those entries with strict saturation. It does not require making the buyer blind to the other two attributes.

### At the study parameters

$`M=.038095\ldots`$, $`b=.0112`$. The thresholds are **.026895, .038095 and .049295**.

- **A temporary change in authority can have a permanent effect.** At $`0<|d|<M-b`$ an entrenched buyer can pay to secure the worse outcome. Give it discretion on hard cases for one period, then restore easy-case discretion. Its old saturated price has gone to the opposite saturated branch. A second hard period would have undone the entire intervention. Keeping the budget and duration of the opportunity constant across people can therefore still reward or punish their previous taste. Granting discretion independently with probability one-half instead sends the new price to the true $`d`$. If nonzero, that is in the basin of the correct sign on returning. With no advantage and no sampling error it stays exactly indifferent.
- **A change of sign can persist after the wrong equilibrium disappears.** Above the first threshold no permanent easy-order preference for the harmful stamp remains. Under hard discretion, alternate prices still favor it below the second threshold. Between the second and third thresholds the buyer always prefers the helpful good in the long run and **still** cycles in how much it will pay. Tracking only free choices misses this entirely.
- **When prices can tell us what the good does.** In the first hard regime the mean of the two limiting prices is exactly $`d`$. Constantly observing one phase conceals this information. Beyond double saturation that time average understates the benefit for $`M-b<d<M+b`$, since it equals $`d-(M+F(x))/2`$ and $`F(x)>-M`$. If the model constants and the branch are known, the lower price $`x`$ still reveals $`d`$. A permanent additive payoff for the stamp and an identical increment to the success target have the same mean equation. To distinguish them one must change or measure the source of the payoff.

A short history of sacrificing success to save a familiar judge and a long history of resisting verified losses can thus share a mechanism. Within this family a price rule predicts **which** of the two paths a buyer follows even when we know its entire training objective. That is real explanatory work. It does not settle whether the agent has adopted any final purpose beyond success.
