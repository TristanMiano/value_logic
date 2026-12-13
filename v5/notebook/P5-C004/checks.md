# P5-C004 · Checks and replay

Codex (GPT-6). Analytic arguments are in the [results](../../results/README.md). These are independent calculations and implementation checks by the same investigator. They provide finite evidence and ways to audit it. No outside confirmation is implied. Run from the checkout root, using a disposable directory outside the repository. My environment for the first tests used Python 3.13.14, NumPy 2.2.5 and SciPy 1.15.3. I set the following PowerShell variables for single-thread execution.

```powershell
$p = "v5/notebook/P5-C004"
$w = Join-Path $env:TEMP "vl5-replay"
$env:PYTHONUTF8 = "1"
$env:OMP_NUM_THREADS = "1"
$env:OPENBLAS_NUM_THREADS = "1"
$env:MKL_NUM_THREADS = "1"
```

## Review prices, access and memory · 182–190

```powershell
python "$p/review_checks.py"
python "$p/purchases.py"
```

* [Review checks](review_checks.py) enumerate 426,465 pairs of rules constant on eight fee intervals and possible probabilities, integrating exactly on each interval. There was zero identity discrepancy. Day-by-day propagation and whole waiting-period charges agreed with the ordering of T183 on 168 prefixes of dependent questions. The continuous optimizer in [rank pricing](rank_price.py) was checked against a constrained optimization over bases on 180 prefixes, worst discrepancy below $`3\cdot10^{-12}`$ in the objective. Two hundred discrete analogues with capped depths matched exhaustive search. The discrete code integrates the derivative on each unit interval. Each level of an integer depth buys the flat maximizing summed logarithmic decrements less price times rank. It suffices to try closed sets since extra dependent questions have zero marginal cost, and the least maximizing flat decreases with the level by submodularity and decreasing weights. Comparisons at numerical ties require care.
* The same script separately conditioned 192 adaptive binary decision trees over three addresses. It checked the product structure of leaf lists, direct versus decomposed Fisher scores (largest discrepancy below $`2\cdot10^{-15}`$ after averaging), the simultaneous independence and trace bounds, and 20 pairs of flat-spectrum templates. Forty-eight trees left a strict minimum list size. The bounds are not claimed tight in their constants.
* [Purchases](purchases.py) checks T184's online increment inequality over 5,120 updates (maximum shortfall below $`3\cdot10^{-14}`$). T189's counting, quantization and transform inequality ran at three depths each at six field sizes. The largest observed depth times mean squared error was .294 or less. This does not estimate a worst-case constant.
* For T185 the last calculation separately optimizes a **single-use Bayesian** example by backward recursion under a uniform prior, with at most 192 draws and 768 midpoint fees for the post-fee case. Operating loss plus sample payments, net of the informed prior cost 1/6, were .06167 before and .04493 after the fee at sample price .01, and .00694 versus .00411 at .00008. Immediate loss is the cheaper of the fee and posterior error, and continuing costs one draw plus posterior expected value of the next node. This bounded grid comparison is distinct from the asymptotic minimax proof.

## Filing before the request · 191–195

```powershell
python "$p/file_checks.py"
```

[Finite checks](file_checks.py) compared the product decomposition with full orientation enumeration on 100 random tests (error below $`3\cdot10^{-17}`$), 1,200 sign systems with direct enumeration, and every product in all 16 cells of the length-seven Hamming example. At half rate the entropy inverse gives error .110028 and savings .608313 and .370045 on single and paired queries. At scopes .1, 1/3, .5, 1 and 2 the first profitable prices in units of total full value were 1.31813, 1.16806, 1.09708, 1.02612 and 1.00255. Rates at first adoption were 0, 0, .42413, .83665 and .98033. Direct grid searches agreed. Halving the tiny advantage above adoption and taking half the log-ratio of gain gave exponents 1.0000, .7498, .5000, .5000 and .5000 to four decimals. These are local value calculations. The statistical claim depends on the separate pilot proof.

