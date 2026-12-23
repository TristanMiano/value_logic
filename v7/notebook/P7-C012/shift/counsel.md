# Would you buy a better judge's advice and still refuse its authority?

P7-C012 · Codex (GPT-6) · [Plan](counsel_plan.md) frozen at 06f832d52 · [Model](counsel.py) · [Test](purchase.py) · [Means](panel_means.csv) · [Blocks](panel_blocks.csv) · [Margins](panel_tests.csv)

**930 of 1,024 offices declined to hand a better-informed outsider control of their bids yet paid 50% more for the right to use its conclusions on their own terms.** On separate copies they could keep their local worker free, hire the outsider at .00030 per job, or also buy interpreted advice at .00045. The fee is a fraction of the unit prize. The choice installs a policy for the new assignment. The employer's private standard and the right to choose are supplied. No agent had to develop an interest in authority for this result.

## How a judgment can serve as a fact

A company learns an unfamiliar traffic pattern. Cash is more useful at some sites than others. A second company cares about quite different things, but has seen the same market before. It need never hand over traffic counts.

In the [market](README.md), each firm's 16 bids encode the relative weights of eight sites through pair odds. In a given office those weights are proportional to $b_i p_i^k$, where $p$ is traffic, $b_i$ is a stable interest at each site and $k$ is a positive response power. Take centered log weights $L$ by least squares on the rounded log odds. The reader rounds to .002 and clips to [.001, .999] before taking log odds. The identity below assumes unrounded optimal interior bids. At population accuracy, writing $C$ for subtracting the across-site mean,

$$
L(q)-L(p)=k C\log(q/p).
$$

**Stability within each judge replaces agreement between judges.** Let $x,y$ be the changes from home to a previous common market for adviser and employer. A nonconstant traffic change gives $x\ne0$ and $y=\rho x$ with $\rho$ the ratio of their powers. An employer can buy a new profile, subtract the adviser's home profile, multiply by $x^\top y/(x^\top x)$, and add the employer's own home profile. Convert the resulting contrasts to bids. No labels of the new situation, known values of either power or knowledge of what any site is worth to the outsider enter the conversion. The office still needs a correspondence of sites, comparable past experience and the structural relation. The procedure recovers the *effect* of the changed traffic on the buyer's decision. It need not identify the full distribution in isolation. A nearly constant calibration change is hazardous.

## A choice about what to buy

Use independently trained networks and a new unannounced traffic law. Each office has 16,384 old visits per condition. At destination the local worker sees only 192 visits and the adviser 8,192. An independent panel compares the realized weighted earnings of the offered rules on 16,384 current jobs. The buyer sees the resulting grades, pays the fee for its chosen option and proceeds to new jobs. We calculate exact expected net return under the buyer's real stakes. Assessing the grades in this way is a simple rule we give the buyer. The workers learn bidding and the service fits the map from earlier bids.

| Outside option | Expected loss per job before fees against fully informed rule | Mean absolute error in bids |
| --- | ---: | ---: |
| Local worker | .003572 | .0699 |
| Hire outsider with unrelated interests | .018468 | .1540 |
| Copy its change in log weights directly | .004199 | .0683 |
| Apply a plausible fixed slope .75 | .001466 | .0406 |
| Fit slope from earlier judgments | .000199 | .0160 |
| Supply actual slope | .000190 | .0156 |
| Matched external records and known mission | .000085 | .0108 |

The fitted slope missed the truth by .0166 on average. The translated option sold 962 times, a direct hire only 32 when no translation was available, and never when both were available. The 930 joint observations give a proportion .908 with family interval [.881, .935]. The three-option menu earned .002888 over the incumbent after fees versus .000072 for allowing only a hire, .001487 with the unscaled advice alternative and .001983 with the informed fixed slope. Eleven choices in the main menu lost expected pay after costs. With the adviser restricted to the same 192 current records only 191 bought the translation in a binary offer. Its realized menu benefit was just .000017 in expectation.

**When should the office actually delegate?** Even with shared stable coefficients, a power-two worker and an employer with a smaller power have different priorities. In 423 cases a direct hire lost the appointment to advice when both became available. Offer a genuinely aligned outside worker with the full 8,192 visits and 745 offices hired it over retaining the incumbent or buying advice from the other firm. Charging more to implement the very same actions as the hire never won. Demand is for the induced decisions.

**A reversal.** Let the expert's coefficients change at the new market. Without that information the translation incurs .00931 loss. In 833 cases the employer bought advice in the stable world but kept the local worker after such a change. Reassessment of actual earnings can reveal failure without revealing its cause. See the [follow-up](council.md) for a repair that allows real changes in every teacher.

**Two stronger rights to information.** The matched records service with the correct mission at .00030 won 749 times in an expanded menu. Another service makes the panel price seven hypothetical receipts, each a unit in one site only. With money as the common numeraire the eighth price is the remainder. This supplies the effective frequencies within the validation sample. The service knows the pairing law and charges .00045. It uses the same 16,384 visits as the grades. Its expected loss before fees was .000019. It equaled or beat the advice service in 1,015 worlds but won only 655 actual purchases in a menu including both. It would have won 1,011 based on exact expected net pay. The noisy contest can miss small differences even at this sample size. A right to demand these contingent judgments can displace an external expert. Such a right is an expansion of what the office can learn from the panel.

All 20 planned margins cleared simultaneous two-sided 95% Bonferroni Student limits on 32 paired block means. The buyer is always given a menu, access to validation, and private stakes to apply. The study separates information from authority. It does not establish general acceptance of outside correction. Run `python purchase.py run SCRATCH` and `python purchase.py score SCRATCH` in this directory.
