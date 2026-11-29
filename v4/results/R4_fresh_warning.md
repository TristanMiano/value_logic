# The price of making an old judgment quick to repair

A successor can eventually reverse a well-earned verdict and still wait an entire institutional lifetime for the first correction. The [voluntarily funded one-word practice](R4_after_a_reversal.md) has this property after a surprise. A distinct possibility is a standing monitor charged with issuing a fresh notice. If a false notice is charged against a *lifetime* budget, and the only information about a real change comes from buying primary readings, the best uniform late repair delay has order **logarithmic in calendar age**. Achieving that order costs **order $`T/\log T`$ primary readings by age $`T`$** under a healthy incumbent. Both orders can be attained together. This is a warrant for a standing monitoring service with an identified beneficiary. The holder of one current decision has a different willingness to pay.

## Two limits faced by every monitor

The standing claim is initially correct. At an unannounced integer date $`j`$ the external standard may reverse permanently. Before the change, each bought sign supports a reversal with probability $`1-s`$; afterwards the probability is $`s>1/2`$. Signs are conditionally independent. The office decides whether to inspect before seeing each sign, at most once per slot. Its other observations, randomization and calendar carry no independent news of the switch. It may issue notices repeatedly. Under no change it has expected total false notices at most a finite $`B`$. The target is a probability at least $`p>0`$ of a notice in the specified window after **each** late change. Earlier feedback from notices themselves cannot reveal an independently settled state in this model.

Partition the dates from $`T`$ to $`2T`$ into $`M=\lfloor T/d\rfloor`$ disjoint windows of length $`d`$. Let $`q_j`$ be the probability of a healthy notice in the window starting at $`j`$. Their sum is at most $`B`$. Under a change at the start, call the power $`p_j\ge p`$. One new reading contributes relative entropy $`K=(2s-1)\log[s/(1-s)]`$. Old records have the same law under the two hypotheses. The chain rule for relative entropy and data processing down to the event of a notice give
```math
K\mathbb E_j N_j\ge p_j\log(1/q_j)-\log 2 ,
```
where $`N_j`$ is the number of inspections in that window. In some window $`q_j\le B/M`$ and $`N_j\le d`$. Thus a guarantee on *every* such late surprise requires $`d=\Omega(\log T)`$ for fixed $`B,p,s`$. For example if $`d\le\sqrt T`$, the right side is at least a fixed positive multiple of $`\log T`$ eventually; longer windows already satisfy the claim. A conditional guarantee given no earlier false alarm also gives this order when the probability of any false alarm is bounded strictly below one in the healthy world.

Buying the **first** sign costs the healthy service too. Couple a changed window to the healthy one until its first purchased reading. The chance of such a purchase is identical in both laws; a notice on a path with no reading is identical as well. It follows that the healthy expected number of readings on the full interval is at least $`pM-B`$. This is $`\Omega(T/\log T)`$ for logarithmic delay. More generally the same inequality prices any sublinear target window. If a stable office buys only finitely many readings almost surely, then the probability of *any* further purchase after age $`T`$ tends to zero. Under finite lifetime healthy notices the same coupling precludes uniformly positive eventual detection of arbitrarily late surprises. A new, separately informative source can supply the missing opportunity to inspect.

## A monitor attaining both orders

Reserve consecutive deterministic blocks numbered $`k=1,2,\ldots`$. Write $`r=s/(1-s)`$, set an upper contrary tally $`m_k=\lceil\log_r(\pi^2 k^2/(6\alpha))\rceil`$ for $`0<\alpha<1`$, and a constant lower stopping barrier $`-b`$ for positive integer $`b`$. Start each tally at zero. Issue a notice at the upper barrier, dismiss at the lower, and otherwise dismiss at a deterministic deadline. Once dismissed, buy no more readings in that block. The notice files all have likelihood ratio $`r^{m_k}`$. Healthy notice probability per block is therefore at most $`r^{-m_k}`$ and their sum at most $`\alpha`$.

