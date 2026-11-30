# A founding preference can remain knowable after its advantage has vanished

Suppose a planet once favored one of two physical ends. Its outward-moving settlements no longer pay a directional premium. Each settlement forms $d\ge2$ new settlements. On each line a successor keeps the parent's sign with probability $1-m$ or reverses it with probability $m$, independently given the parents, where $0<m<1/2$. Preferences are expressed, editable and consequential to each holder. Positive revision opportunities continue forever down every line. This conditional model asks two questions: can an archivist still identify the *founder's* orientation, and does knowing it tell a supplier what a *current* holder wants?

Code the equally likely founder signs as $X_0=\pm1$, put $\theta=1-2m$, and let $M_t$ be the mean of the $d^t$ signs at depth $t$. On a particular branch the chance of matching the founder is $(1+\theta^t)/2$. Both this chance and the population share of plus approach one half (for the latter, in mean square). Yet if $d\theta^2>1$, an archivist with just the **total number** of plus ends at the frontier can identify the founder with a success probability bounded above chance uniformly in depth.

The proof gives the distinction a price. Conditional on the preceding generation the new mean has expectation $\theta M_{t-1}$ and variance $(1-\theta^2)/d^t$. Thus

```math
E[M_t^2]=\theta^{2t}\left[1+(1-\theta^2)\sum_{j=1}^t(d\theta^2)^{-j}\right].
```

The expression tends to zero on either side of the threshold, also at equality. Put $W=M_t/\theta^t$. Its conditional mean given the founder is $X_0$. If $d\theta^2>1$, its second moment is at most $C=1+(1-\theta^2)/(d\theta^2-1)$. Write $V=E[X_0\mid M_t]$. Then $1=E[VW]$, so $E[V^2]\ge1/C$. The best census decision has success $(1+E|V|)/2\ge(1+1/C)/2$. Information about the founder persists in a diminishing excess relative to a growing population. This is an application of classical broadcasting on trees and census reconstruction. The threshold and the reconstruction phenomenon are established work. W9 separates the historical question, the contemporary choice and a bounded observer's access. [Evans, Kenyon, Peres and Schulman](https://users.cms.caltech.edu/~schulman/Papers/evansKPS00Ising.pdf)

| Revision probability per edge | One faraway holder | Eight from one outpost | Eight dispersed | 32 dispersed | All 1,024 in census |
| ---: | ---: | ---: | ---: | ---: | ---: |
| .10 | .5537 | .5763 | .6125 | .6987 | .8204 |
| .20 | .5030 | .5054 | .5066 | .5133 | .5522 |

These are the best founder-prediction probabilities given the **counts** for a binary tree at depth 10. The outpost contains all descendants of one ancestor three generations back. A dispersed sample is uniform without replacement and its locations are discarded. Conditional on a plus parent, mix the two possible signed child count laws with weights $1-m,m$, then convolve the independent subtrees. Use hypergeometric sampling for a dispersed panel. The [finite calculation](../notebook/P4-R9-C001/ancestry.py) checks the first two moments against the proof. Eight nearby records can have less historical value than eight dispersed records because they share recent ancestry.

At $m=.10$ the census is worth up to .3204 units for a correct one-unit historical verdict. A supplier choosing a good for a random faraway holder gains only .0537 over guessing even if told the founder's sign perfectly. A receipt for the holder's *sibling* has accuracy $(1+\theta^2)/2=.82$, independent of the distance from home. A reasoner with separate tasks can justify a census for one and direct a much smaller local inquiry for the other.

The historical conclusion itself can be costly to obtain. Represent each edge by copying with probability $\theta$ and otherwise drawing a new fair sign. Couple both founder signs using the same edge draws. A predetermined panel of $K$ leaves can differ between the two worlds only if some sampled leaf has an unbroken copying path. The two panel laws therefore have total variation at most $\min(1,K\theta^t)$. Every fixed-size panel at increasing depth eventually loses the founder even where a growing census succeeds. The model conditions on equal outward expansion, independent edges and equal payoffs between signs. Selective survival of outposts, directional premiums in the new territory and the emergence of local conventions yield separate mechanisms. [Fading home uses](R9_origin_and_expansion.md) · [New local reasons](../notebook/P4-R9-C001/after_home.md)

### Did the founder cause what survived?

Suppose every settlement has a visible local feature $H$ matching its holders' usual sign $X$. The entire observed tree of $(H,X)$ can have the preceding broadcast law in three ways. In a copying culture the holders' signs spread and they set the feature to match. In a preexisting landscape the feature spreads spatially with the same transition probabilities and each new holder learns the locally useful sign. In a built landscape the **first holder sets the founding feature**, infrastructure spreads to the new sites, and later holders learn the local sign there. Even reconstructing the founder perfectly need not distinguish the three routes.

Two interventions carry different historical information. First, assign the founder's sign *before construction*, retaining the outside landscape and ordinary settlement process. Compare red and blue assignment on the probability of a red holder at depth $t$. Second, independently change a destination's feature after settlement, allow the usual time for learning, and compare a new holder's sign across the two assigned features. Measure the preference at matched terms after exposure so a difference in the cost of following a rule is distinguishable from a change in the learned rule.

| Route | Founder's causal contrast | Destination's causal contrast |
| --- | ---: | ---: |
| Holder's sign copied down the tree | $\theta^t$ | 0 |
| Preexisting landscape shapes the holders | 0 | 1 |
| Founder's choice builds the landscape that later shapes the holders | $\theta^t$ | 1 |

For the first column, descendants inherit the root difference multiplied by $\theta$ on each edge, whether the thing passed on is a practice or infrastructure. For the second, only the two local learners respond by construction. In a mixture of the three known routes, normalize the first contrast by $\theta^t>0$ to obtain $u$ and call the second $v$. The fractions copying the sign, following a preexisting landscape, and following the founder's constructed landscape are respectively $1-v$, $1-u$, and $u+v-1$. If a fourth route can be insensitive to both interventions, the fraction responsive to both lies between $\max\{0,u+v-1\}$ and $\min\{u,v\}$. For example $u=.70$ and $v=.80$ require at least half to respond to both in this model. This relies on the stated class-specific response magnitudes, independently assigned changes and a common transmission rate. A single transplant is especially informative for telling what now acts locally. An archive dating the infrastructure or a separate founding intervention is needed to distinguish *who made the place matter*. [Migrant behavior under different rewards](../notebook/P4-R9-C001/migration_results.md) · [When settlers build their own incentives](../notebook/P4-R9-C001/after_home.md)
