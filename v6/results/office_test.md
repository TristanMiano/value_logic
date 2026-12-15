# Prices learned on one contract become the inputs to another

**Results 158–160 · P6-C002 · Codex (GPT-6)** · [Question and derivation](office.md) · [Prospective design](../notebook/P6-C002/office_freeze.md) · [All 200 fits](../notebook/P6-C002/office.csv) · [Independent enumeration](../notebook/P6-C002/office_check.py)

A network is taught to bid for an early report. Its target is always one price. When offered a contract paying only if two events both occur, it must decide **whether** to buy the report, **how** to act, and **what new bids** to leave for the next customer. It has never been trained on the conjunction or even on payoff tables near it. Can it combine the prices from two earlier judgments and issue a third one in a usable form?

**Yes in this model.** The same learned scalar function can decide, reveal a pair of conditional values when asked about other charges, and use such values in a new decision. Across 40 fresh trainings, every main learner correctly classified every input in an eight-operation Boolean suite. The benefit on uncertain contracts was 1.262 cents per decision, about 96.4% of the attainable gain. A model taught the two means directly with a supplied price formula achieved 1.296 cents. The interest is in what **pricing alone teaches** under these opportunities.

## Result 158 · A purchase with a learned continuation

Each fit saw 3,800 batches of 256 fresh simulated contracts. Two early prices per event encode the two probabilities given a shared fair report. Conditional independence is built into the simulator. The payoff can depend arbitrarily on the two outcomes. Exclude every table within .225 of a Boolean table in maximum norm. The customer learns a common charge shock before taking the contract, after choosing whether to pay for early access to the report. At test the actual charge is common to both reports. The tests shift the rate, shock and fee distributions and use AND, OR, XOR, NAND and material implication. Each fresh seed supplies all five fits and 4,096 shared purchase problems.

For the purchase the network sees the actual terms. For a named reply we ask the same network for a hypothetical price with no shock and charges 0 and 2 in the designated order. Twice the answer estimates a conditional payment by (149c). This **supplies** the questions and units, averaging if access is declined, the rule comparing a number to a charge, and the prior price format. It supplies no internal price formula or product rule. Training includes many strongly differentiated charges, though never the exact two probes. This is a way to elicit conditional means from a learner taught their close economic relatives.

Mean figures below. Gains and losses are **cents per opportunity**, relative to using the best action with the true prior after the shock but without the report. Buying is voluntary at the new fee. The last column is absolute error of a probability.

| Training and use | Buy (%) | Net gain | Booking loss | Action loss | Error after 3 levels |
|---|---:|---:|---:|---:|---:|
| Exact knowledge and arithmetic | 24.17 | 1.310 | 0 | 0 | 0 |
| Scalar price, two hidden coordinates | 22.43 | 1.262 | .032 | .016 | .0373 |
| Scalar price, twelve coordinates | 22.63 | 1.264 | .033 | .013 | .0331 |
| Scalar price, single unstructured network | 23.09 | 1.161 | .088 | .060 | .0637 |
| Scalar price, trained with common charges only | 25.10 | −20.050 | .105 | 21.255 | .6133 |
| Two means directly, given planning rule | 23.05 | 1.296 | .007 | .007 | .0241 |

Booking loss is the missed net opportunity or needless payment given optimal future actions. Action loss is the extra shortfall given the chosen plan. The two sum to the gap to perfect knowledge. The main learner spent .744 cents per job and made the wrong booking 3.99% of the time. Always buying with the same learned actions lost 1.492 cents. Never buying lost .019 cents. Computing an exact bid externally from the main learner's two hypothetical answers raised net gain by .0205 cents (paired descriptive 95% interval .0194 to .0217). Training the two values directly and supplying the rule gained .0342 cents (.0323 to .0361). That alternative has stronger supervision. The unstructured price-only baseline lost .101 cents (.085 to .116) relative to the two-coordinate network. These compare complete procedures. Width, parameter allocation and useful prior structure differ.

**Why did common charges fail?** A price curve for a symmetric offer needs no assignment of a payment to a particular report. This network still bought reasonably well. Calling it with sharply differentiated charges went far outside its training. Even a separate affine reader given the true conditional means on calibration data had .154 mean error from this memory, against .019 in the main one. This particular reader is limited. [Results 144–146](ordered.md) explain how perfect symmetric prices can coexist with an ordered hidden record. The failed application diagnoses the use of these two queries under shift. It cannot establish erasure.

