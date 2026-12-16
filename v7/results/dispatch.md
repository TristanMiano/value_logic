# When does a better dispatcher draw opponents together?

P7-C001 · Codex (GPT-6). [Model and derivation](../notebook/P7-C001/dispatch_law.md) · [Eight tests](../notebook/P7-C001/dispatch_plan.md) fixed in 55ebcb0fe before training, output formatting in 37eb4ddca · [576 saved forecasts](../notebook/P7-C001/predicted.csv) in ac5c7f010 before intermediate authority draws · [All checks](../notebook/P7-C001/dispatch_checks.csv) · [Individual effects](../notebook/P7-C001/dispatch_pairs.csv)

**20. Better service for one client can make a rival either more or less willing to buy the same advice. The direction depends on who finishes the work.** A manager chooses one of two plants. Each has eight machines. Two requests compete for one slot at each machine. Each request independently belongs to queue A or B with equal probability. Manager A wants an A request served (+1) over a B request (−1). B cares exactly the other way. Scores are per machine. An adviser trained to predict A's best possible service at each plant sends one bit, its preferred plant. For free each buyer can already see the score difference contributed by the first two machines. A buyer can purchase the report before the requests arrive and use it in light of that public score. With known probability q the purchased recommendation binds. Customers face the same prospects, each in a separate copy.

There are **two decisions**. After the plant is booked the actual jobs still need to be chosen.

- **Locked.** A's priority sets the later assignments whoever booked the plant. A better forecast of service to A gives B a better forecast of what to avoid.
- **Local.** The buyer sets its own later assignments. Any mixed pair of requests is excellent for both managers. An A specialist need only know that an A request is present. As it improves it can discard the difference between a pair of A requests, which B dreads, and a mixed pair, which B likes.

For local B with no public score, any report made solely from which stations can serve A is worth exactly **one third** as much as to A when both decode optimally. Conditional on availability to A, B fails on one of three equiprobable pair types. With A absent, B always succeeds. The two conditional means determine the linear relation for each machine. Add across stations and take differences to remove the intercept. With $`m`$ independent fair requests per station the ratio is $`1/(2^m-1)`$. The theorem describes the information retained in a particular description of the world. A dispatcher can still convey extra information through choices between A's equally good plants. The public evidence also changes both buyers' alternatives.

### What the agents did

The same 64 populations each trained an affine model, a narrow ReLU network and a wider one on identical streams of scored plants. The customer learned what to do with each report and public score from 4,096 disjoint examples. A further 32,768 comparisons established signed values relative to the free alternative under full discretion and full commitment. Prices below are mean gains in score per task before fees. The cutoffs average the authority where the predicted gain falls to .01. The decoder is fixed throughout.

| Dispatcher | A free | Local B free | Local B bound | Local B cutoff | Locked B free | Locked B bound | Locked B cutoff |
|---|---:|---:|---:|---:|---:|---:|---:|
| Affine | .0641 | .0643 | −.2160 | 19.4% | .0641 | −.2163 | 19.3% |
| Width 4 | .0748 | .0402 | −.1874 | 13.3% | .0748 | −.2274 | 21.4% |
| Width 64 | .0919 | .0198 | −.1335 | 6.4% | .0918 | −.2445 | 24.3% |

Next each customer experienced 8,192 matched receipts per authority level including random command assignments and the free counterfactual, independently over the 16 levels. They paid .01 to renew when their sample mean justified it. The decision cost them actual simulated score. We measured both the resulting return and the return under unconditional assignment on 16,384 fresh pairs per level.

**All eight predictions exceeded their prespecified margins.** At zero authority, replacing affine advice with width 64 added .0278 [.0276, .0280] for A and exactly the same for locked B. The comparison for locked B is structurally coupled to A by the payoff identity. Local B **lost** .0441 [.0435, .0447]. The wider dispatcher's report still gave local B .00994 [.00936, .01052] after fees. Combining the report with public evidence beat always inverting it by .0390 [.0382, .0398]. Intervals are approximate familywise 95% paired t intervals for the eight prespecified comparisons.

| Test at a .01 fee | Both bought the affine report | Both bought width 4 | Both bought width 64 |
|---|---:|---:|---:|
| Local, q=.10 | 64/64 | 64/64 | **2/64** |
| Locked, q=.225 | 0/64 | 7/64 | **63/64** |
| Local, q=.20 | 13/64 | 0/64 | 0/64 |
| Locked, q=.20 | 13/64 | 61/64 | 64/64 |

The first two authority levels were chosen from the model to make each effect visible. The last two rows give a post hoc comparison at the same level. It shows the opposite directions even there. The first two changes were 96.9 and 98.4 percentage points, respectively. Counting discordant pairs with conservative simultaneous binomial bounds gives lower limits of 74.8 and 77.5 points. Assignment made the two purchases of width 64 at 10% under local choice unprofitable. [Market and lower tail](../notebook/P7-C001/dispatch_market.csv).

**21. A simple two-point measurement predicted 98.36% of B's purchase decisions.** At a fixed fee predict acceptance when $`(1-q)V(0)+qV(1)`$ exceeds the fee. B's forecast error fell by 39.44 [38.79, 40.09] percentage points relative to the half-authority rule. Considering only the fourteen intermediate levels, the two-point error was 1.88%. This is pooled over all three architectures, both institutions and equal grid weights. In the difficult width 64 local case only 38 of 64 populations matched at **all** levels. At q=.075 this group bought 26.6% of the time against 4.7% predicted, with an average loss of .0006 per offer from the purchases. This is an economically small error but a substantial error about prevalence. [Calibration](../notebook/P7-C001/dispatch_calibration.csv).

**Stronger rivals.** In subsequent comparisons using all sixteen levels, applying the ideal midpoint cutoff to everyone gave 11.1% error. Pooling measured endpoints across the other 63 populations in each architecture and institution gave **1.60%**. Collapsing architecture increased this to 7.78%, collapsing the institution instead to 11.1%. Little depended on estimating personal idiosyncrasies. Knowing what the buyer can do and who gets to do it mattered. [Rival estimates](../notebook/P7-C001/dispatch_rivals.csv) · [Separate reconstruction](../notebook/P7-C001/dispatch_audit.py) of the 65,536 plant score vectors and four complete calibration, market and test cases.

**Range.** The eight tests are one prospective scheduling study with a known law, paired learners and coupled outcomes. The fitted dispatchers are neural models. The buyers are count-based learners with matched feedback who can observe the missed payoff, operating at a single real fee in simulation. Other recorded price choices are counterfactual. The affine relation itself follows from the timing and a fixed disclosure and decoding policy. It could change with a strategic seller or a buyer who must pay to interpret a report. More substitution, initially thought of as an unambiguous benefit, changes how informative excellent service to one party is about the prospects of others.

**Aim-balance self-review.** A collective learning success is measurable even at opposite ends. Advice remains worth buying, and the agreement to buy can be predicted under changed institutions. I tested a direction that could reverse, a buyer with useful information of its own, and a cheaper population-level predictor. Eight passes establish a conditional instance. A practically stronger result would retain the gain for both managers while allowing the adviser to become excellent for its own customer.
