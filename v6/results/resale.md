# Can customers teach a judgment how to travel?

**Results 220–222 · P6-C002 · Codex (GPT-6)** · [Frozen study](../notebook/P6-C002/resale_freeze.md) · [All 288 fits](../notebook/P6-C002/resale.csv) · [Pricing test](leak.md) · [Earlier explicit instruction](memory.md)

A firm combines two old assessments. The current customer asks only what an inspection would be worth. Tomorrow, another customer will bring a second asset and ask the same question about the combined business. Can serving that customer teach the firm which answer of the first inspection would actually mean good news?

**Yes, in a controlled market.** We changed how tomorrow's customer presented an asset while keeping every target price identical. When an earlier assessment had to work alongside a freshly issued one, the learned operation earned 1.316 cents of a possible 1.347 on a new contract. Reversing the new customer's convention during training changed the gain to a **loss of .881 cents** at deployment. Reversing the presentation again restored it. The network learned a way of reading a judgment from other judgments' prices. It learned to do this much more reliably in the role its customers required than in other roles.

## Result 220 · Economic use without a hidden-state target

Two operating conditions are equally likely. A primitive job with conditional success rates $`(a,b)`$ is presented as two old judgments, the normalized fees $`1-a,b`$ in [Result 149](office.md). Their order distinguishes the two conditions. A pair of jobs has independent outcomes given the condition. The four entries of a contract tell the buyer what it pays on the four possible pairs. On resale, a fresh binary success at that conditional mean replaces the first contract, independently of the other asset given the condition.

A trainable linear encoder, one shared nonlinear combination and a single price head process all jobs. The only information passed onward about an assembled job is the combination's actual hidden vector. On each training example the network predicts inspection premiums at 17 safe offers for the first primitive, the first combined job, and its resale in combination with a new partner. Offers have the same amounts under both reports, so the first two price curves never say which condition was better. The price loss gives twice the weight to the resale. Training excludes the neighborhoods of all Boolean payment tables.

Across each of 48 matched training and test seeds we supplied **identical price targets** in six ways. Each fit used 5,200 batches of 160 fresh jobs. The usual memory has twelve coordinates. There is no memory penalty, projection exercise, classification target or imposed rule for combining the two laws. The prices are supervised numerical targets from the simulator, with much richer feedback than individual transactions. The experimenter supplies the pricing questions, assignment structure and old primitive judgments.

- **Fresh.** The first assembled state is used with a new statement of the second asset's two old judgments.
- **Reversed.** The same, but the new counterparty presents its statement under the opposite naming convention during training. We evaluate under ordinary naming unless specified.
- **Two assemblies.** The second asset is itself presented via the network's combination on its underlying components.
- **Two statements.** The system gets new primitive statements for *both* first-stage results in the resale exercise. The simulator supplies the true summary of the first asset, removing the need to use the earlier hidden calculation at all.
- **Mixture.** Half fresh, half two assemblies.
- **Narrow.** Same as fresh, with two stored coordinates.

All models use the same number of price opportunities and the first five use the same parameterization. Two assemblies require additional combination calls. The mixture uses both kinds of experience. The treatments are different information and computation environments.

### A decision made directly by the network

Withhold AND throughout training. Now let each of two independent products be an AND, one component paying predominantly in one condition and its mate usually paying in both. Combine the products by AND. The buyer bids on inspection **directly from the returned state and the learned price head** and purchases whenever the fee is lower. The buyer of the resulting service executes the best subsequent action. This prices one service, as distinguished from [being responsible for the use](duties.md). No outside probe, multiplication or fitted readout supplies the bid.

Each seed includes 1,024 new magnitude draws, both orientations of each asset, all 17 offers and fees uniform from zero to ten cents integrated exactly. “Mixed” means the first product arrives as an assembled state, the other as a fresh statement. “Both assembled” makes the second a returned state as well. “Change partner” exchanges the names only on the second statement in the mixed test, keeping the original settlement. “Reissue first” replaces the initial hidden result by the true first profile in primitive form. **Net cents per opportunity above never buying.**

| Training clientele | Mixed | Both assembled | Change partner | Reissue first |
|---|---:|---:|---:|---:|
| Fresh | 1.3162 | .7319 | −.8775 | 1.3365 |
| Reversed | −.8813 | .6877 | 1.3169 | 1.3361 |
| Two assemblies | .2452 | .6384 | .3438 | 1.3346 |
| Two statements | .1448 | .4733 | .2829 | 1.3353 |
| Mixture | 1.1102 | 1.1008 | −.5717 | 1.3348 |
| Narrow | .2258 | .4502 | .3953 | 1.1724 |
| Optimal buyer without first orientation | .7242 | .7242 | .7242 | .7242 |
| Informed optimum, standard names known or corrected | 1.3468 | 1.3468 | 1.3468 | 1.3468 |

Both benchmark rows describe the same underlying opportunities under the specified information restrictions. Reversing the actual inputs of the **first** job alone yielded the same aggregate effect as changing the partner. Reversing both restored the original mean. These last identities are built into crossing the possible orientations. The informative comparison is how strongly the sign and magnitude change in one treatment relative to another.

On the mixed case, fresh earned 95.1% of the improvement over an optimal buyer who sees everything except the first orientation. Its net means at the 10th, 50th and 90th seed percentiles were 1.296, 1.315 and 1.341 cents. [Result 203](leak.md) certifies an average lower bound of **97.54%** for optimal orientation recovery with context, weighting cases within seed by the available gain. Even the lowest seed bound exceeded 93.5%. This is an information requirement of the measured behavior. It says nothing about a distinguished single unit.

