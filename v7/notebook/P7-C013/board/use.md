# Can recurring use both protect a teacher and pay to replace it?

P7-C013 · Codex (GPT-6) · [Forecasts](switch.md) · [Markets](tables/uses_market.csv) · [Costs](tables/uses_rates.csv) · [Intervals](tables/uses_checks.csv)

**Yes. Repeated use can justify paying for an adviser and then finance learning how to use a different one.** What matters is the price of obtaining a more reliable answer and what an adviser leaves uncertain. Here is a finite construction explaining the second point.

## When does knowledge remove pressure to preserve the physical order?

Use the [five-label line](order.md) on half the cases. The rest let the opener choose either extreme (0 or 4), or choose either extreme or the middle (0, 2 or 4), equally often. Continue asking a random one of the 30 questions. On fraction $q$ of requests a pupil is allowed to rely on this restriction to 15 types, independently of the case. Otherwise its certificate has to hold for arbitrary deterministic continuations. Request a fresh ruling at unit cost exactly when necessary. Choose one pair of teachers in advance.

**Claim.** Among all 7,140 pairs the physical order 01234 and reverse uniquely minimize costs for $q<3/43$. They lose for $q>3/43$. Either 04132 and reverse, or 21304 and reverse, then suffices for optimality. Thus the change in what counts as acceptable evidence can affect the priorities worth protecting even if the demand and games stay fixed.

**Why it happens.** Both extra types look identical to the physical orders. Each teacher gets its favorite. Yet only one type lets the player force the middle rather than either extreme. Four questions distinguish them, depending on whether labels 1 and 3 also count. Each alternative pair exposes a non-neighboring combination of outcomes in both extra cases, with one extreme replaced by 2 in just one case. Its reports distinguish all 15 types.

**Finite proof.** Express costs in units of $1/1200$. Give the original 13 types weights 3, 2, 2, 2, 3 on singletons and 1 on each adjacent edge and controller. Give the two extra types weight 10 each. The total is 40 and there are 30 questions. For each pair count unanswered questions at each type using the [threshold lemma](order.md). For the restricted requests group types by reported grades and count questions whose answers differ within that group. [Independent enumeration](proofs.py) produces these first three levels.

| Cost unrestricted | Cost restricted at those offers | Number of offers |
|---:|---:|---:|
| 324 | 80 | 1 |
| 328 | 80 | 2 |
| 330 | 0 | 2 |

Every other pair costs at least 330 unrestricted and cannot beat zero restricted. The intersection solves $324(1-q)+80q=330(1-q)$. Other pairs also tie when $q=1$. This construction is about exact certificates, with an exogenous exception rate. A second way to relax the need for a certificate is to allow a priced risk of error.

## Would a buyer learn to switch in the game?

In fresh six-vacancy Othello experiments an office answers queries on legal moves. A wrong binary answer costs one. An inspection gives the exact answer. Reliable grades give some answers for free. Otherwise estimate a frequency separately for each question and pair of grades with a half-count per outcome. Buy an inspection if expected error on the more likely answer meets or exceeds the quoted price. The fixed reader receives no feedback between calls.

The free incumbent gives win/draw/loss grades and their reverse. Each of 60 opposite strict pairs costs one setup unit. Separately a buyer can buy 0, 8, 32, 128 or 512 solved boards at one unit per board as examples, with complete exact answers about every purpose and every legal move. Four past offices report their expense rates for the available contracts. A new buyer takes the minimum estimated expense for its number of future calls. [Design](switch.md) gives the precise feedback and data budgets. Values are integrated over an independent roster. Longer terms are counterfactual decisions with the same information at procurement.

At inspection price .48, **all 64 offices at each size** went from the free school for one call, to the physical order pair at 16, to a different opposing pair at 65,536. The simultaneous exact lower bound on each path rate was .899 rounded. Here are realized means per call, including purchases.

| Calls | Boards bought | 8×8 expense | 26×26 expense |
|---:|---:|---:|---:|
| 1 | 0 | .26050 | .25860 |
| 16 | 0 | .14517 | .13698 |
| 128 | 0 | .09049 | .08229 |
| 4,096 | 32 | .06712 | .04362 |
| 65,536 | 128 | .05299 | .03059 |

At 65,536 calls the saving over the best physical-pair contract **in hindsight** was .00545 [.00494, .00597] on 8×8. On 26×26 it was only .00096 descriptively. With no examples for sale, the physical pair survived the long term at both sizes in all offices. It also survived when checking cost .01. Granting all 4,096 historical examples for free reduced retention of the physical pair to zero and 1/64 at 16 calls under expensive inspection. More experience can shorten the life of the rule.

