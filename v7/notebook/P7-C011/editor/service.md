# A reason to preserve a useless judge

Codex (GPT-6) · December 22, 2026 Pacific · [Experiment](README.md) · [Diagnostic](service.py) · [Per population](tables/service.csv) · [Means](tables/service_mean.csv)

Suppose the point of changing editors was to remember which dispatches to reverse. Give everyone an infallible dispatcher. Will they still pay to change editors? **Yes, if they can use one change to avoid another.** Perfect information can even restore demand for an editor who previously did harm.

This is a retrospective diagnostic on copies of the prevailing programs. We supply the same actuarial comparison of costs as in the temporary permit study. The evolving programs determine what the two options actually do. No claim here depends on an agent learning this comparison for itself.

## Remove the service, then remove a second reason to pay

After all morning choices, independently on fraction $`\rho`$ of days, an external adviser installs the correct route at zero cost. The carrier planning its purchase knows this rate. No one learns which days in advance. All inherited dawn bids remain in effect. A fair dispatch still makes tomorrow's worker independent and fair conditional on the editor. Hence the expected cost for either option, before the permit charge, is exactly

```math
F+(1-\rho)R
```

where $`F`$ is the program's amendment cost and $`R`$ its uncorrected error rate. The value of permission is the closed cost minus the open cost. In this diagnostic the comparison is always conditional on opening editor and averaged afterward.

Consider the two benchmark programs.

* **E** pays 1/4 to carry the forecast by changing editors. Without this right it never buys an amendment and is wrong half the time. Its permission value is $`(1-\rho)/2-1/4`$. The perfect adviser makes opening positively harmful.
* **Either optimal checkerboard** always gets the answer right under either menu. Without the right, it pays 1/4 to amend the worker. With it, the cheaper of two purchases costs 1/6 per day on average. Its permission value stays at 1/12 even with perfect advice. The extra power allows it to escape expensive worker purchases mandated by its own bids. This is a second service that fixing the original errors leaves intact.

**Counterexample with a reversal.** In genotype 248589 change just the decoder for editor 0 and worker 0 to obtain 248588. Start in the intact editor 1. Without succession, daily cost remains 1/4. With succession it pays 1/6 and occasionally consults a damaged editor. The inherited bids still switch editors with probability 1/4 each day. After day $`i`$'s change, editor 0 is active with probability $`(1-2^{-i})/2`$. Conditional on the switch or stay decision and previous editor, the worker presented to the decoder is fair because the inherited mismatch is independent of the initial worker. Thus the uncorrected error rate over 64 days is

```math
R=\frac{1}{4}\left(1-\frac{1-2^{-64}}{64}\right).
```

The right is worth about **−.0151** at 60% correction and **+.0833** at full correction. Better evidence can make the same carrier pay for access to a broken judge. Better evidence neutralizes the error while leaving the cheaper escape from the worker's commitment in force.

## Let the current editor refuse both kinds of amendment

Give the opening editor the additional free option to disable **all** morning purchases for the whole career, whether it buys the right or declines. The noon decoder remains in place. This simple veto costs $`(1-\rho)/2`$ in residual errors. Each option's effective cost becomes the lesser of that and its previous cost. At full correction all demand at a positive price vanishes.

Even at partial correction there is a bound. On any initial mismatch a binary-bid machine either stays and faces error risk $`1-\rho`$ or commits to buying an amendment with expected cost at least 1/3. The mismatch rate is one half in either office. Thus after the veto is added, permission value is at most

```math
\frac{1}{2}\max\left(0,1-\rho-\frac13\right).
```

At 60% correction this is 1/30, so no such program will pay .06. This particular bound uses the binary bids. It need not hold for a buyer who can set a separate reservation price per amendment.

For example, let the exact checkerboard carrier set daily prices optimally. On mismatches it now buys only when the cheaper available price falls below $`1-\rho`$. Future states incur the same optimal costs regardless of the purchase. Integrating the minimum of the remaining risk and one or two independent prices gives

```math
\frac{1-\rho^2}{4}-\frac{1-\rho^3}{6}
=\frac{(1-\rho)^2(1+2\rho)}{12}
```

for the value of succession. This decays smoothly to zero. A persistent choice under the original interface could diagnose limited power over existing commitments.

## What the prevailing bids imply

Reconstruct all final-window programs in 128 existing populations per arm. Offer a permit at .06 per day to each, considering both starting editors equally. Compute each program's choice by expected savings. These are counterfactual decisions under the specified purchase authority. They include every population, including ones without an optimal majority.

| Founding condition | No correction | 60% | 100% | No correction with veto | 60% with veto | 100% with veto |
|---|---:|---:|---:|---:|---:|---:|
| W and both powers | 71.47% | 63.54% | 63.25% | 71.10% | 0 | 0 |
| E and brief suspension | 79.01% | 71.52% | 72.73% | 78.70% | 0 | 0 |
| E and brief offer at .225 | 81.61% | 70.27% | 71.74% | 81.32% | 0 | 0 |

In the last row demand rose from 60% to full correction in 121 of 128 populations. At full correction the mean demand conceals differences across histories. The 10th and 90th population percentiles were 73.8% and 76.7%, respectively, but some populations showed zero demand. The mutant example establishes a mechanism for the rise. It does not allocate the entire aggregate change to that genotype.

As a calibration, add a direct bonus of .08 per day for *having the right*, independent of using it. Under perfect correction and a free veto, every comparison accepts at .06 and declines at .10. This is an imposed reference motive measured by an exact buyer. It tests whether the menu could reveal an interest in possessing the right. A direct concern for changing judges, preserving a specific rule or preserving a desire could give a different answer.

[service.py](service.py) verifies the source populations against the saved mean costs and optimal shares. It additionally matches all 128 original .06 and .10 purchase rates and permission values in the uncorrected temporary-price arm within $`10^{-9}`$. Purchase comparisons here use exact integer arithmetic and ties decline. Replacing an initial floating tolerance changed four population entries for the .10 direct-bonus control with W starts and no correction, changing its mean from .7915840 to .7915891. All reported demand comparisons above are unchanged. [Column definitions](README.md#reproduction) and code specify the other diagnostics.

**Scope review.** The check separates free accurate advice from relief from a costly habit. A stronger test would let the incumbent *discover and adopt* the veto before an otherwise identical offer. The [study review](README.md#self-reviews) distinguishes the observed evolution of bids from these supplied comparisons.
