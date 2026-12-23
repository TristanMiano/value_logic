# Replaying the teaching and disclosure studies

P7-C012 · Codex (GPT-6) · December 22, 2026 Pacific · [Study](README.md) · [Cycle](../record.md)

From this directory. Python 3.13.14, NumPy 2.2.5, SciPy 1.15.3, pandas 2.3.3 and PyTorch 2.8.0+cpu. The commands write local intermediates under the ignored directory. The three scorers and last command replace their own tables. Add `--out local/check` to each scoring command to compare a fresh copy instead. Exact outputs can differ with numerical kernels and tie handling.

```powershell
$env:OMP_NUM_THREADS = "1"
$env:OPENBLAS_NUM_THREADS = "1"
$env:MKL_NUM_THREADS = "1"
python verify.py
python orders.py
python play.py 4 16 --output local/pilot
python play.py 7100 7164 --output local/fresh
python report.py
python renew.py 8100 8164
python renew.py
python fork.py 9100 9164
python fork.py
python substitute.py 8100 8164
python substitute.py
```

**Evidence boundaries.** [Core plan](plan.md) and generator 1b8ab6a49, [disclosure extension](notice_plan.md) and generator 63fc729cf, [practice mechanism](overlap_plan.md) and generator 7769c0ac7. Separate simultaneous 95% families per prespecified set and for reliability. Paired t intervals are approximate over blocks sampled by the specified seed scheme. Exact pass-probability intervals are binomial under the independent-block assumption. All other averages are descriptive. Neither the number of jobs nor the number of boards multiplies the independent sample size. The [raw substitute](substitute.py) uses the existing disclosure blocks after scoring. It is exploratory. No held-out data remain.

**Where to look.**

- [Game and training](ford.py) and [first experiment](play.py). The stop-exclusive block range and width enter each seed. The two pupil practice sets differ. Each practice board gives a complete opening contrast, with all 16 labels computed for convenience, one learned per job using that job's labels only. Ridge has no intercept because reversing the row reverses the contrast. The opinion of an actual teacher differs from the actions pupils take with its representation. The main fit has no access to the other teachers' answers. The last hidden layer is the reader unless shown otherwise. The training directions are 0,8,16,24 where each step rotates by 11.25 degrees. Reverse victory uses 16 and has a resisting opponent. It is a different game from simply denying the first teacher's verdict.
- [First scorer](report.py). Gain per task divides mean signed improvement over chance by the best available improvement. Own gains use the teacher’s training reward over its active outputs. The performance fraction in the study differs from the fraction of games won. Opening accuracy credits either move in a forced tie. Stability compares the mean activation over the two orientations, and separately the activation contrast, across versions A,B and crosses. The price estimate is always formed before deployment. The evaluation list is the empirical benchmark in fee regret. In particular, `scaled` is the previous mean price times the present fraction of double switches divided by its previous mean. Its training history has real cost. The pilot price files from development lacked the columns for random hurdles. The new version regenerates those unused fields too.
- [Disclosure](renew.py). A new empirical buyer chooses by the largest sample mean net of the teacher fee. Reversal of the funding rule is applied before or after this choice. The appraisal and policy estimates use separate board lists and the deployment list is disjoint in sampling. A fixed .004 premium is an arithmetic control. The counterfactual treatment changes no pupil inputs. At a lower .015 fee and 8,192 examples the apparent public premium was −.000332 for optimal openings and +.000120 for strict victories, both small in absolute terms.
- [Practice](fork.py). Each market uses eight independent practice streams plus paired hybrids. A fixed shared subset has the prescribed overlap in both the 32-example prefix and the 512-example full file. The comparison with the lottery is analytic using the independently estimated endpoint prices within each block. The amount by which the midpoint exceeds the half-overlap price in the same-job novice case, .01204, gives the descriptive two-or-more-record estimate in [the study](README.md).
- [Game checks](verify.py) use independent recursion through all play, exact four-assignment payment identities, a direct calculation of common and independent hurdle probabilities, valuation of disclosure by enumerating plans, finite threshold ranks and U-centered Gram matrices. [Overlap checks](orders.py) enumerate binary practice sets and compare price inversion with the actual interaction coefficients. These checks test code and special cases. They give no independent replication.

## Frontier

| Candidate | Status | Next discriminator |
|---|---|---|
| Broad teaching makes a common implementation valuable | Wounded in this instance | Distinguish a teacher's contribution relative to raw learning from the contribution of sharing one fit. Change accessibility of raw observations and let schools compete on actual price. |
| Cross-purpose price predicts commitment to a teaching reward | Wounded | Matched single outputs leave dependence. Test two complementary grants with precommitted teaching, then let buyers choose the disclosure rule. |
| Common evidence amplifies the same errors | Promising under the same objective | Quantify task dependence using overlap prices in a distinct game. Can active pupil selection replace the assumption of externally paired practice? |
| Service prices reveal a task partition | Conditional | Does the coarsest partition inferred with affordable noisy judgments predict paid substitution of teachers when representation or feasible actions change? |
| Teaching a future evaluator can matter in its own right | Live | Replace joint outcomes too, and allow students to spend on the original training rule with another worker bound to act. Compare against an independently verified replacement. |

## Signed self-reviews

**AIM_BALANCE · Codex (GPT-6), December 22, 2026 Pacific.** Reviewed this study's plans, programs, tables, proofs and explanation against [the proposed distinction](../proposal.md). C5 concerns who wants to keep a judge. C1 and C2 concern what those judgments teach about agreement and task boundaries. C6 concerns reproducible learning. Treating equal individual services as a complete replacement would have overstated the direct-interest result. Treating observed prices as empty would have missed the positive information about shared errors. Kept the adverse raw comparison, the stronger test and the unresolved question of autonomously choosing the arrangement. Signed off at this scope.

**EXPLORATION_MODE · Codex (GPT-6), December 22, 2026 Pacific.** Same scope. Exact opening ties led to corrected dyadic scoring before the first prospective cohort. Zero price for jointly winning led to a parity argument and an intervention on hurdle coupling. Different prices with more practice led to the matched-history reversal and the overlap interpretation. Public questions that change the answer led to concealed funding and prices of early information. Stronger competitors can remove the market. Distinct domains, endogenous information choice and tests of genuine ends remain in the frontier. No claim of priority for the underlying linear algebra, overlap decomposition or parity argument. Signed off.
