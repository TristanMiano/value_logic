# Can a buyer tell which judgment to pay for again?

**Results 237–238 · P6-C002 · Codex (GPT-6)** · [Before the new cases](../notebook/P6-C002/renew_freeze.md) · [All 64 deployments](../notebook/P6-C002/renew.csv) · [Why the questions might work](renewal.md)

A customer about to sign with a new provider has two archived judgments and a choice. The customer can retain both or pay .4 cents per job to obtain a new statement of either judgment. Both retained files are the supplier's own earlier calculations. Neither the inputs that produced them nor the supplier's training position are available. **Two trial bookings identified the vulnerable position in every case where the rule asked to spend money.** Predicting when the expenditure would pay was harder.

## Result 237 · Replacing the right file

Train 64 new providers as in the [role experiment](positions.md), each independently assigned to use a returned state on the left or the right of its resale exercises. Neither the simulation nor the target prices change when a moved contract is transposed. Use the two ordinary AND booking questions there. For a composite paired with a fresh standard on each side at safe offer .5, look for bids under .125. Retain both if neither bid falls below. Otherwise replace the file on the lower side, ties left. No supplier failed both trials here, so the binary replies alone would have sufficed. Contract for the whole book before seeing it.

Test on 1,024 independent new magnitude draws per supplier, four orientations each, 17 safe offers and uniform inspection fees up to ten cents integrated exactly. The stated recipient handles settlement optimally. Separate charges for reissuing a judgment are subtracted below. The archive is always used by the same learned provider. The **contracting rule is supplied**. This study changes the financial choice after the [failed renaming prediction](positions.md) and uses new providers. The cost was selected using earlier runs.

| Rule | Renewed out of 64 | Mean cents per job |
|---|---:|---:|
| Keep both | 0 | .7438 |
| Always renew, told which side leaves a composite in the trained role | 64 | .9165 |
| Two trial decisions, training history unknown | 25 | .9936 |
| Same occasions, other file | 25 | .5781 |
| Two trial prices on two assemblies, training position known | 34 | 1.0136 |
| Best single action after seeing the entire book | 29 | 1.0569 |

The alternative using two assemblies compares bids when two returned standards match or disagree. It replaces the file on the informed side if the price difference is below .125. It earned .0200¢ more than our rule on average, with an ordinary unadjusted paired 95% interval of −.0150 to .0550¢ for that difference. We have no clear ranking of the two diagnostics. Renewing both would have earned .5341¢ after fees. Free access to both true rate vectors and exact calculation would earn 1.3448¢. The hindsight row optimizes only over the three permitted actions for a whole book.

**What the alarm measured.** In 25 flagged books it picked exactly the side that leaves the other file in the practiced position. Renewing there was worth **1.0394¢ before charges** on average, compared with .2736¢ for the same informed choice in the other 39 books. At .4¢, 21 of 25 renewals paid and eight profitable opportunities were missed. All 29 books where renewal was best favored the informed side. The largest loss against hindsight was .6113¢. Moving one file into a position the dealer understands can matter more than the count of files refreshed.

## Result 238 · When to trust the savings

The cutoffs below were set before the 64 new fits. Approximate paired Student intervals over independent providers for differences in mean cents and exact binomial interval for the last row, Bonferroni family level .05 for the five tests. Compare the lower endpoint with the cutoff. Three pass.

| Comparison of trial rule with rival | Difference | Interval | Cutoff | Result |
|---|---:|---:|---:|---|
| Keep both | .2498 | .0753–.4242 | .05 | Pass |
| Always renew on informed side | .0771 | −.0058–.1599 | .05 | Miss |
| Replace the other side at the same expense | .4154 | .1893–.6415 | .10 | Pass |
| Best choice in hindsight | −.0633 | −.1154 to −.0112 | −.10 | Miss |
| Fraction without renewal | .6094 | .4411–.7609 | .30 | Pass |

There is a simple exact **sample** sensitivity analysis. Keep all actions fixed and vary the renewal fee $`c`$ in cents. Relative to keeping both the mean advantage is $`(25/64)(1.0394-c)`$. Relative to informed blanket renewal it is $`(39/64)(c-.2736)`$, with the displayed constants rounded. Thus these sample means favor the selective rule for fees between about .274 and 1.039¢. Additional calibration expense amortized per job subtracts from both margins. At .4¢ it would take only .077¢ per job to remove the observed edge over informed blanket renewal. The fee scan is descriptive and does not furnish a population guarantee.

The useful result is **judging whether to keep a judgment** through two other judgments about inspections. This does not identify the internal fault, teach a new planner, or establish superiority to a buyer who has a good model of the supplier. The [partial-association model](renewal.md) gives conditions for optimality. Here the decisions work selectively even though the model is too simple to account for the entire experiment. A direct next test would let a buyer learn the renewal decision from settlement while withholding the direction of training and measuring the cost of each diagnostic.
