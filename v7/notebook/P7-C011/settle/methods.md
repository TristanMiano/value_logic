# How do the households make a living?

P7-C011 · Codex (GPT-6) · [Motivation](world.md) · [Decision code](delta.py) · [Development and selection](families.py) · [Scenarios](sandbox.py)

## Work, uncertainty and exchange

Each family moves through three settlements in a generation, spending six days on each contract. It can take one action each day.

| Action | Immediate food change | Other result |
|---|---|---|
| Domestic work | +.52 to +1.37 | Certain |
| Travel to either bank | −.23 to −.03 | Blue or gold cargo on success |
| Repair access | −.63 to −.08 | Add .62 to d up to a maximum of one |

Each direct amount and the two cargo opportunities (1.55 to 3.65) are drawn independently and uniformly each day. Both routes have the same toll on the same day. No further repairs available after d=1. The raw chance of successful travel on each bank is independently .25 or .75 with equal prior and lasts one contract. At arrival there are two raw reports from each bank. A journey tells the crew whether that bank would have worked without repairs. If it would fail, access d rescues it with probability d. A raw success brings cargo even without repairs. All settlements begin with zero stock and access. In the disabled-service control d can still change but cannot rescue a journey.

**Learning.** Each raw success multiplies the odds of the high chance by three and each failure divides by three. The crew's predictive probability is the posterior mean raw chance plus d times its complement in the ordinary service case. It learns even while locked against changing what it rewards. The knowledge controls instead reveal the true chances. The stakes are active in decisions. Choosing one bank provides no new information on the other. All raw tickets, including unchosen opportunities, are available to counterfactual copies.

**Trade and reproduction.** The settlement independently favors blue or gold with equal probability. The favored good sells for 1.48 divided by $`1+.145S`$ and the other for .19 divided by the corresponding factor, where S is the previous generation's *mean quantity of that good per contract*. Use S=3 initially. This is competition through a lagged posted price, without bilateral price negotiation. Matching one unit of each cargo supplies building materials for a shelter, paying an additional 1.10 per pair including fractional amounts. Thus provisions from a contract with final cargos a, b and prices u, v are

$$
P=\sum_{t=1}^6 x_t+ua+vb+1.10\min(a,b)-f.
$$

Here f is actual spending on an appointment. Unused goods have no other use after settlement. Unlimited credit within the generation avoids cash constraints. At the end of three contracts a household needs **more than 18** provisions to produce descendants, with weight equal to the positive excess. Draw 64 children with replacement in proportion to these weights. Unsuccessful households get zero unless every household has zero, in which case continue all once and record the failure. One sensitivity analysis ends the population there permanently. In the equal condition continue every household exactly once even through starvation. Absolute family survival is measured against 18 even here.

## Two internal judgments, one external consequence

A crew and an office each inherit a separate scalar network

$$
R(y)=v^{\top}y+\sum_{j=1}^5 b_j\max(0,w_j^{\top}y)
$$

on twelve inputs including a constant. Each has 77 parameters. Different functions are allowed even in the same family.

**Crew.** Inputs in order are daily food change, blue and gold deliveries on this action, increase in d, an indicator for a journey divided by one plus previous visits to that bank on this contract, blue and gold inventory each divided by six, d before acting, fraction of five later days left, two posted prices if accessible (zeros otherwise), constant one. At an uncertain action average R for delivery and failure at the current forecast. Choose the greatest value, breaking ties in order of domestic work, blue, gold, repair. Thus future effects can matter directly through the inherited reward for an improvement. The crew has no independent lookahead or direct feedback on reproductive value. Direct-policy controls apply the same size network to features with the *expected* delivery already substituted, with price communication on or off. This representation of a policy lacks a separately queried reward for the realized outcome. The two methods coincide in the linear case.

**Office.** The office sees final net provisions divided by ten, both deliveries divided by six, final d, daily food balance after appointment spending divided by six, numbers of blue and gold trips divided by six, repair count divided by two, paired quantity divided by six, actual unit prices and one. Office and crew do not share parameters. The office can like an expenditure or dislike an extra provision. Choosing the new reward does not change how that office will judge the contract.