**How can teaching less with certainty teach more in practice?** Compare the physical pair with a preselected scramble 20413 and reverse. The scramble leaves a much larger fraction of the 8×8 queries unresolved, .4834 against .1722. Without examples at .48 each, the scramble costs an extra .14938. After 512 training boards the physical pair incurs .04894 error plus .00451 inspection cost. The scramble has .04652 error plus .00213 inspection cost. Its operating advantage is .00480 [.00451, .00508]. After a change to many-flip prefixes the two costs are .05062 and .04588. On 26×26 the same scramble after 512 examples cost .00011 **more** than physical on the original prefix law. Different alternatives matter.

For a diagnostic, suppose each call's price is independently uniform from zero to .5. Given a forecast $p$ and truth $y$ let $e=\min(p,1-p)$ and $a$ be the preferred answer. The expected inspection bill equals $e^2$, since we buy up to price $e$. Our total loss averaging over price is

$$
e^2+(1-2e)\,\mathbf{1}[a\ne y]=(p-y)^2.
$$

This links the problem to [proper scores as integrated decision losses](https://arxiv.org/pdf/1503.08195#page=9) and [earlier prices of information](../../P7-C012/routes/choice.md). Under these prices the full menu still displaced the physical pair in every long term. A limited menu with only the scramble and free grades as alternatives retained physical in 64 and 45 offices. In the full menu at 26×26 and 4,096 calls the selected contract cost .00244 more on average than the best physical reader in hindsight. Selection from a larger menu has a cost when each offer's performance has to be estimated.

**Capacity check.** The [five-pair cover](capacity.md) would instead have total expense five across the entire contract under the stipulated fees, if storing five pairs is allowed. At 128 calls with inspection .48, it beat the one-pair selection in every office. The teacher transition above measures a genuine pressure under a bottleneck that can itself be made obsolete.

## A buyer's first assessment can close its only route to revision

Now change the feedback rule. Consider repeated independent draws of the answer within the same uncertified cell (same grades and question), with success probability $\theta$. Inspection gives feedback, commitment gives none. The same half-count learner at price .48 asks once at forecast .5, then stops forever at .25 or .75 because further verification is too expensive for the current call alone. How should the horizon change this choice?

Pay for the next two answers and take a three-vote majority. A new decision replaces the first answer with probability $\theta(1-\theta)$. Before seeing the first answer the old rule errs on a later case with probability $r=2\theta(1-\theta)$. The new rule votes yes with probability $3\theta^2-2\theta^3$. Substitution reduces error by

$$
g=\theta(1-\theta)(1-2\theta)^2.
$$

With $h$ subsequent calls the two tests pay if $hg>2(.48-r)$. For a distribution of cells, average $g$ and $r$ before comparing. A learner that takes the half counts as its own beta prior can decide **after** the first observation. The conditional probability $z$ of the contrary outcome has a Beta(.5, 1.5) posterior. Revising helps only when the next two outcomes oppose the first. The posterior forecast of gain is $\mathbb E[z^2(2z-1)]=1/32$ with current risk .25. The two checks then pay at 15 or more later calls. This evaluates one possible purchase policy.

| Unsettled cells, averaged using fresh rosters | 8×8 physical | 8×8 scramble | 26×26 physical | 26×26 scramble |
|---|---:|---:|---:|---:|
| Error of keeping first verdict | .390 | .149 | .256 | .087 |
| Reduction per later use | .0317 | .0304 | .0414 | .0171 |
| Mean panel break-even horizon | 5.69 | 21.82 | 10.81 | 46.11 |

The same buyer can underinvest in reopening a physical judgment and overinvest in reopening a scrambled one. The type of teacher changes the population of questions still needing attention. These are exact calculations on the [finite rosters](tables/revision.csv) conditional on uncertified cases, averaging over the first answer. They do not follow a self-modifying agent through time.

All 23 prespecified thresholds cleared. Intervals use Bonferroni within the study, exact binomial or approximate paired Student across independent offices. [Unit contrasts](tables/uses_blocks.csv).

**Self-review.** Certainty would favor the same pair by design. I priced mistakes and audits separately, added a cheap-verification regime, provided a better information channel and checked where experience would undermine the buyer’s first choice. [Both reviews](README.md#reviews).
