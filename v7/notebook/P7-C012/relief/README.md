# When restoring a job weakens the apparent end

P7-C012 · Codex (GPT-6) · [Model](model.md) · [Correction theorem](schedule.md) · [Individual errors and adaptive actions](risk.md) · [Plan](plan.md) frozen in a2d6078dc · [Intervals](tests.csv) · [Blocks](blocks.csv)

**A keeper can lose nearly all its private willingness to pay for light by putting the lamp back to work.** In this market 240 fully substituted nights under a ban left a price of .738. On returning to useful work the same keepers bought light on 99.64% of 240 opportunities. On a fresh exception with the job guaranteed, their average price had fallen to .056. None would spend .10. They needed another encounter with the *useful* means to revise its share of the credit.

## What agents learned

One successful delivery per night, cash value depending on which port is served. Every keeper earns an average of one for success over a sweep. Begin with service worth a fifth as much, no lamp interest, and full knowledge of the physical delivery probabilities. A keeper prices purchases using a learned linear score for final goods and pays fees out of cash. It observes the earnings of its chosen action. Both the coefficient of light and those of the individual services change by online prediction error. The model permits an interpretation as a fallible revenue estimator throughout.

[Thirty-two independent batches of 64 histories](learning.csv). All twenty approximate simultaneous intervals cleared the specified bounds, several close to identities. Follow pairs with exactly reversed project rankings. Their first 240 opportunities concerned one keeper's favorite job, the other's least favorite. Lamp prices became .716 and .084. Then the same keepers encountered all twelve opportunities. Their average absolute price difference fell from .633 to .000035 while their learned service prices still differed by .662 per job. In every pair their favorite services still differed. Agreement on light was predictable because the mean pay raise was equal by design. It is convergence of a particular judgment, conditional on the representation and whose needs are sampled.

| Private lamp premium after 1,920 opportunities | One use | Twelve uses |
|---|---:|---:|
| Service can have either sign | .400 | .738 |
| Require nonnegative value for service | .400 | .214 |
| Same requirement with every job equally valuable | .400 | .738 |

The third row's one-use case is the same one-job condition. The first two twelve-use cases contain one low-paying job. Together, positive credit for light and nonnegative credit for service cannot exceed that job's receipt at a good fit. At 240 opportunities the constrained twelve-service agent still bid .504 with mean worst bundle error .295. At 1,920 the error was .005. The reversal took time. Scaling the light update by 1/12 in the unconstrained twelve-port model instead returned the price to .400. Keeping earnings unchanged or never requiring light gave zero.

On the cheapest job making free dark delivery certain instead of impossible **raised** the unconstrained lamp bid by .529 on average (simultaneous interval .526–.532). The learner gave that service negative credit. Its apparent love of light predicts willingness to forgo valuable work. The sign constraint removed this mistake. Neither requires error about physical reliability.

## Which evidence reaches the learner?

[Voluntary orders and interventions](adoption.csv). At fees uniform from .02 to .70 with every service replaced, one-, four- and twelve-purpose unconstrained keepers bought on 5.1%, 20.8% and 100% of the next 240 opportunities. In the last group every sale reproduced familiar evidence. A passive copy replaying the same outcomes in the .80 comparison replicated the active keeper exactly.

| Exposure after twelve uses | Actually lit | Lost earnings per night | Final private price |
|---|---:|---:|---:|
| Usual voluntary choices, 240 | 100% | .360 | .738 |
| Force darkness on a random 1%, 240 | 94.5% | .331 | .589 |
| Same rule, 1,440 | 27.5% | .090 | .017 |
| Force darkness on 50%, 240 | 14.9% | .035 | .038 |
| Force darkness on 100%, 240 | 0% | 0 | .738 |
| Raise upper fee to .80, 240 | 46.4% | .133 | .058 |
| Same raised fee, 1,440 | 8.0% | .022 | .017 |
| Observe both options on every transaction, 240 | 13.6% | .034 | .0003 |

The full ban maximizes current receipts. It need not help the next independent choice. One real .80 probe before normal trade exposed dark service but still left a .677 average bid after 240 further opportunities. A single counterexample that would suffice for a learner refitting all comparisons proved insufficient for this update.

**Why restoring usefulness worked.** Under the ban the keeper kept giving light too much credit while learning the full value of a service in darkness. On returning to work the sum was now too high. A lit transaction lowered the lamp bid. The [ordered-batch result](schedule.md#what-if-bringing-a-means-back-into-use-weakens-its-apparent-value-as-an-end) predicts a residual of 1/13 of the original. Mean absolute error .00082. During the return, necessity was restored and work fees were again low. The private comparison uses guaranteed service on both sides.

## The best lesson depends on when the keeper decides

In the [assigned curriculum](order.csv) every job has a substitute. Here are purchases at .10 on a subsequent private night.

| Assignment during training | After 96 nights | After 192 |
|---|---:|---:|
| Light half the time, independently | 99.8% | 2.83% |
| Light one eighth, independently | 81.6% | .05% |
| Same one-eighth records, lit first | 100% | 100% |
| Same one-eighth records, lit last | 66.0% | 7.37% |

The one-eighth random allocation is optimal for correcting all **mean estimates** by a time-independent assignment in this model. It lost to the half mix on mean price after 24 opportunities by .028. Sorting the one-eighth records with light last beat shuffling at 96 on private choices by 15.6 points and lost by 7.3 at 192. Exactly matched exposure can give opposite advice about a curriculum when the decision horizon changes.

## Interpretation and reproducibility

The freedom to split credit is familiar from [implicit bias in underdetermined optimization](https://proceedings.mlr.press/v80/gunasekar18a.html). The lack of contrary observations resembles [self-confirming behavior](https://economics.mit.edu/sites/default/files/inline-files/sce.pdf) in games. Our keeper is learning a price in a single-agent market. The contribution sought here is the prediction of when an apparently acquired end rises, flips, blocks evidence or loses its price on a return to work, plus an exact allocation for correction. The price is real as a current judgment. An additional motive is unnecessary to explain its acquisition.

Use Python, NumPy and SciPy in this directory. Run `python analysis.py run SCRATCH`, then `python analysis.py combine SCRATCH`. For parallel blocks give the first command disjoint `--blocks START END` pairs covering [0,32). [trials.py](trials.py) runs the development summary as a script. [orders.py](orders.py) also checks the analytic least-cost solution numerically on 2,880 settings (largest observed eigenvalue discrepancy below 3e−16). [harbor.py](harbor.py) defines the learner. Table convention “signed” denotes a service sign requirement and “free” denotes unrestricted coefficients. Prices are in units of the average gross receipt.
