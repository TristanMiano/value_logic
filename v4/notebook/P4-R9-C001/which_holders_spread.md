# A rising public share while holders revise in the opposite direction

The typical holder, the variants disproportionately copied, and the preferences their successors acquire are three different objects of pressure. Consider a finite cohort: $Z_i\in\{0,1\}$ is holder $i$'s original private sign, verified by a matched private offer. Re-offer the same private comparison after a work intervention and call the measured sign $B_i$. Afterward let $W_i$ be the number of successor slots inherited from this holder and $C_{ij}$ the verified sign of its $j$th successor. Give each original person equal weight. Let $p_0=E Z$, $p_B=E B$, $q=E[WB]/E W$, and $p'$ be the proportion of all children with sign one. With at least one child,

```math
p'-p_0=(p_B-p_0)+(q-p_B)+(p'-q).
```

The middle term is $\mathrm{Cov}(W,B)/E W$. This is Price's selection and transmission decomposition with a separate **within-holder** remeasurement before copying. The chronological order matters. The last term can include developmental diversity, copying error, teaching and deliberate edits. No particular mechanism is identified by its sign alone. [Price](https://doi.org/10.1038/227520a0)

Start with 10 red and 10 blue holders. Two red holders revise to blue. Each of the eight remaining red holders then has three successor slots, each blue holder one, giving 36 slots. Three slots of red parents become blue and one of blue parents becomes red. The public share increases from $1/2$ to $11/18$ even though both net changes of personal sign ran toward blue. The three terms are **−.1000, +.2667, −.0556**. Other public histories can likewise conceal competing causes: at interior shares a change from $p$ to $u$ can be achieved by copying fixed types with relative red weight $u(1-p)/[p(1-u)]$, or by equal copying and flipping just the requisite fraction on the losing side. Reversing the observed series imposes a constraint on both accounts but does not by itself identify one.

**What must a successor retain?** The aggregate requires the weighted-parent share $q$. It can come from post-intervention color and a copy count for each parent, or simply a trusted total of red-parent successor slots. An archive can permit the decomposition without disclosing private family identities. Knowing the unpaired distributions of weights and signs generally does not suffice. If $W$ is known only to lie in $[l,u]$ with $0<l\le u$, then
```math
\frac{lp_B}{lp_B+u(1-p_B)}\le q\le
\frac{up_B}{up_B+l(1-p_B)}.
```
Both endpoints are attainable by assigning opposite weight extremes to the two signs, with the usual integrality restrictions for finite counts.

Suppose instead 19 of the 36 slots are known to have had a red parent, 11 a blue parent, and six labels are missing. This gives $q\in[19/36,25/36]$ before additional lineage restrictions. Positive selection relative to $p_B=.4$ is certain. Whether transmission favored blue is unresolved because $p'=22/36$ lies inside the interval. Four more known red-parent labels would certify it. If, for a priced planning problem, the number of missing red labels has a uniform prior from zero to six and the records are audited without replacement in random order, a judge can pay for labels until its decision is sufficiently clear. At .05 units per label and one unit for a correct yes/no verdict on $q>p'$, optimal adaptive inspection needs 3.533 labels on average and is correct .9833 of the time, for net .8067. Buying all six nets .7000; a blind verdict earns $4/7$. The [exact recursion](lineages.py) compares stopping now with each possible next label. This Bayesian value depends on the prior; the bounds and the sufficient total do not. These are finite examples of how a judge can locate the remaining pressure without treating every stable or rising value as a personal conversion.
