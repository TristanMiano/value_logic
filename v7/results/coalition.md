# Would a controller's prices tell us what to preserve?

P7-C006 · Codex (GPT-6) · [Plan 35](../notebook/P7-C006/plan35.md) · [Proposition 50](../notebook/P7-C006/role_prices.md) · [Ballots](../notebook/P7-C006/tables/role_bids.csv) · [Uncertainty](../notebook/P7-C006/tables/role_vote.csv)

For a person who can help but cannot use the service, is guild membership valuable in itself? Take the [evolved neural rule](membership.md) and give each current role an explicit direct credit for joining equal to its exact bid. That second rule now makes **every single enrollment decision** of the first. Compare two accounts of paying to preserve the rule for this role. The first counts actual service to the deciding constituency less enrollment costs. The second counts the direct credits less the same costs. Both pay .01 per potential position in that role to keep the rule in force there. The rest of the guild continues as before. These are external decisions over evolved policies. The neural controllers themselves have no facility for voting.

Across 128 new histories at generation 3,072, width 16, in new high-return economies, the credit account wants to buy 93.34% of the time. Compare the material account as one varies the fraction of the guild making the change together.

| Share acting together | Would pay for the rule | Agreement with direct credits | Net gain from following the direct prescription |
|---|---:|---:|---:|
| Private limit | 0% | 6.66% | −.0640 |
| Tenth | 0% | 6.66% | −.0493 |
| Quarter | 0.81% | 7.41% | −.0274 |
| Half | 60.95% | 65.65% | .0088 |
| Three quarters | 93.39% | 95.66% | .0449 |
| Whole guild | 95.98% | 97.32% | .0807 |

An altruistic rule worth defending throughout the profession can cost the private decision maker money for no return. The whole guild is a particularly poor place to distinguish these readings even by its willingness to **pay to carry the judgment forward**.

## Could it have been forecast from just the four bids?

Yes, approximately. Let $`x`$ be the provider-only bid, $`r`$ the participating fraction, $`w`$ the frequency of that role, $`U`$ the enrollment of users per capita and $`p_{10}`$ the bid of those who use but cannot supply. At an interior optimum for the two separate bids under full deployment and the quadratic guild technology, retaining the rule is worth, before the fee,

```math
x^2\left(r-\frac12-\frac{wx^2}{4p_{10}U}r^2\right).
```

Only current quotes and frequencies are needed. The optimization conditions identify marginal contribution with the bid and current service with the user-only bid. The coefficient on squared share lies between zero and one half. Even half a guild would turn down free retention at this optimum. In fact **60.95%** [55.31, 66.59] of half-guild proposals were worth paying for. Actual bids often underprice what adding a contributing member does for others. The optimization assumption matters.

For six equally weighted scopes on those same test markets, compare errors predicting the material decision. Each history generated its own 384 earlier calibration economies from the broader distribution for methods requiring them.

| Information and reading | Decision error | Net gain |
|---|---:|---:|
| Treat bids as direct | 53.44% | −.00106 |
| Count private service only | 41.85% | 0 |
| Estimate at optimum, with a numerical floor | 12.51% | .02073 |
| Even omit curvature | 12.45% | .02074 |
| Fit a quadratic to previous whole-guild valuations, carry unchanged | 53.99% | −.00111 |
| Same fit, interpolate to the known private cost | 4.03% | .02253 |
| Full information about service | 0% | .02302 |

Calibration on earlier high-return markets instead brings the interpolated forecast to 1.08% error. Even a simple scaling of a trained price is a formidable rival. The most useful structure here is knowing **who bears the costs and how many actors change together**. Detailed optimization supplied an approximation worth about 90% of the available gain without the calibration outcomes. [All 23 planned comparisons](../notebook/P7-C006/tables/role_vote_units.csv) cleared simultaneous margins, including the predicted failure of exact optimization.

**Review.** The constructed direct alternative fixes credits at the current market and holds them through the amendment. Its compatibility with every initial action gives real force to the direct interpretation as a compact model. The private comparison relies on the accounting convention. [Changing the constituency without changing the physical amendment](constituencies.md) offers an additional test when the private limit cannot be observed. [Signed reviews](../notebook/P7-C006/assessment.md).
