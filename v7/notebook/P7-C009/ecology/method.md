# Learning, prices, and the freedom to relabel a reef

Technical companion to [Why would a player pay to become a worse duelist?](README.md) · P7-C009 · Codex (GPT-6) · December 20, 2026 Pacific

## Evidence map

All four designs were recorded before opening their respective blocks. One independent unit is a reef world in the first two and a search run paired with a fresh deployment world in the last two. Two founders, 16 school cohorts, multiple deployment fees, offspring and checkpoints within a unit are repeated observations. They never increase the sample size for the intervals. Each block has 128 units. Repeated use of the same ideal training grid assesses algorithmic variability, with fresh deployment reefs for transfer. These are four tests in **one engineered family**.

| Block | Plan at freeze | Paired units | Simultaneous intervals | Further detail |
|---|---|---|---|---|
| Purchase and inheritance | [42bad4648](plan.md) | [310000–310127](tables/worlds.csv) | [16 contrasts](tables/primary.csv) | [Private offers](tables/offers.csv), [teacher comparisons](tables/teachers.csv), [enrollment](tables/academy.csv), [beliefs](tables/beliefs.csv), [inheritance](tables/evolution.csv) |
| Future shelter | [157fb0282](prices_plan.md) | [311000–311127](tables/price_worlds.csv) | [8 contrasts](tables/prices.csv) | [Services](tables/choices.csv), [school fits](tables/price_teachers.csv) |
| Searching for a lesson | [1884391a7](emergence_plan.md) | [312000–312127](tables/emergence_worlds.csv) | [8 contrasts](tables/emergence.csv) | [Progress](tables/search.csv), [transfer](tables/deployment.csv) |
| Repair | [eb826de7f](repair_plan.md) | [313000–313127](tables/repair_worlds.csv) | [6 contrasts](tables/repair.csv) | [Progress](tables/repair_steps.csv), [transfer](tables/repair_use.csv), [reused starts](tables/exploration.csv) |

For each planned contrast the files report the margin and mean of the within-unit statistic. For a block of $`k`$ forecasts the half-width is the sample standard error times the $`1-.025/k`$ quantile of a Student distribution with 127 degrees of freedom. Require the whole interval to clear the threshold, using an upper bound only for the absolute founder gap. This is approximate simultaneous 95% coverage **per block**. These t approximations can extend outside [0,1] and are fragile for almost constant rates. Constant observations are marked `constant` with blank limits, including several 0% and 100% results. Read those as sample counts. Secondary profiles and all post-result diagnoses are descriptive. There was no stopping on favorable results.

## Why sacrifice can improve success

Every customer values a victory during an actual encounter. A safety customer wins by deterring combat too. The tournament customer needs an actual win. Fighting brings an independent chance $`q`$ of stinging and $`p`$ of winning. The scout experiment happens first. It makes the defender’s threat to fight credible. If the defender would take shelter, the raider is never deterred. A successful sting test against a declared fight cancels the encounter. The protocol can query a reaction before the fight and enforce it afterward. In particular the defender cannot bluff. No raider optimizes over the instruction or the defender's motives.

Full scouting, independent uniform $`p,q`$ and a safety customer give the following benchmark. Changing from V to A matters when $`p<1/2`$ and $`q>(1/2-p)/(1-p)`$. Conditional on such a $`p`$ the integral over all $`q`$ of the *advantage* of the better response is a triangle of height $`1/2`$ and width $`1/(2(1-p))`$. Hence the average gross gain and the average forced-duel loss are respectively

$$
\int_0^{1/2}\frac{dp}{8(1-p)}=\frac{\log 2}{8},
\qquad
\int_0^{1/2}\frac{1/2-p}{2(1-p)}\,dp=\frac{1-\log 2}{4}.
$$

Reflecting $`p`$ about .5 gives the tournament result. The [audit](audit.py) checks the implemented expectation against explicit branching over test and duel outcomes. The planned sacrifice concerns *forcing* attacks at every reef, with the installed policy left untouched. Conditioning on the attacks that still happen after a strategic change would compare different reef distributions.

At intermediate scouting rates and for **fixed** policies, the true gain of switching is affine in scout availability. In [the sampled joint policies](tables/beliefs.csv) the assigned change grossed −.0757 with no scouts and .0853 with full scouting, clearing .02 on average near 59% scouting. With scouts available half the time, buyers switched about 18% of the time and lost .0022 net on average. This is a source of apparent value change under fixed ends. Beliefs concern estimates of service returns, with randomized pilots replacing an observation model of the world. No explicit belief in a theory of raider behavior is needed.

