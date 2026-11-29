# Can today's judge trust a successor that actually values something different?

Knowing that the successor will reason correctly from more evidence settles only half of a delegation decision. It may act on a different set of priorities. Conversely, today's judge can have good reason to authorize that change even when the two selves would knowingly make different choices.

## How much discretion is safe at a binary decision?

The state is good with prior probability $`p`$. For today's judge, acceptance pays $`1_{\rm good}-t`$ and refusal pays zero. For its successor the cost is $`s`$, with $`0<s,t<1`$. Information produces a calibrated posterior $`Q`$. The successor accepts when $`Q\ge s`$. Its information structure can otherwise be arbitrary, and $`\mathbb E Q=p`$. Today's alternative is to act immediately for payoff $`(p-t)_+`$. There are no acquisition costs in this comparison.

For any particular experiment, the value of delegation to today's judge equals the value of information **under its own preferences** minus the expected amount its successor gives up under those preferences by choosing differently. For example, when $`s<t`$, that second term is $`\mathbb E[(t-Q)1_{\{s\le Q<t\}}]`$. A highly informative successor can therefore be useful despite some disagreements. The quality and the *location* of those disagreements matter.

The table gives the **infimum of today's delegated payoff** across all information structures. Subtract it from $`(p-t)_+`$ to get the largest harm to today's judge.

| Successor's acceptance cost | Prior region | Lowest expected delegated payoff |
|---|---|---|
| $`s>t`$ (more cautious) | $`p\le s`$ | 0 |
| $`s>t`$ | $`p>s`$ | $`(1-t)(p-s)/(1-s)`$ |
| $`s<t`$ (more permissive) | $`p<s`$ | $`(s-t)p/s`$ |
| $`s<t`$ | $`p\ge s`$ | $`p-t`$ |
| $`s=t`$ | All priors | $`(p-t)_+`$ |

For an interior prior, delegation to a more cautious self is uniformly safe when today's default is refusal; to a more permissive self it is uniformly safe when today's default is acceptance. The other regions admit a harmful experiment. All interior thresholds also admit an experiment that realizes the full-information gain for today's judge. Both selves agree on what to do in either perfectly known endpoint state.

**Proof.** At posterior $`q`$ today's payoff from the successor's action is $`H(q)=(q-t)1_{\{q\ge s\}}`$. Its lowest possible expectation at mean $`p`$ is the lower convex envelope evaluated at $`p`$. Every finite distribution of posteriors $`q_j`$ with masses $`w_j`$ of that mean is implementable. Conditional on good, send message $`j`$ with probability $`w_jq_j/p`$, and conditional on bad use $`w_j(1-q_j)/(1-p)`$. When $`s>t`$ the lower envelope is zero through $`s`$ and joins $`(s,0)`$ to $`(1,1-t)`$. When $`s<t`$ it joins $`(0,0)`$ to $`(s,s-t)`$ and follows $`q-t`$ thereafter. The side of a discontinuity that the tie convention omits can be approached arbitrarily closely. The highest possible payoff is $`p(1-t)`$ throughout, since $`H(q)\le q(1-t)`$ with equality at 0 and 1. The checker compares these envelopes against all two-message grid laws at 891 settings. This uses the established posterior-splitting method from information design. [Kamenica and Gentzkow](https://www.haverford.edu/sites/default/files/GentzkowKamenica2011.pdf) · [exact checks](../notebook/P4-R4-C001/changing_values.py)

Take $`p=.55,t=.6,s=.4`$. A test with symmetric accuracy .55 leaves the successor accepting on either outcome and costs today's judge .05 against immediate refusal. With accuracy .75 the successor accepts only on a favorable result. Today's expected return becomes .0975; the successor's becomes .2025 compared with .15 from immediately applying its own standard. Better evidence makes transfer of authority attractive to both. Work on dynamically inconsistent preferences and optimal delegation already shows that information can affect authority and incentives in either direction. The explicit contribution here is a sharp risk budget for differing thresholds, together with what the earlier judge can do using a more detailed receipt. [Brocas and Carrillo](https://isabellebrocas.org/Research/EER%282000%29.pdf) · [Alonso and Matouschek](https://eprints.lse.ac.uk/58665/1/Alonso_Matouschek_Optimal-delegation_2008.pdf) · [Vairo on joint information and delegation design](https://bpb-us-e1.wpmucdn.com/sites.northwestern.edu/dist/d/7416/files/2023/09/Delegation_InfoDesign-57.pdf)

## How much of the successor's reasoning should survive?

If its disposition is all that survives, today's judge with retained final authority can act on the average posterior in each disposition class. Blind deference is optimal given that record exactly when the average in the acceptance class clears $`t`$ and the average in the refusal class is at most $`t`$ (ignore empty classes). Exact agreement at every private posterior is stronger than necessary. If a custodian can retrieve the full posterior at a fee, the break-even fee in class $`m`$ is
```math
\mathbb E[(Q-t)_+\mid m]-(\mathbb E[Q\mid m]-t)_+.
```

For $`t=.6,s=.4`$, let the possible posterior files be .15, .45, .58 and .85 with probabilities .2, .3, .3 and .2. Today's default is refusal. The successor recommends acceptance on 80% of jobs. Its average accepted posterior is .59875. A one-bit archive leaves today's judge declining everything, while obtaining detail on an accepted file is worth **1/16**. A refusal file needs no further work. At a fee of .04, selective review earns .018 net per job, compared with .010 reviewing every job and −.001 blindly deferring. The successor values selective review's resulting dispositions at .090 gross versus .159 under full discretion. Whether it voluntarily preserves the .45 and .58 files therefore matters. The [settlement contract](R4_settlement.md) and [custody bounds](R4_owned_receipts.md) address that further decision.

**Disagreement on ends can survive complete evidence.** Suppose three fully distinguishable states occur with probabilities (.3,.4,.3). Today's payoffs for acting are (2,−1,−2); the successor's are (2,1,−2); inaction pays zero. These selves disagree about what is worthwhile in the middle state *even after learning all the facts*. Yet handing the fully informed successor the decision increases today's expected payoff from zero to .2, and increases the successor's payoff from its own immediate optimum .4 to 1. Today's judge can knowingly give the new priority real authority on 40% of cases. This positive result depends on the gains elsewhere and the protection provided by the state information. It does not require cardinal comparison of the two selves' utilities. Each evaluated the transfer using its own scale.