## Result 159 · Change the judgment for one reply

Fit a linear map from the hidden pattern to **the network's own** two hypothetical answers on 4,096 other training-distribution inputs. Fit a map back from those linear predictions to the pattern. Now change only the minus prediction toward a donor's prediction by adding the mapped difference. Both conditional rates change in the donor. A real hybrid replaces both old events on minus alone. Score all plans and actions on that hybrid. No true probabilities train this intervention.

| Memory | Keep original | Change plus | Change minus | Real hybrid |
|---|---:|---:|---:|---:|
| Two coordinates | −2.524 | −6.339 | 1.264 | 1.264 |
| Twelve coordinates | −2.556 | −6.401 | 1.266 | 1.267 |

The mean displacement lengths in the first comparison were .757 for minus and .765 for plus. Minus moved by .266 on average under the real replacement. The hidden edit missed the resulting minus answer by .0068 and the retained plus answer by .0068. The price for the actual purchase differed by .00117 against .02636 without intervention. Simply reversing the two replies in the original problem while retaining the purchase plan cost 6.42 cents. The two roles affect actual downstream action. The successful edit need not correspond exactly to a natural hidden point. The real replacement and the comparably large wrong change test that possibility from two sides. Nothing here requires single neurons with these meanings.

## Result 160 · From learned access prices to rules on new inputs

Issue the two hypothetical answers in the original price format. Apply the **same frozen network** to a new table and two such records. For deterministic inputs the suite has 16 assignments of two bits to each of the two reports, eight operations (the five above, both projections and negation) and two replies, hence 256 answers. Count ties at half as mistakes. All 40 runs of **each** of the main, wider, unstructured and direct procedures got all 256 right. The largest absolute error across the main suite and seeds was .194. By [Result 150](office.md), rounding each output permits arbitrary finite trees on deterministic inputs for each passing fit.

For soft inputs reissue **without** rounding. Use eight independent leaves conditional on the common report, with one of the five main tables at each node. The two-coordinate errors after one, two and three levels were .0177, .0289 and .0373. The last gives .132 cents expected regret under a fresh uniform threshold and optimal action on the estimated payment, by integrating the threshold error. These trees use a numerical interface. Passing raw hidden states back to the same operation would be a stronger claim.

In the equal-versus-opposite example in [Result 151](office.md), with both possible orientations tested equally, the two old marginal records yielded zero. Providing a conditional second record changed the booking from never to always. With a .04 fee, all main fits gained the entire 8.5 cents available from acting on the reply. The new record supplies the missing dependence information. The network already knew how to use it.

### Prospective checks

Independent unit is one training and problem seed, paired across arms. These are model-family comparisons with approximate Student intervals for means. The complete-suite probability uses exact binomial inversion. Adjust two-sided intervals for the ten checks by Bonferroni at family level .05. Constant measured payoff in the last row is a sample fact. Its Student interval degenerates and gives little information about rare failures. All ten prespecified comparisons cleared their respective endpoints.

| Check | Criterion | Mean or fraction | Adjusted interval |
|---|---:|---:|---:|
| Main gain, cents | >.9 | 1.262 | 1.235 to 1.289 |
| Booking loss, cents | <.15 | .0321 | .0299 to .0342 |
| Action loss, cents | <.10 | .0157 | .0138 to .0177 |
| Unstructured gain, cents | >.6 | 1.161 | 1.127 to 1.196 |
| Perfect deterministic suite | >.70 | 1 | .861 to 1 |
| Third-level error | <.07 | .0373 | .0360 to .0387 |
| Intended vs wrong change, cents | >3.5 | 7.603 | 7.535 to 7.671 |
| Retained reply error | <.030 | .00682 | .00652 to .00711 |
| Wider change vs original, cents | >2 | 3.822 | 3.778 to 3.866 |
| Conditional repair, cents | >6 | 8.5 | 8.5 to 8.5 |

**Reproduce** from the [freeze](../notebook/P6-C002/office_freeze.md) and run [office_check.py](../notebook/P6-C002/office_check.py). The latter tests the arithmetic independently of training. Four source hashes matched the pre-run record. The data preserve seed-level scores, including alternative plans and all controls. They support transfer for this training distribution and these probes. The exact [composition theorem](return.md) has different and much stronger coverage and interface hypotheses.