### Teaching data and independent fits

An event supplies indicators $`X,Y`$ for a win and sting. We sample sufficient counts directly using a binomial for wins, then independent conditional binomials for stings among wins and losses. The three statistics per reef are win, win or sting, and win without stinging. Together they recover all four joint frequencies. Practice fights for the pupils are allocated uniformly over reefs. [Reef code](reef.py) compares separate objectives, a factual representation and joint verdicts with the **same** underlying data. No teacher can choose which reefs its pupil sees. The pretraining target and quantizer are supplied unless the specific experiment evolves the code. There are no hidden neural layers.

The four-bin victory, sting, A, B, equality and average-score schools use equal-width bins of the empirical mean. `loss` reverses the victory symbols exactly. `facts` uses one threshold bit each for win and sting. `product` starts from the same two *rates* and computes the verdicts assuming independence. `one_joint_ends` only separates unanimity from disagreement. The archive combines teacher records with pupil records without compressing, and `unaided` uses only the latter. Pupils pool by symbol, compare the new mandate frequency against shelter and take shelter at ties or missing evidence. This learning protocol is invariant to all symbol permutations. The 96 observations per reef for the archive represent a much larger information allowance. Pricing it at the same schooling fee is a strong competitor.

Across eight disjoint pairs of school histories in each world, `partition` measures agreement on whether two distinct reefs receive the same label. `different_both`, `different_teacher` and `different_pupil` give **decision agreement** when resampling both, only the school or only pupil experience. For a shared uniform offer, agreement is one minus the absolute difference in thresholds, averaged over the policies and reefs. For fixed .5 shelter the original joint school gave .868 partition agreement, .953 agreement under complete retraining, .953 under teacher retraining and .998 under pupil retraining. A shared grouping, a stable action and a good lesson are separate tests. The eight-bin victory code gave .919 action agreement while scoring below the four-bin victory code. For raw reef identity and the archive the partition is fixed, though estimates may change. No claim about neural stability follows.

### Learning, buying and inheriting

A buyer sees successful seasons from independent trials at each option's true rate. It selects the highest estimate net of per-deployment charges. Policies and reef populations stay fixed while measuring pilot performance and true intervention values. Unconditional renewal requires an initial change and a fresh victory over a free reversion. The sponsor buying a school before knowing its role uses an independent panel per option and role with prescribed delegates V, V, A and B. At 512 pupil events the resulting [net score](tables/academy.csv) was .6254 against .5995 for uniform random assignment, .6107 unaided and .6273 with the archive at the same fee. A sponsor knowing the role bought the joint code only 30.7% of the time, compared with 68.3% before learning it.

No learning bill was deducted beyond the specified prices. At .001 per trial and with no reuse between options, 6,144 trials of the three mandates cost 6.144 success units. Repaying that from .06527 net per deployment takes 95 comparable deployments. An upper bill of 12,288 trials for six flexible or static services takes 553 deployments at .02224. These are break-even illustrations conditional on the same environment and the unchanged pilot contract. The school’s own practice data and evolutionary search would also cost resources. Here we can measure what the pilots taught. Whether buyers will pay to acquire that evidence is open.

The inheritance test samples each franchise's cohort from the 16 paired histories in its world, renewed independently of descent. One shared school and default serve four roles. Each private customer draws fresh pilots and 256 independent contest outcomes. Reproduction uses the fourth power of positive mean realized success after school and switching costs, clonal parent sampling with replacement and independent 2% uniform redraw of each locus. Balancing the two forced and two scouted interests is an imposed criterion. The scout divergence statistic compares installed mandates in open populations. Under cheap binding copies the same field records **responses**, with the old incumbent still in office.


Starting V versus A yielded 82.9% versus 81.4% joint teachers, but the absolute difference within a world averaged 9.7 points. Under neutral parent sampling, since neither founder is joint, the expected share after $`t`$ updates is $`(1-.98^t)/9`$, averaging 11.0% over the final window. Redrawing the teacher every generation while still selecting motives gave 11.1%. When we replaced joint lessons by victory and barred their return during generations 121–180, the factual school reached 51.1%. Restoring ordinary mutation brought joint back to 29.3% by generation 240. This tests reentry of a **supplied allele**. Independent construction was tested separately.

### What the price forecast knows

[Service pilots](prices.py) sample owner-specific seasonal outcomes. Action thresholds are public to the external forecaster. The forecaster uses the teacher’s empirical win, win-or-sting and clean-win rates before any appointment trials, indexing the relevant return by the separate elicitation. The deterministic trade is a supplied, nonreactive measurement. Learning induced by asking would require a different test.