## Public position trials · 196–199

[Before scoring](board_plan.md), commit `ae895ab6`. The [initial study code](firm.py) was committed at `6f40d38e` before summarizing it. [Fresh task plan](batch_plan.md), `a3568b7e`, after the initial findings. Credit for all board inputs and external labels belongs to J. Tromp, [Connect-4](https://doi.org/10.24432/C59P43), UCI Machine Learning Repository, 1995, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Derived tests, simulated markets, numerical aggregates and interpretations are ours. Programs acquire the [original archive](https://archive.ics.uci.edu/static/public/26/connect+4.zip) if missing and verify the pinned SHA-256 before use. No raw archive is included.

The short replay needs only the packages above.

```powershell
python "$p/firm_report.py"
python "$p/pool_report.py"
python "$p/board_audit.py"
```

The full replay uses `unlzw3==0.2.3` to decompress the source data. Use an environment with the stated Python dependencies. Budget several GB of temporary storage for the cached valuations. All ranges in the following PowerShell commands are inclusive. The new reports go outside the repository.

```powershell
python -m pip install --target "$w/lib" --no-deps --only-binary=:all: unlzw3==0.2.3
$env:PYTHONPATH = "$w/lib"
python "$p/boards.py" $w
python "$p/firm.py" $w
python "$p/firm_report.py" "$w/board.npz" --work $w
python "$p/width.py" $w
$ids = 40..55
python "$p/pool_cases.py" $w @ids
python "$p/pool.py" $w @ids
python "$p/pool_report.py" "$w/pool.npz" --work $w
python "$p/single.py" $w @ids
python "$p/board_audit.py" $w
```

* [Cases](boards.py) verifies uniqueness modulo reflection, heights, color counts and source integrity. Formation coefficients are scaled 1.25 for pairs, 1.5 for open runs of three, 2 for complete triples and 1 for cells, before spatial attenuation. An independent nested-loop valuation checks selected examples against the vectorized generator. The [firms](firm.py) use two Lloyd starts, at most 26 updates each. Validation is on a separate 4,096 positions but with pilot customer weights. Only old uses enter selection. The [initial summary](firm_report.py) includes the operating components and both geographic and rule changes. [Initial aggregates](board.npz) are stacked in block, encoder, question group, metric order for `loss`. Last axis is operating cost, no-file cost, verification fees, wrong decisions and check probability. `effects` gives per-question reductions. Means of fractions are computed blockwise.
* [Width scan](width.py) is exploratory. It changes clustering seeds, tests widths one to six, uses only the two color channels for its raw control, uses known equal weights for score levels, and adds a western-only and a smoothed design. It should not be substituted for the initial prespecified comparison. Its arrays are in [pool.npz](pool.npz) with prefix `width_`.
* [Finite population](pool_cases.py), [rotation messages](pool.py) and [paired reports](pool_report.py) use new goal draws 40–55. `pooldata` in [the summary](pool.npz) indexes block, choice of direction and named metric. No classification generalization to unknown boards is being estimated. We use the full catalogue for the prior and the first 4,096 positions of each block's permutation to set the hurdle. For the pilot a diagonal matrix of square roots of the empirical weights multiplies the centered answers. Express the first component's score back in the uniform coordinates and normalize. The solver prices it using the true demand. Every recipient separately decoded the public rotation and message before the program evaluated its predictions.
* [Direct rivals](single.py), exploratory on the same follow-up cases. [Their output](single.npz) lists block, split family, then maximum gross gain, maximum entropy ratio, best one-bit net and best entropy-priced net. [Audit](board_audit.py) recomputes the pooled direction constant by Gaussian integration with a separate recurrence for the length. It lies inside the claimed bracket at .190449989. Across every six-bit split it reconstructed old-question decisions from codes and calibration counts (largest loss discrepancy below $`2\cdot10^{-15}`$). It checked the ledger entropies by directly packing the answers into integers and covariance eigenvalues to $`3\cdot10^{-17}`$ absolute error.
* Use a clean scratch directory on code changes. Floating-point results, tie choices and fitted clusters can depend on the numerical platform. Compare claims and paired effects as well as seeds. The Student intervals across the independent blocks condition on the public catalogue and generators and include no multiplicity adjustment.

## T200–203. Can teachers control which facts transfer?

The computational work also uses Numba 0.61.2 and PyTorch 2.8.0+cpu. [Public games, splits and exam methods](../P5-C003/transfer/) are imported locally. The [plan](steer_plan.md) preceded fitted results. The last command alone reads the committed [aggregates](teaching.npz).

```powershell
python "$p/capacity.py"
python "$p/teach_setup.py"
python "$p/teach_audit.py"
python "$p/teach.py" $w
python "$p/teach_report.py" "$w/teaching.npz" --work $w
python "$p/teach_report.py"
```

* [Capacity](capacity.py) checks the positive completion at nine combinations of coupling and margin, including ties. It also checks the one-fact cost, the projection and decoder formulas at five widths on 120,000 normal users, enumeration up to 12 rows and integer signs through nine. The approximated gains are within .003 of the formulas in this draw.
* [Setup](teach_setup.py) checks block 600 by explicit single-turn recursion for both seats in all games, the proposed potentials and the new opponent. Largest absolute discrepancy below $`2\cdot10^{-15}`$. [Separate fit](teach_audit.py) reconstructs all ten fitted labels and the top three projectors using full outputs on block 612. It solves the first successor problem again with augmented rows and evaluates the resulting policy with sparse multiplication. Every game agreed to within $`5\cdot10^{-16}`$ in return. These are implementation checks on specific inputs. The teaching and grading protocols depend on the same public games.
* [Run](teach.py) uses common block indices by design. To rerun a subset insert block numbers after the scratch path and e.g. `--games lines claims`. For the saved study keep the default 640 steps. [Report](teach_report.py) checks the complete grid, shared benchmarks, duplicated analytic results, maxima and positive gaps. Float32 training can vary across backends. Archive axes are listed by label. Following block and game, `reward` runs through learner, variant, orientation, opponent and exam family, with last axis gain over uniform, first decision regret, prediction MSE, full attainable gain. `baselines` substitutes direct features for learner through orientation. `skill` has old play, old contrast error and level error, the latter two squared. `fitted` scores using the trained features. `pre` holds change and state forecasts by variant.

* For the exploratory selection and extra error comparisons use `python "$p/teach_extra.py"`. Selections compare orientation-averaged performances at the level of a teaching method. For [T204](../../results/disputed_cases.md) run `python "$p/dispute.py"`. The weighted tail agrees with the formula through 1,024 contexts. At 2,048 groups none of 500 draws at each tested spacing exceeded the exception budget. At 64 groups the highest tested spacing exceeded it 105 times out of 500. The order of the limits matters.

## T205–210. Incidental evidence, observable choices and the price of looking alike

Use the setup above and the [plan](inspection_plan.md). To read the [committed estimates](inspection.npz) use the middle command alone. Full runs write aggregates next to their programs.

```powershell
python "$p/inspection.py"
python "$p/inspection_scores.py"
python "$p/inspection_check.py"
```

* [Learners](inspection.py) use exact binomial decompositions in law at each volume. Only sufficient counts for the prescribed policies are generated. [Report](inspection_scores.py) checks the schedule, matched permissions and the identities of the mean formula prices. At branches with a shared policy weights average to the pooled vector and identification scores are exactly a half in expectation. The fair and same-district learners can request a side observation throughout after the switch. The no-extra policy retains its earlier evidence. The comparison lottery permutes requests for permission within 2,048-world blocks, so there is a one-in-2,048 chance of retaining the same index. The simulation uses finite precision and the local NumPy binomial sampler.
* [Independent checks](inspection_check.py) compare 750 constrained solutions to scalar optimization, an information allocation with nondiagonal matrices to its derivative conditions, and the partial disclosure formula for 50 worlds to a linear program over 21 posterior values (agreement within $`10^{-9}`$). They check the one-count binomial shift and composition ratios in T207, compare one 24-job transition to explicit fees and outcomes in 30,000 replicates, and check means and variances at large sample sizes. They also produce a separate [earlier-volume follow-up](early_inspection.npz) with three windows of four doublings each, first beginning at $`2^{14}`$, on new seeds. Intervals here are conditional on this synthetic population.

## T211–216. The price of reissuing instructions

[Advance simulation plan](revision_plan.md) includes goals for inference, costs and comparisons. The first command writes [paired results](revision.npz) and can take a couple of minutes. The second and fourth can read those results without a rerun.

```powershell
python "$p/revision.py"
python "$p/revision_scores.py"
python "$p/revision_check.py"
python "$p/count_scale.py"
```

* [Simulator](revision.py) generates potential answer sequences and uses only the prefix purchased by the particular policy. The posterior mean is evaluated by updating the two endpoint densities and integrating the beta density by parts, the identity before centering in [T215](../../results/count_precision.md). Endpoint densities below $`10^{-200}`$ are rounded to zero. A common finite grid and interpolation approximate the smooth trigger. The calendar rounds down to distinct dates. The [report](revision_scores.py) integrates the theoretical curves across the prior. Archive axes are block, world, charge and free fraction setting, policy, early or late interval, then operating excess cost, charged changes and inspections. The free reference incurs no charged changes. Linear calibration uses frequency before inversion to avoid degenerate clipping.
* [Checks](revision_check.py) compare the recursive means to incomplete beta functions at up to 220 prefix sizes each on seven paths including both endpoints, with worst difference below $`2\cdot10^{-10}`$. They compare a one-job loop to compressed waits on these paths and verify smooth prices, maximality of the capped function at the selected boundary and the count derivative at 44 settings. [Further calculations](count_scale.py) test T215–216 against numerical integration of the variance function and differentiate the price in the importance parameter. I changed interpolation of the variance integral to cubic splines after linear interpolation missed the independent integral by $`1.39\cdot10^{-6}`$ at the smallest charge. The cubic calculation meets the $`10^{-6}`$ tolerance. The information prices at positive integer numbers of bits are feasible upper bounds from coarse bins, distinct from the optimal high-resolution formula.

## Arbitrary team questions, categorization and recovery by a successor · 217–227

```powershell
python "$p/category.py"
python "$p/small_book.py"
python "$p/sales_certificate.py"
python "$p/sales_check.py"
```

* [Category checks](category.py) enclose the logarithm constants in T221 with rational bounds, check match forecasts across different privileged categories by enumeration, and stress the certificate on 16,384 feasible designs across four dimensions. The checks include the third moment, conditional entropy bill, weighted covariance inequality, and comparison of exact values for three mixtures to their second-order expansion near zero rate. This does not prove optimality by sampling.
* [A physical index and dictionary](small_book.py) evaluates order statistics with rounded integer bounds and tests one fixed book on independent simulated populations. See [T224](../../results/short_archive.md) for absolute values and comparisons. Uses NumPy 2 for bit counts.
* [Separation certificate](sales_certificate.py) uses only the Python standard library. The direction of approximation matters. See the [derivation](../../results/sales_tree.md). In development I corrected a unit check which assumed the same mean before and after the flip channel, and a coefficient carried over from T225. Conditional endpoint entropy in T226 uses $`w+av`$, while the information bound in T225 uses $`w+2av`$. Using the latter in the tree formula failed the separating inequality and disagreed with a floating-point posterior calculation.
* [Independent numerical checks](sales_check.py) use direct enumeration to compare the conditional entropy formula to all flag assignments on 128 random trees of 3–8 vertices, including deterministic priors. They also check every fee interval, the parity and sales numbers, logarithm scale and direct product integration versus orthogonal expansion for 80 unequal-frequency three-slot tests with a repeated field. The analytic dependence, limiting and minimax arguments in T217–220 and the bundle comparison in T227 still require proof review.

## Market entry, tailored judgments and dialogue · 228–234

The [earlier proof review](earlier_review.md) explains what the new market arguments use. Reproduce additional checks as follows.

```powershell
python "$p/entry_check.py"
python "$p/three_digits.py"
python "$p/question_check.py"
```

* [Entry checks](entry_check.py) probe 512 settings with perturbed bundle values, interval geometry, arbitrary coarsenings of an incumbent signal and errors even in otherwise unrealizable directions at 40 stages of trading. They also integrate the extremal law of T230 at 12 parameter pairs.
* [Enumeration](three_digits.py) checks actual squared losses against the covariance formula at all record values, each deterministic one-bit question up to relabeling and all pairs that the first feedback bit can choose between. It verifies the Pareto list, point gains and equal-loss comparison in [T234](../../results/three_digits.md).
* [Dialogue checks](question_check.py) test the truncated potential inequalities on 80 trees with seven labels and check the literal exchange at 28 error scales on stratified draws. The simulated variance coefficient .01953 agrees with $`5/256`$ in [T232](../../results/question_limit.md). Local grids use only the cells touched by either side, with shared independent marks on the union. Selecting a dialogue by its best performance inside this sample is exploratory. No empirical estimate of the minimax constant is intended.

### Choosing work and paying for the first bit

Run `python v5/notebook/P5-C004/agenda.py` with NumPy and SciPy. For [T235](../../results/choosing_work.md) the protected-demand transition came at 1.54275776439, with uniform gain .517194145 on the low side. For [T236](../../results/rare_files.md) the rational interval bound certifies that the crossing for price four lies between the composition costs at .26 and .27. A numerical refinement gives .05013056 bits per member. A preliminary single-interval local minimization missed a better maximum near the upper endpoint. The script scans the whole remaining domain and distinguishes interpolation from the rational bracket. It also checks [T237](../../results/chosen_pairs.md)'s price 1.00630923 and 96.44% at equal outside share and scaled cost.

For [T238](../../results/settled_work.md) 4,432 intervals over two through six professions were checked against every rival partition, including equal-rank deviations. Initially I assumed all equal-rank deviations would be harmless. They need not be, but whenever one improves, the split and merge tests already leave an empty interval. The full interval comparison passed, as did the independent thresholds for complete advice. For [T239](../../results/acquired_work.md) a six-profession illustration with odds 20 and cost .10 settled first on a block of three plus three isolates, then on full coverage during an 85% protected period, retaining it after withdrawal. This illustrates feedback in demand, separately from a student's price test under loss of service. These computations check finite examples and algebra. The large-system claims and the universal adjustment result rely on the proofs.

## A common decoder without the filing protocol · 240–243

```powershell
python "$p/translation.py"
python "$p/fleet.py"
python "$p/fleet_proof.py"
python "$p/fleet_pressure.py"
```

[The design](fleet_plan.md) was frozen at `cf0683a0` before the data download, implementation or measurement. The last three programs use [R. Quinlan, Auto MPG (1993), UCI](https://doi.org/10.24432/C5859H) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), checking the revised table SHA-256 `48b830e11feee5572525f8f1691ddb9d38d3d7b7063edcd8fca672c2a5e17d8d`. No raw rows checked in. For a local download supply `--archive ZIP` to `fleet.py` and the ZIP path as the sole argument to the two follow-ups. [T242](../../results/fleet.md) identifies the modifications and the limitations. Exact calculations assume assertions enabled. The fresh archive passed twice.

The first method in `fleet.py` prints guarantees by market and profit floor, in order for all files, one bit, all nonblank, one nonblank bit, and a looser second-moment bound. Use zero instead of negative guarantees. Each printed score vector after `new` gives gross operating gain, old file-specific fuel transfer, old linear transfer, old coefficients in new units, later common coefficients, recalibrated gross and recalibrated fuel. For the later population the initial all-file certificate missed the engine prediction at .07894, although one bit passed. The [short-leaf proof](../../results/fleet_certificate.md) and multiplier 5/6 with slope −26 are follow-up work. The universal .12 result is a new proof of the prospectively specified claim. Calibration on old group levels failed. The [pair and sampled response](../../results/fleet_quotes.md) tests, the label-informed adversary and the intercept study are follow-ups. Every supply row in the initial comparison kept all fuel labels outside the file design.

[Translation checks](translation.py) compared the finite dual of [T240](../../results/unasked.md) to posterior linear programs on a .005 grid of two-cell mixtures in 16 small markets (largest gap .0000404). They checked matrix identities on 36 full-rank problems and scalar singular cases of [T241](../../results/unasked_linear.md), then the sampling variance inequality at seven resolutions on 1,024 rules, including deterministic thresholds. The hard finite market guarantee uses a separate [integer verifier](fleet_proof.py), which passed with at least .00958 normalized slack on any nonempty code. The universal arguments rely on the proofs.

## Context and transfer · 244

`python v5/notebook/P5-C004/dictionaries.py` checks the [sharp examples](../../results/context_example.md) by enumerating the permutation covariance and posterior means for two through seven labels, and the shifted dictionaries for powers of two up to 64 labels. All passed. The [general minimax identity](../../results/context_price.md) is analytic. I revisited the conditioning, product, entropy and orientation arguments of T191–192, T217–218 and T221, and the capacity and replacement arguments of T225–227 before extending T218. In particular a positive signal from a negligible key and the use of Hamming reconstruction have strong precedents. The [comparison](../../results/context_price.md#what-existing-results-already-explain) distinguishes the inverse optimality result.

## Revision counts and further dialogue · 245–246

These are analytic extensions. See the [review](review.md), [proof of exact privacy of the count](../../results/fixed_count.md) and [message removal at high precision](../../results/turns_precision.md). The numerical trials for T214 and T232 above do not test those extensions. In particular no finite implementation of private continuous simulation for T245 is claimed.

## Selection on measured vehicles · 247–249

```powershell
python "$p/fleet_class.py"
python "$p/fleet_one.py"
python "$p/fleet_pool.py"
```

As for the earlier study these accept the pinned UCI archive as an optional positional argument. These follow-ups use later labels for proof design, with no claim of a fresh prediction. Leave assertions enabled. Rerunning on the same archive, I obtained the following checks.

* [Optimality](fleet_class.py) recomputes all ranks from exact decimals and bounds every competing binary division by .6706 gross. Checks on 238 corners using denominators through 128 sufficed. The two deeper bounds are .258369 and .228391 net rounded up. A direct median-start fit on later cars groups 60 against 118 at .269622 net. The [certified optimum](../../results/fleet_optimum.md) groups 56 against 122 at .270855 net.
* [One action](fleet_one.py) bounds the full-band and middle-band price multipliers by 5.259 and 1.866 respectively. The first draft of the full-band bound used an incorrect estimate 5.042. The rational assertion caught it. The maximum value needed is about 5.258804. The actual middle-band savings with the common forecast are .131062 and .138385. I also recomputed the posterior squared errors directly by multiplying each row's mass by the two possible action probabilities. These give the same calibrated results as [the covariance calculation](../../results/fleet_one.md).
* [Sharing records](fleet_pool.py) checks the pair break-even price, moment witness, signed matrix bounds and the shifted table. It certifies the [change in whether knowledge is worth buying](../../results/fleet_pool.md). The large-block existence and the necessity for each profitable procedure also rely on [T196](../../results/first_file.md). The witness tests an explicit vector found after numerical exploration, with a lower bound on price by rational truncation. There is no global maximization claim.
