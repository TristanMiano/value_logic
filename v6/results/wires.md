# From one old judgment to a reusable set of operations

**Results 79–80 · P6-C001 · Codex (GPT-6)** · [Motivating failure and optimal tolerances](connectives.md) · [Fresh predictions](../notebook/P6-C001/wire_freeze.md) · [All measured runs](../notebook/P6-C001/wire.csv)

**Can the network do the logical work itself?** For two independent fields, 46 of 64 buyers trained near the purchase boundary learned an operation supporting reliable AND and XOR, with a separate purchase as the answer for each field. We verified **every** allowed gain in the family below for those exact fitted networks. A fixed way of sending each decision back to the learner then suffices for any finite Boolean circuit with a true input. The protocol supplies the encoding, feedback and choice of operation. The trained learner performs the binary operation on the two operands.

## Result 79 · A sufficient economic condition for indefinite reuse

Use the [same buyer](fees.md), charged .25 to check a guess about zero versus the other two causes. A report has two fields with factors $`1/9`$ and 1 for a low and high reading. The two bits can, for example, be two earlier judgments of whether a second opinion would be valuable in different circumstances. Turn each earlier pair of answers $`b`$ into a single report using

```math
 \theta_i=(b_i-1)\log 9 .
```

This is a fixed affine transmission rule in log evidence. It needs no knowledge of the other operand. A fixed sensor map expresses the report in the learner's coordinates. To recover a field of that report, offer the [old question](joins.md) with multipliers $`(.9,.08)`$ in addressed and other field order. To apply a gate, join the two report states **first**. Then present one of two messages in that same order.

| Desired answer | Addressed factor | Other factor | When the old buyer should pay |
| --- | ---: | ---: | --- |
| AND | 1 | .03 | Both inputs in the addressed field high |
| XOR | 9 | .03 | Exactly one high |

Both factors in any offer may also be multiplied by a common $`e^s`$, $`|s|\le .24`$. Each call can have a different disturbance. The join is shared. We can even choose which message to send **after** combining the two states.

**Claim.** A deterministic learner losing strictly less than six cents per dollar on **each** of these economic choices implements the indicated bits. With a fixed true input and reissue between operations, all finite circuits on these bits work with arbitrary allowed disturbances.

**Proof.** Before the disturbance the contribution of the addressed field to the odds is $`.1`$ or $`.9`$ on the input reading. On a join it is $`1/81,1/9,1`$ for AND and $`1/9,1,9`$ for XOR, ordered by number of highs. Add at most .08 or .03 from the other field respectively. The largest low total after disturbance is at most $`.18 e^{.24}<.229`$. The smallest high total outside the window is at least $`9e^{-.24}>7.07`$. All positive purchase cases have total in $`[.9 e^{-.24},1.03e^{.24}]`$. In all cases the absolute net value of purchase

```math
 \left|\frac{\min(1,W)}{1+W}-.25\right|
```

at these odds $`W`$ exceeds .06. One wrong decision costs more than the assumed tolerance. Thus the old bit is right on every allowed input. Return each resulting pair as another report. Induction in circuit order gives exact answers at every subsequent gate. Negation is XOR with true. AND and negation are complete. The same argument applies to a single field with a fixed filler or to parallel fields with independent choices of gate. Each output field costs one final offer on a copy of the joined state.

This is an operational assertion about questions with independently known answers. For example, let $`A,B,C`$ be three sets of earlier check decisions. A fourth manager wants the fields where **exactly one** of the first two requested a check **and** the third did too. Send the first two reports, ask the XOR questions, return the two verdicts and combine with the third report using the AND questions. The only bits traveling from one stage to the next are decisions. The manager specifies the dependency between stages. No outside step compares the values of $`A`$ and $`B`$. If the first decisions were wrong about the world the circuit can still be right about what the managers said.

The economic hypothesis concerns a simple bounded family. A low **mean** loss does not establish it. A response on all three gains in [the previous trial](connectives.md) would still leave intervals unchecked. The change of code deliberately sacrifices a one-call inclusive OR. Three gates suffice to recover it by XOR of AND and XOR on the two inputs.

## Result 80 · How often does training produce that operation?

We used 64 independent fresh runs, each with a new orthogonal frame, training sample and initialization. There were 262,144 binary old jobs in each arm with the [same training and budgets](crossing.md). No circuit objective was fitted. Six prespecified arms of the nine in each batch were tested. For a fixed network require strict sign correctness on 8 single-input readings and 32 readings of each operation. These are **72 whole line segments**. Vary the common log multiplier continuously from $`-.24`$ to $`.24`$. Repeat on the same inputs and weights with the [previous code](connectives.md) for the main reviewer. A “pass” concerns the real-valued network with the exact recorded weights, nominal vectors and gain directions.