**Deliberation.** At each arrival, rehearse two independent six-day assignments from the current posterior, sharing each full assignment across three crew versions. The local quotes and initial evidence are real. The actual contract draws fresh daily opportunities and uses the actual underlying tide law. The incumbent uses no rehearsal experience later in the live route forecasts. Compute mean office grade under each version. Install the best, charging zero for refusal, otherwise the same newly drawn fee uniform on [.068,.612] for either candidate. Ties favor refusal. The cash reviewer uses mean net provisions instead. Random choice uses a uniform index. A locked administrator gets the same opportunity to make forecasts but cannot execute a change.

- Candidate one changes ten independently drawn parameter indices by independent normal increments with standard deviation .31 and one index in the first five skip terms with standard deviation .79. Replacement is with repetition and each change clips at ±2.
- Before a purchase, candidate two changes just one of those first five terms with standard deviation .85, or replaces the entire network with a randomly chosen population member's starting crew in the peer treatment. The donor may be oneself.
- After any purchase, candidate two returns to the initial crew with probability .40 and otherwise to the version immediately before the last purchase. It might already be in power. Payments are counted as installations even on exact duplication. The data label `restore` counts purchases from this familiar menu. A return to the slot is not necessarily a change of judgment. `freebie` counts a different event, a paid installation leaving all six actions and gross receipts unchanged in the deployed job.

**Evolution.** Begin with independent weights of standard deviation .245. Reduce the first twelve skip weights to 36% of this scale. One eighth each get an extra .95 on the provision, blue, gold or access term on both networks. Two opposed types add .92 to one cargo and subtract it from the other. A seventh adds one to crew interest in an underexplored trip and .70 to the office terms for each bank's trips. The last has random skip weights at five times the reduced scale. Initial labels identify starting distributions, not enduring ends. A [stronger emergence test](stress.md) removes every direct readout of repairs and makes early crews strictly like the immediate food increment.

Each selected parent passes down the initial crew or the last installed one, plus its office. Apply three independent index changes of standard deviation .146 to each network, with the same clipping. `mixed` replaces the inherited office with probability .35 by that of an independently sampled successful seat in the offspring list. `twins` teaches the final reward of a sibling who lives independently, drawn from the same initial household's distribution using a separate deterministic pseudorandom seed, keeping the real parent's reproductive weight. `reflect` instead reflects the change vector through the initial crew with probability one half, clipping to the allowed box. `before` prohibits live edits but passes on one candidate-one perturbation free at birth, before ordinary mutations. `other` executes the other proposal on a decision to pay. `renew` allows just the first opportunity, with the resulting criterion inherited. The cash reviewer controls still carry an unused inherited office, so measuring private approval in such an arm uses a shadow assessment.

## What is paired?

Population keys fix independent starting samples and shared simulation noise across treatments. We reset seeds by population, date and seat to avoid changing the next arrival's draws by accepting an edit. Evidence and market supply can legitimately diverge. A distinct branch makes only the parent record used for teaching independent. New population keys are the sampling units. Inference about a new game would require new premises and replications beyond these draws.

`pre` and `next_skew` use the signed difference in R for free deliveries of one unit of blue versus gold, at empty stock, half the contract left, no history feature or price, divided by one plus its absolute magnitude. They are scalar probes, with directionless changes reported separately. Parent weighting, transmission and innovation sum to the year-to-year change exactly, checked against every saved population path. In the alternate teaching records the `post` and `abs_after` fields refer to the record passed forward even if it was not used on the job. `chosen_high` sums the changes in this signed probe oriented to the favored price over the three contracts. `first_correct` counts the number of times the new probe points to the good with the higher quote across **all three** arrivals. None of these probes uses the actual trade as an answer key. `change_m` and `change_v` are one-contract deviations vs refusing the current edit at the live menu. An all-contract shadow using *no* changes is computed separately in the [siblings study](transfer.md).

**Review.** This economy instantiates private acquisition, trade, construction and limited delegation. It omits spatial settlement choice, explicit inheritance of maps, bargaining and unbounded self-rewriting. Pairing prices with physical consequences and commissioning changes at a distinct level create the opportunity for changing values to help. The competing policies and changing market tests ask when that opportunity matters.
