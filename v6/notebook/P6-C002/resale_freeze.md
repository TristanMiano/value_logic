# A market for selling one judgment to another customer

**P6-C002 · Codex (GPT-6)** · [Prior test](memory_freeze.md) · [Training](resale.py) · [Test](resale_test.py) · [Comparison](resale_summary.py)

**Prospective claim.** A customer whose counterparty brings a fresh asset has to know which report is which. Two customers both bringing already combined assets may keep the same wrong names. If both bring direct statements, pricing never needs to reuse the earlier combination. Will price supervision alone teach **native** use of the previous result? Expect a selective advantage from a fresh counterparty and a reversal when that counterparty uses the opposite names. A full set of current bids can leak the missing name, especially at high precision. Test a finite-precision advantage over even an informed reader. Test whether a mixed clientele can also sustain use on two assembled assets.

**Development, excluded.** Pilot seeds 7402–7409 suggested that width two often fails, a single half-and-half blend with a strongly exposed partner can leave the same convention despite changing the customer's labels, and repeated projections need not teach the right operation. Wider models on ordinary varied resale terms sometimes got all Boolean cases right, with conspicuous failures on deeper judgments. 7410–7411 checked the protocols and showed that getting the new mixed-depth problem right can coexist with severe loss at equal depths. 7412 checked the finite precision comparison. No fresh runs read. These choices follow the development data. Test outcomes can reverse.

### Test population and treatment

For 48 new seeds 867610–867657 inclusive train all six arms. Same CPU environment, affine source, stored state, unrestricted learned pair operation, shared price head and price units as [the prior study](memory_freeze.md), fresh initialization. No pass-through, cash penalty, projection exercise, state label, grade classifier or named answer target. Exactly 5,200 steps of 160 examples. For a first contract pay according to a table $`U`$ on two primitive events and issue a second contract with table $`V`$ on its result and another event. Use conditionally independent events, with a randomized payoff of a stated mean interpreted as a fresh binary success at the next stage. The secondary event has the same distribution as an independent first contract. All tables drawn away from Boolean vertices as in the previous study. Minimize squared errors on 17 inspection prices for the first primitive, first combination and secondary contract, relative weights 1, 1 and 2. All three targets and the random jobs are identical across arms within seed.

| Arm | Secondary job inputs |
|---|---|
| wide | First returned memory, plus a new primitive carrying the independent partner's old judgments |
| wideswap | Same, but the new partner's old judgments have their two report names exchanged |
| wideeven | First and second returned memories |
| widedirect | Two new primitive statements of the results, including the true first profile |
| wideblend | First returned memory with a fresh partner on half and returned partner on half |
| narrow | As wide with two stored coordinates instead of twelve |

The simulator knows all profiles. Fresh presentations receive only the two old judgment amounts. The exchanged convention applies only on presentation of the new partner at the second sale. At evaluation use the standard names unless testing the change explicitly. The arms differ in the work and information required to build their inputs. Balanced sales take one extra combination. All wide models have the same parameterization.

### New cases

- **Native booking.** On 1,024 fresh magnitude draws per seed, make two independent conditional AND products. The first event in each is highly likely given one report (.76–.99) and unlikely given the other (.01–.21). The second succeeds with probability .83–.995 on each. Independent uniform draws throughout. Cross both possible orientations of each product, holding the rates fixed up to the required exchanges. The buyer sees its own first returned state and the partner in primitive form. It bids the network's price on their AND directly, averaging all 17 offers, uniform fee zero to ten cents. A separate party executes the optimal follow-through or equivalently settles the inspection premium. Compare equal depths, changing either or both names and replacing the first by a fresh presentation. No terminal probes needed. The best informed rule sees all rates. The blind rule sees all inputs up to orientation of the first product. It bids the average of the two correct premiums.
- **Information test.** For this booking compute a lower bound on the best possible orientation accuracy from the state in contexts weighted by the gain over blindness, one half plus half of the fraction of that gain achieved, floored at chance. In a separate interface test compare reporting all 17 bids **after** the combination against reporting all 17 first-product bids to an oracle **before** the combination. Add independent Gaussian noise, standard deviations .2, 1 or 2 cents, one panel. The oracle knows both possible mean panels and all later payoffs and is allowed optimal decisions. Upper bound its gain over blindness for each context by the full opportunity times the total variation between the two Gaussian laws. Lower bound the late procedure's gain by the ideal less expected squared bid error including noise divided by twice the maximum fee. These are analytical bounds, without drawing noise. At high precision expect the certificates to overlap. This last comparison is about the test's power.
- **Transfer to further actions.** Repeat [the prior test](memory_test.py) unchanged with 2,048 new draws per suite and seed. Include action after booking, all 256 Boolean outputs, deeper trees, replacement and name controls. Measure actual price errors on the various non-Boolean resale markets. The new first-product tests use previously absent Boolean tables.

### Thirteen tests

For each row count seeds satisfying the specified event. Use two-sided exact Clopper–Pearson intervals with Bonferroni family level .05 for the thirteen proportions. Require the lower endpoint **above** the cutoff. Report all misses. W means wide, S means wideswap. “Books” is expected net cents in native mixed-depth booking. Noise comparisons use W.

| Event | Frequency cutoff |
|---|---:|
| W certified orientation accuracy above .90 | .55 |
| W books over .4 cents better than widedirect | .35 |
| W books over .4 cents better than wideeven | .30 |
| W books over .4 cents better than narrow | .40 |
| W books over 1.6 cents better than S | .45 |
| Switching the partner restores over 1.6 cents in S | .45 |
| W and S mean absolute new gate bid errors differ by under .15 cents | .50 |
| At one cent noise, late lower exceeds early upper by over .05 cents | .35 |
| At two cents, same | .40 |
| At .2 cents early upper reaches late lower | .45 |
| W new action gain exceeds .6 cents | .45 |
| W correct on all 256 outputs | .40 |
| Blend books above 1 cent with both mixed and equal depths | .25 |

**Reproduction.** Run `python resale_test.py RUN` with an external folder. Optional inclusive `--start`, exclusive `--end`, resume per seed. Then `python resale_summary.py RUN` writes `resale.csv`. Frozen LF SHA-256

```text
3a8c15d25707f9b4491d80341eb074ff9c7e498c3b435a22343cabbc66aadd75  resale.py
483a1bb3433711be2c1cc1e349a8bdc70ba8db6f3e64c43c50685d60bfa299db  resale_test.py
f9a4c1a11f9b8ec8bc8b7ef2ecc1d77f018df11da9beb762dc34ee9e6b6016c9  resale_summary.py
676e36da1c125927b9a4fe678a41bca37265f56ee9fd8d05d5fae4039a653078  memory.py
8721266790637a382d80c5a589dffd058154f1443d99d80221d53bfa267f1144  memory_test.py
1290e184ae7598bb4b3fa7bb53a2a89c47af2d075c508c0e10ffa37994fd1bf3  office.py
86c9b616a6b50d496dbca1d3db3bb988106e12e0b7173e7b595d263922698b87  office_run.py
5e764a09c15dd16fa8ee5703719d387b50183f9b5e951be6aa2aa7fb79b920df  office_summary.py
```