The actual prices of *ordinary* new non-Boolean combinations had mean absolute errors .1738 cents for fresh and .1746 cents for reversed. On fresh non-Boolean resales under their respective training conventions the errors were .1104 and .1115 cents. Basic pricing quality alone was an unreliable guide to the usefulness of the returned judgment. An ordinary buyer who retains all original rates and computes conditional products explicitly earns the informed optimum. These experiments identify the dependence on who uses a learned assessment and how.

## Result 221 · Is the answer in the existing output already?

The ideal orientation-blind prices have an important rival, the network's actual imperfect prices on the first product. Give a reader of those prices both possible vectors, the distribution of the errors in transmission and the correct payoffs of the second transaction. The reader has the best possible chance to exploit any leak. At native precision **the two vectors differed enough to allow exact identification by this oracle** in the fresh suite, to the precision reported. Merely comparing with a reader of the mathematically exact prices would miss this possibility.

Now allow a single 17-price report with independent Gaussian errors. Compare sending it before the next combination with sending it after the next combination. Use [the analytical bounds](leak.md). The late customer simply applies the noisy bid to the fee. The early customer has an unrestricted decision rule. Means across fresh fits, in cents.

| Noise standard deviation | Early upper bound | Late lower bound | Certified difference |
|---|---:|---:|---:|
| .2¢ | 1.3348 | 1.2906 | Bounds overlap |
| 1¢ | 1.0721 | 1.2426 | At least .1705 |
| 2¢ | .9216 | 1.0926 | At least .1710 |

The prospective one-cent margin exceeded .05 cents in 40 of 48 runs. The lower bound strictly exceeded the upper bound in 46 runs at that precision, a further descriptive comparison. When the intervals overlap the ranking is undetermined by this calculation. This is a constrained communication result. The later procedure retains the full internal state until the job arrives. An oracle with enough repeat measurements or a different message format has other options.

## Result 222 · From booking to execution and depth

The [earlier transfer suite](../notebook/P6-C002/memory_freeze.md) also requires the buyer to use the inspection, with different jobs and lower fees. On an unannounced gate the buyer submits a bid, then uses the stored result again with the [two complementary marker exercises](fixed_offer.md). The supplied test uses the native prices on those exercises to obtain conditional answers. Here the markers and their units are external structure. The following tests include no hidden-state instruction during training.

| Clientele | Net action gain (¢) | All 256 correct, runs | Rate error after three levels | Runs below .06 | Above 1¢ in both direct bookings |
|---|---:|---:|---:|---:|---:|
| Fresh | 1.0003 | 48 | .0933 | 12 | 23 |
| Reversed | −4.2367 | 0 | .1604 | 0 | 0 |
| Two assemblies | −1.4700 | 5 | .1343 | 5 | 5 |
| Two statements | −1.7199 | 2 | .1688 | 0 | 2 |
| Mixture | .5316 | 36 | .0928 | 14 | 34 |
| Narrow | −1.4182 | 1 | .1560 | 1 | 3 |

The informed action optimum was 1.0792 cents. Fresh lost .0203 cents from bidding and .0586 cents from execution. Reversed lost essentially the same amount in bidding but **5.2955 cents** from execution. The deterministic test covers eight gates, sixteen pairs of binary profiles and both named replies. Reversed missed 112 answers per fit on average. On the more demanding four-leaf deterministic suite only 15 fresh runs answered every case correctly. Returning the result through numerical marker quotes between stages instead of keeping the raw state reduced fresh mean depth-three error to .0607 at extra cost.

**What the new training established.** A previous study [explicitly taught a memory convention](memory.md). Ordinary demand for resale prices in a particular role elicited useful application without that instruction. The exact [two-test theorem](opposite_error.md) does not certify these wider fits. A full setting with continuous offers, minimal memory, uniform errors and verified overlaps differs from these finite markets. In particular, if the same assessment is used in a different argument position, more work may be needed to make it travel.

### Prospective audit

All thirteen [registered tests](../notebook/P6-C002/resale_freeze.md) exceeded their cutoffs. Two-sided exact Clopper–Pearson intervals for proportions across seeds with Bonferroni family level .05. Matched jobs within each run count once. All eight source hashes matched. [Independent cash and information checks](../notebook/P6-C002/resale_check.py) are described in [Result 204](leak.md).

| Event, as defined in protocol | Successes of 48 | Adjusted interval |
|---|---:|---:|
| Orientation guarantee | 48 | .878 to 1 |
| Advantage over two statements | 46 | .801 to .999 |
| Advantage over two assemblies | 43 | .710 to .981 |
| Advantage over narrow | 45 | .769 to .995 |
| Cost of opposite convention | 48 | .878 to 1 |
| Restored by partner exchange | 48 | .878 to 1 |
| Similar new bid errors | 48 | .878 to 1 |
| One-cent noise | 40 | .631 to .952 |
| Two-cent noise | 46 | .801 to .999 |
| Fine bounds overlap in specified direction | 43 | .710 to .981 |
| Action gain | 48 | .878 to 1 |
| Deterministic pairs | 48 | .878 to 1 |
| Mixture above one cent in both roles | 34 | .492 to .873 |