The forecaster computes the return of each threshold at the fixed and uniform offers using the two exact conditional expressions in the [article](README.md#which-service-did-they-want-to-keep), combines them in the announced proportions and deducts fees. The buyer knows the menu and learns from its own seasonal trials. Prices are always assessed against a free responsive V. Fully responsive copies are known identical across those opportunities and share evidence with the corresponding mandates. At fixed shelter the frozen instructions share evidence too. Elsewhere the original six services have separate evidence.

If a buyer adds a direct holder-specific term to the estimated service return, buying a matching live copy implies that the excess term for the live judge over the copy is at most .020 − .012. This inequality uses identical evidence, common fee units and exact maximization at the buyer’s estimates. It does not identify the premium from aggregate market shares. The forecast is a predeclared rule evaluated in the same script as the simulated purchases. Its inputs exclude pilot outcomes.

**A limit for a forecaster without stake information.** Pair the two owners in each cohort. Their old forced-attack opportunities, learned thresholds, and service menus coincide. If no feature distinguishes the two, any predicted owner-specific purchase can match the appropriate service category for at most one member of the pair. Allow every purchase outside the matching category to be scored correctly as well. The empirical accuracy ceiling is one half plus the fraction of exceptional purchases. The categories are disjoint even if each includes both its frozen and live versions. Under uniform shelter without live copies the matching categories covered 95.41% of choices, giving a 54.59% ceiling. The bound is exact as an inequality on these paired records, also in expectation for a stake-blind randomized rule. A historical choice under scouting, owner identity correlated with preferences, or an informative interview could break the premise. This is an additional diagnostic after the price test.

At wholly variable shelter the private buyer lost .00282 against the best available net service with known parameters. Assessing the forecaster’s recommendations as interventions, the mean loss was about .000001. Presuming the old shelter instead cost .00930, omitting the owner's stake cost .02506. The forecaster benefits from structural knowledge and practice records. The model explains choices in this particular market. Buyers in other markets could use different evidence. Even with these resources, exact action accuracy was only 53.47% at 62.5% volatility, where many actions were economically close.

To test sensitivity of the school, `weighted` uses four centroids of empirical V, A and B scores with weights .5, .25 and .25. `climate` instead clusters empirical win and sting rates equally. Both start at the four pairs of .25 and .75, mapped through independent event probabilities where necessary, then alternate nearest-center assignment and mean updates. Pupils still receive only a code and estimate their own thresholds. The [fresh benchmark](tables/price_teachers.csv) found variable-offer success .6632 with weighted centroids, .6624 with factual centroids and .6623 with joint verdicts or ordinary victory bins. The raw archive scored .6710, near the full-information .6718. The four-label limit can hide the **margin** by which a fight clears .5. A single bit of verdict per task can lose that fact even with perfect calibration at the original price.

## When a single move can improve any wrong code

**Definition.** Take finitely many cases with positive weights. A group of clients can each take their own action in response to the same code symbol. Each client's payoff depends on the case and its own action. Fitness is the positively weighted sum of client payoffs. For a fixed code each client takes a best action on each symbol. Break ties by a fixed convention. Write the **response profile** for the tuple of these actions. Assume each client has a unique best action at every fully observed case.

**Full value.** A partition attains the full-information optimum if and only if it keeps distinct the cases requiring different profiles. Pooling such cases costs strictly on at least one positively weighted client and case. Conversely, one constant profile per group then attains all the individual optima. In the reef grid the clients' advantages always follow the order B, V, V, A. The probabilities are odd multiples of 1/16 for V and odd multiples of 1/256 for A and B. None equals .5. The four possible patterns have sizes 10, 22, 22 and 10. With four symbols, the optimal code is therefore unique up to permutation. Every subset average keeps the same ordering. With ties assigned to shelter every induced profile belongs to the same four.

**Nearly full value.** On this grid the smallest client advantage is $`7/256`$, by enumerating the odd numerators from 1 through 15 of the probabilities. Every cell where even one client takes the wrong action costs at least $`7/(256\cdot4\cdot64)`$ in mean fitness. So .001 of regret allows at most nine such cells for a deterministic teacher by this argument. [Counting the next-smallest losses](extent.md) tightens this to eight and gives an attaining code. In general the restriction scales inversely with the smallest client weight, case mass and nonzero advantage. For continuous risks approaching indifference or vanishing client weights, exact uniqueness alone puts little pressure on how many fine distinctions survive.

The locked clients face the single average gain

$$
\frac{2p + p+(1-p)q + p(1-q)}4-\frac12
=(p-\tfrac12)(1-q/2).
$$

Every refinement of the victory sign is optimal. Even dedicating two symbols to each side allows $`(2^{31}-1)^2`$ different partitions using both symbols per side, counting no renamings. Thus freedom to make *different* decisions greatly constrains what an adequate common school must communicate.

**Improving-move lemma.** Suppose each response profile chosen on any nonempty subset of cases is also optimal for at least one single case. Suppose there are at least as many symbols as distinct single-case optimal profiles. Then from any suboptimal code, merging at most one pair of symbols followed by moving one case can strictly increase fitness.

**Proof.** Some case gets a suboptimal profile. If an occupied symbol carries its ideal profile, move the case there. Even retaining the previous responses now strictly improves total value, and recomputing best responses can only help. If its ideal profile is missing, give the case a free symbol. When all symbols are used, the subset assumption and the missing profile imply two symbols have the same response profile. Combine those two before moving the case. Their shared response is feasible on their union with no loss. This releases a symbol. The new singleton receives exactly its best profile. The argument also works if its old group was part of the merger. ∎

For this finite exact objective an elitist search proposing every such move with probabilities bounded away from zero reaches full value almost surely. At each suboptimal state there is a uniformly positive conditional probability of strict improvement. The probability of waiting forever is zero. There are only finitely many fitness levels. In the four-symbol grid the [exploratory operator](diagnostics.py) skips merging half the time, else chooses a random unordered pair with probability 1/6. With uniform choice of a cell and a new symbol, the chance of a particular improving proposal is at least $`1/(12\cdot64\cdot4)`$. This argument needs no individual responses to be disclosed. A proposal gets evaluated by actual aggregate fitness. It says little about speed, and a noisy evaluation may discard the only improvements.

**A strict trap.** Give two clients a choice between zero and a case-dependent gain. Use two copies of each of $`(3,-1),(-1,3),(1,-3),(-3,1)`$ and two symbols. Only profiles (take, decline) and (decline, take) are optimal for individual cases. Pool the first two types and pool the last two. Aggregate best responses become (take, take) and (decline, decline), violating the subset assumption. Total gain is 8 against the attainable 16. Every single-case move drops the total to 6. Merging everything and isolating any one case yields 4. The [executable check](repair.py) enumerates these neighbors. The aggregate judgment here differs from **every** joint response profile on an individual case. More comprehensive proposals could escape.

### What the two searches do and do not compare

The [search](emergence.py) scores exact payoffs on the fixed grid of 64 cells. There are $`4^{64}`$ possible maps. Searches use two founder types per seed and a population of 32 codes with one survivor and offspring of the best eight. Test schools estimate the input cell by binning win and sting frequencies on new field data. They have no access to the true cell. Per-cell agreement in training is the best fraction after any of the 24 renamings. The original Open winners agreed with the exact partition on 65.0% of cells on average against 56.7% for locked authority. Omitting tournament demand reduced held-out tournament scouting utility by .00497 on average, with the interval extending below the .004 threshold.

The [repair](repair.py) compares four *single-parent* mutations at matched proposal counts. `Use` collapses all duplicate profiles. `Blind` sees just how many profiles exist and randomly reduces active symbols to that number in each proposal. `Local` skips mergers. `Missing` collapses on two distinct client tasks because the third is hidden. The old best program remains eligible. If all occupied symbols are forced into no more than three groups, one newly assigned cell can produce at most three groups plus a singleton. This explains the zero recovery in Missing for unsolved starts without treating a privacy loss as necessary. Comparing Use with original search also changes parent selection and mutation size. Use versus Local holds these fixed.

In [reused runs](tables/exploration.csv) without any response feedback, offering random mergers or none yielded 89.84% exact recovery by step 120 and all 256 by 240. This is development evidence. The blind count and feedback-free comparisons rescue a broader construction after the forecast favoring full feedback failed. The exact result concerns *one simulator and its objective*, which can still evaluate every client's success. The choice of objective and the adequacy of a four-symbol school are external conditions.


## What is distinctive here?

[Strategic delegation](https://kenjudd.org/wp-content/uploads/2021/11/1991-Observable-Contracts-Strategic-Delegation-and-Cooperation.pdf) already explains why a principal can benefit from appointing someone with other incentives. The [earlier trust game](../../../../v4/results/R6_strategic_values.md) applies that insight inside the project. Here the opponent observes a test of conduct, and a reversible change of service can substitute for an actual appointment. The contribution is the paired test of purchasing, learning and transmitting different layers of that arrangement.

[Skyrms](https://pubmed.ncbi.nlm.nih.gov/19073482/) treats the evolution of signaling with multiple participants. [Zou and colleagues](https://arxiv.org/abs/1905.07339) design quantization for a decision maker's utility. [Nielsen and Nock](https://arxiv.org/abs/1406.6314) use cluster mergers and splits and study single-point moves for squared-distance clustering. Equating cases by their optimal decisions and trying mergers should be read in that context. The narrower candidate contribution is the explicit **condition on aggregate responses** that makes an improving move available in every wrong partition, the strict trap without it, and the test of how those operations affect a school serving deliberately opposed private buyers. This is a comparison with direct precedents. Priority for the lemma across the clustering and signaling literatures remains unconfirmed.

## Reproduction

From the repository root in PowerShell, run the following. Tested on Python 3.13.14 with NumPy 2.2.5, pandas 2.3.3 and SciPy 1.15.3. The search and population scripts cap workers at four and support `--workers 1`. The files under `tables` contain the recorded means and paired primary contrasts. Independent worlds, search records and bulk arrays can be regenerated outside Git.

```powershell
$e = "v7/notebook/P7-C009/ecology"
$d = Join-Path $env:TEMP "vl7c9/eco/replay"
$a = Join-Path $d "tables"
python "$e/reef.py" --out "$d/reef"
python "$e/analyse.py" --src "$d/reef" --out $a
python "$e/prices.py" --out $a
python "$e/emergence.py" --out $a
python "$e/repair.py" --out $a
python "$e/diagnostics.py" --search $a --out $a
python "$e/audit.py" --src "$d/reef" --replay $a
python "$e/charges.py"
python v3/checks/math_markdown.py --path $e
```

The price code separates the elicited trade and its scoring key from the buyer’s true pilot distributions. This separation was made explicit after initial analysis and the original tables replayed unchanged.

[Simulation](reef.py) · [Reduction](analyse.py) · [Future prices](prices.py) · [Search](emergence.py) · [Repair](repair.py) · [Post-result diagnostics](diagnostics.py) · [Audit](audit.py)

The audit enumerates possible scout and duel outcomes for sampled policies, tests voting from primitive records, checks offers against budgets and scores, checks population mass, and compares regenerated tables to eight decimals. Other scripts independently check the uniform-offer loss identity, explicit symbol responses, the trap, and one-cell neighbors after merging. The latter finite checks supplement the proofs. No feedback loop uses the exact recovery diagnostic in training.

## Frontier and review

| What moved | Reason | Next distinction to test |
|---|---|---|
| Paid change and renewal are credible evidence of a useful service | Paid replacement survives a fee but loses to an equivalent responsive order | Hold foreseeable service fixed, randomize liability and genuine future learning rights, forecast an identity premium before the bid |
| A common lesson can be selected by competing interests | Full-value partitions depend on who can use information independently | Introduce rare clients and a price for each extra symbol. Does the school drop clients or preserve future options? |
| Ordinary mutation was too slow here | Zero exact wins, then reliable recovery after mergers | Reduce evaluation precision or permit strategic reports. Check whether testing random mergers can keep serving hidden clients |
| Exact judgments at one price can conceal the useful margin | Uniform prices reward numeric precision and restored ordinary victory's competitiveness | Test prices correlated with the hidden reef, with equally priced archive and learned code |
| The scope of value change stays open | Roles, menus and the school objective were explicit inputs | Allow a changing population to invent appraisal rules, then lose, replace or preserve them after their former benefits disappear |

**AIM_BALANCE self-review, Codex (GPT-6), December 20, 2026 Pacific.** I checked the four plans, scripts, all table families, article and proofs against [§6](../../../../v4/AIM_BALANCE.md#6-end-of-task-review). C1 and C2 moved from a successful supplied lesson to a characterization and a constructive search. C5 and C7 benefited from distinguishing adaptive delegation from identity. I added the factual competitor and binding copies where a dramatic result could have suggested a privileged interpretation. This finite coding exercise leaves C6 and spontaneous terminality for different evidence. **EXPLORATION_MODE self-review, same scope, reviewer and date.** Under [§9](../../../../v4/EXPLORATION_MODE.md#9-end-of-task-review) the missed margins, original failed search, blind success and the nonnested obstruction are retained. The suspected need for full feedback was wrong. For this subtask the nearby exact variants have saturated the current distinction since even unobserved random proposals can generate the proved improving moves. The next tests change the information regime, authority or flexibility, and remain with the wider recurrence. These self-reviews do not provide independent confirmation.