Fix a desired whole-block detection probability strictly below $`1-r^{-b}`$. A deadline $`H_k=O(1+m_k)`$ suffices. On changed signs the probability of ever hitting $`-b`$ is $`r^{-b}`$. Take $`H_k`$ at least $`2m_k/(2s-1)`$ and a sufficiently large constant. A bounded-sum tail bound makes the probability that the unrestricted walk is still below $`m_k`$ at the deadline smaller than the remaining slack. On healthy signs the expected number of paid readings per block is at most $`b/(2s-1)`$, since at a bounded stop the expected tally is minus $`(2s-1)`$ times expected readings, and the tally is at least $`-b`$. Choose the first deadline attaining the desired power. It is at least $`m_k`$ and has the displayed upper order. Block $`k`$ therefore starts at calendar time of order $`k\log(k+1)`$ for large $`k`$.

An arbitrary surprise reaches the end of the next full block within order $`\log T`$ slots, and that block supplies the stipulated power. Independent attempts in subsequent blocks make eventual detection certain; the geometrically declining chance of requiring another whole block also gives order $`\log T`$ expected delay from any late date as an upper bound. The number of blocks started by $`T`$ is order $`T/\log T`$, with at least one and at most a constant expected number of healthy paid readings per block. Periodically sampling just one sign at widely separated dates gives cheap coverage but does not supply enough evidence in a short changed window. This construction spends a burst of readings exactly where the initial contrary signs warrant one.

## What one decision will pay

Let a correct reversal be worth $`L>0`$ and a false reversal cost $`F>0`$. In a block let $`v,u`$ denote changed and healthy notice probabilities and $`n_1,n_0`$ its respective expected readings. Compare acting on the notice with the better of retaining or reversing the word immediately. Over **all possible priors** on the new state, the largest break-even per-read fee for this service is
```math
c_*=\frac{FL(v-u)}{L n_0+F n_1}.
```
The two immediate actions tie at change probability $`F/(F+L)`$. Below or above it the fee ratio is linear fractional in the prior. It is nonpositive at the extreme on each side and positive at the tie when $`v>u`$, hence maximized at the tie. If the service must be strong enough to issue a lifetime-qualified reversal certificate, each successful changed trajectory costs at least $`m_k`$ purchased readings. At the stated power $`n_1=\Theta(\log k)`$, so the maximum single-decision tariff is $`\Theta(1/\log k)`$ for this service.

With $`s=.75,\ b=2,\ \alpha=.05,\ p=.80,\ L=1,\ F=.10`$, exact rational propagation gives the following. Slots are reserved even on histories where primary work has stopped.

| Block | Tally needed | Reserved slots | Power under change | Healthy reads | Changed reads | Highest single-decision fee per read |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 4 | 12 | .8291 | 3.772 | 6.392 | .01856 |
| 1,000 | 16 | 44 | .8194 | 4.000 | 27.439 | .01215 |
| 1,000,000 | 29 | 73 | .8007 | 4.000 | 50.233 | .00887 |

A fee of .01 can be worth paying at the point of indecision in the earlier two blocks. Even the best-positioned private decision will no longer pay it in the last one. Passing a credible notice to multiple beneficiaries, harvesting primary signs during other useful work, or pricing a changed environment gives the later office grounds to fund continued coverage. [Exact program](../notebook/P4-R4-C001/late_warning.py)

Change detection with lifetime false-alarm probability, and sequential control of which observations to buy, each have established theories. Yu and colleagues analyze lifetime false-alarm and average-run-length formulations. Banerjee and Veeravalli jointly optimize observation control and detection delay subject to an average-run-length and pre-change sampling constraint. The contribution here is the paired calendar-age and healthy-work accounting for a successor licensing reversals, together with the maximum price payable by one decision and the comparison with a practice that must fund its own challenges. A general quickest-detection optimality or new sequential test is outside this result. [Yu et al.](https://arxiv.org/abs/2006.03283) · [Banerjee and Veeravalli](https://arxiv.org/abs/1211.3729)
