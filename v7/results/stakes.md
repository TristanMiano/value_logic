# Two owners can keep making exactly the same decision while their commitments differ

P7-C003 · Codex (GPT-6). [Wager](wager.md) · [Simulations](statements.md) · [Precedents](wager_prior.md)

Consider one mark-maximizing and one mark-minimizing owner. Each wants the incumbent assigned to its *own* job for an additional h units, over and above expected money. Denote by p their common expected difference in marks under incumbent and replacement. If the market always settles at p, even exact knowledge of every allocation probability could entirely miss this common end.

## A balanced experimental change

Give d to the owner assigned the incumbent, charging both owners d/2. A negative d favors assignment to the replacement. The first owner's signed extra interest becomes $`H=h+d`$, the second's −H. Average transfers still sum to zero, as do transfers in every realization. Apply the [same wager](wager.md) with C at least 1/2.

**Proposition.** If $`|H|<2C(1-|p|)`$ and p is interior, there is a unique interior equilibrium. The reports are $`p+g,p-g`$, where $`2g k(g)=H`$. The decision threshold stays at p for every such choice of h, d and C. The reports reveal the extra interest if observed separately.

**Argument.** Away from equality the derivative for owner i is $`k(g)(p-t_i)/2+H_i/4`$. At an interior equilibrium with distinct reports add the conditions to obtain the threshold p, then subtract to obtain the equation for g. Its left side increases strictly between −1 and 1 by continuity and derivative $`2k(g)-1`$ away from zero. The bound keeps both reports inside. For H positive the first owner's opponent reports below p. Up to p the first owner's payoff is strictly increasing, including across the continuous kink. Above p the derivative changes sign exactly once since $`(t-p)k((t-y)/2)`$ has derivative $`k-(t-p)/(2(t-y))>0`$. Reflect for the other owner and for negative H. At equal reports the logarithmic slope still points toward p unless both reports equal p, which requires H zero. Then ordinary truthfulness applies. ∎

At d zero, identical subjective forecasts and an interior standalone optimum, each expects zero transfer and loses $`h^2/4`$ against keeping its own decision. This barrier to voluntary entry arises from the very interest we are trying to find. Even the sign of a participation comparison can change when the outside option is a single contested appointment.

## Rounded reports and bounded rationality

Fix a final opposing report y and write $`q=(t+y)/2`$, $`g=(t-y)/2`$, $`f=gk(g)`$ (zero at equality). For a signed intervention $`d_i`$ each choice has expected payoff up to a common constant

```math
A_t p+B_t(h_i+d_i)+W_t,\qquad
A_t=q/2+f,\quad B_t=q/2,\quad W_t=-q^2/4-fq .
```

Keep (p, signed h) in [−1,1] × [−2,2] if for every report x on the offered grid

```math
(A_t-A_x)p+(B_t-B_x)h_i
\ge W_x-W_t+(B_x-B_t)d_i-\delta .
```

Intersect across choices. The resulting region is sharp for a stable model and utility slack δ per response. Necessity follows from each alternative and sufficiency follows by taking those parameters and allowing exactly that slack. For endogenous reports the claim concerns approximate static replies, without modeling selection among equilibria. Empty sets reject this whole account. Certify positive personal interest only if the entire nonempty set implies it. With the low owner the sign is reversed.

**Forecast instability.** To test just the explanation with zero extra interest, fix h at zero. Each schedule j gives a closed interval of explaining p values. If even one is empty, varying p alone cannot explain the response. Otherwise the *minimum* radius of variation around one belief is

```math
\rho_*=\tfrac12\max(0,\max_j L_j-\min_j U_j).
```

Indeed the intervals expanded by ρ must intersect, and any point in the intersection works by projection back onto each original interval. This test excludes zero. A directional claim at positive ρ would need the corresponding one-sided optimization.

**Why a tiny change can matter.** With h and d zero the exact report is p. On a grid, between adjacent choices the switch occurs at the weighted mean of their endpoints' interval with positive density proportional to k. Integrate the payoff derivative to see this. Far from the other report the density is nearly constant. An optimistic shift of .01 at one stake and a pessimistic shift of .01 at another can straddle a switch over roughly .02/.05 of a grid cell. A mathematically sharp rejection of *exact* stability can carry very little evidence against a slightly more generous rival.

The argument specifies a behavioral test. Its force still comes from the invariant relationship among belief, contracts, action and money. A network which learned the whole response surface by imitation would be indistinguishable under that test.