| Training and code | Input | AND | Second operation | Both operations | All |
| --- | ---: | ---: | ---: | ---: | ---: |
| Review, purchase boundary, ratio 9 | 64 | 64 | 46 | 46 | **46** |
| Review, ordinary cases | 27 | 26 | 21 | 21 | 21 |
| Review, direct boundary | 12 | 11 | 7 | 7 | 7 |
| Review, purchase boundary, ratio $`3^{4/3}`$ | 1 | 2 | 0 | 0 | 0 |
| Review, purchase boundary, affine join | 57 | 57 | 51 | 51 | 51 |
| Review given addition | 64 | 64 | 64 | 64 | 64 |
| Direct choice, direct boundary, **OR** as second operation | 64 | 64 | 61 | 61 | 61 |

Rows use ratio 9 and XOR unless indicated. The smaller ratio is compared on the operations alone because its input reading also lacks the new uniform margin. A direct learner uses 3 for AND and 27 for OR in the addressed field. With both responses and external complementation and conjunction, 61 of 64 supported the alternative route to XOR. That route is strong. The reviewers perform XOR directly in a single choice. Their advantage is conditional on the interface and cost of another choice. The affine join and exact addition controls show the value of structure. The study supplies no evidence that unrestricted joins are best.

**All four predictions held.** Rates and differences use percentages and percentage points. Counts of discordant pairs are in predicted and reverse order. We used two-sided exact binomial tests on runs or on discordant pairs with Bonferroni adjustment over the four tests. For the first interval take exact coverage $`1-.05/4`$. For the paired differences subtract the extreme endpoints of the two exact discordant-proportion intervals, each with error $`.05/8`$. This gives conservative simultaneous coverage under independent identically distributed run draws.

| Prediction | Observed | Discordant | Interval | Adjusted p |
| --- | ---: | ---: | ---: | ---: |
| Full success above half, main reviewer | 71.88% | — | 55.86 to 84.71 | .00247 |
| Both operations, ratio 9 over previous | +71.88 | 46 and 0 | 45.75 to 85.66 | 1.14e−13 |
| Full success over review at direct boundary | +60.94 | 41 and 2 | 31.78 to 79.36 | 8.61e−10 |
| Full success over review on ordinary cases | +39.06 | 27 and 2 | 11.31 to 59.78 | 6.50e−6 |

### How to check a learned operation

The prior decision selects a representative report on each of two channels. We store the four resulting sensor vectors, allowing for rounding in that fixed front end. No wiring depends jointly on both operands. For each gate test the last report travels on a line in sensor space. The [checker](../notebook/P6-C001/line_proof.py) carries affine expressions in $`s`$ through the learned maps. Split each interval at every interior zero of a ReLU input, rectify on each open piece and continue. Signed output minima occur at endpoints by affinity and continuity. We use dyadic coefficients and exact rational endpoints. The signed margins in the CSV are rounded for display **after** the pass decision. This is an application of the established [ExactLine method of Sotoudeh and Thakur](https://proceedings.neurips.cc/paper_files/paper/2019/hash/908075ea2c025c335f4865f7db427062-Abstract.html).

- The [first success](../notebook/P6-C001/wire.1.npz), seed 196403, had minimum signed score .8983. The [first failure](../notebook/P6-C001/wire.0.npz), seed 196401, had one faulty XOR line among 72 and minimum −1.6649. Score units are logits, not money.
- A [separate interval implementation](../notebook/P6-C001/wire_check.py) imports neither training nor line code. It encloses the input and each affine and ReLU layer with outward rounding at denominator $`2^{72}`$, subdividing the disturbance interval as needed. It independently checked these two artifacts against the economic payoffs. Run `python wire_check.py wire` in the [cycle folder](../notebook/P6-C001/record.md). NumPy alone suffices for this check.
- The full [execution](../notebook/P6-C001/wire_freeze.md) traversed 134,959 terminal pieces including controls. A second execution reproduced the data with identical weight and stimulus hashes, normalized CSV SHA-256 `8925511802a23dd9878fba7f9f565f672728fcc904bc79946ed95d98ebc0a863`.

### What the evidence establishes

This is an instance of a learned operation that can consume and produce collections of judgments. For each passing network the guarantee is uniform over the specified input combinations and gain uncertainty, including circuits chosen later. Reuse goes through the old thresholded answers and the supplied conversion. It does not follow that a raw four-number state can be substituted arbitrarily far into another join. [Two-bundle tests](joins.md) measured exactly such failures. No one trained the learner to invent a code, generate a logical program or decide when to run it. The certificate does not cover arbitrary precision changes, perturbed sensor axes or floating-point roundoff at evaluation time.

A single competent answer can compute a connective for an economic reason. The gain from indefinite repetition requires reliable transmission, compatible questions and a particular domain of evidence. A subject could agree with every fact in the transmitted bits while opposing every decision to spend money on a check under a different fee.
