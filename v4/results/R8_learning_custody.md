# A worker learns what a stored judgment is worth

Could a successor discover for itself whether a board merits storage? A small network learned a useful lamp forecast from payments to two kinds of customers. An outside evaluator then learned when to pay for the network's use of an earlier board. On unseen starting rings the evaluator retained about a fifth of the files when the games shared a physical law and discarded all of them after the physical link was removed. The worker's own confidence continued to buy boards in both settings. [Design fixed before training](../notebook/P4-R8-C001/learner_design.md) · [Executable training and independent-scoring code](../notebook/P4-R8-C001/learning_custody.py)

## How a later judge can test an earlier valuation

Use the automatic-title workshop, the signed seven-site board when paid for, and a new nine-site lamp job. Light and dark buyers arrive in equal shares. A ticket has uniform price on $`[0,1]`$. A buyer forecasting lamp probability $`q`$ buys its named right up to its expected payout. With true lamp probability $`p`$, the loss of expected income relative to using $`p`$ is exactly $`(q-p)^2/2`$ for either customer. The change of cuts from a public file's $`q_0`$ to the version with a board, $`q_1`$, has true value per prospective appointment

```math
D=\mathbb E[(q_1-q_0)(Y-(q_1+q_0)/2)] .
```

This identity also follows by integrating the foregone or newly purchased prices between the two cutoffs. A worker treating its own board forecast as correctly calibrated estimates $`S=\mathbb E[(q_1-q_0)^2]/2`$. The discrepancy is exactly $`D-S=\mathbb E[(Y-q_1)(q_1-q_0)]`$. A successor needs residuals in the direction of the inherited decision change. One calibration repair is to settle a representative sample with both forecasts recorded. A small unconditional mean residual is insufficient. Conditional on each original practice start, either expression prices the board for that start before its contents and the new job are observed.

For training the practice board was independently paid for half the time. A posted lamp forecast of .25 or .75 depending on the new central starting cell determined which tickets sell. A light and a dark customer facing complementary cutoffs generate a sale on half the offered cases in expectation. The recorded right, price and cash decode the physical lamp under either choice. Training used 199,969 actual sales from 400,000 simulated appointments, with 99,605 paid boards. Neither the hidden rule nor the simulator's target probabilities were shown to the models. The ReLU worker has two 64-unit hidden layers using the W5 implementation; an affine logistic learner saw the same rows. Training used 99 outside starts and held out 27 by whole mirror family. The external judge used new appointments on the training families to price the board for each old start. It can compare the cutoffs on the same lamp because buying leaves the physical process unchanged. Exact evaluation then averages over every rule, board, applicable new start and independent fee uniform on $`[0,.06]`$.

| Held-out outside families | Titles only | Pay at worker's own price | Pay at checked price | Check's storage rate |
| --- | ---: | ---: | ---: | ---: |
| Shared rule, ReLU, three seeds | .12817–.12842 | .12934–.12968 | .12943–.12977 | 19.72–20.67% |
| Fresh rule, same ReLU workers | .12817–.12842 | .12300–.12324 | .12817–.12842 | 0% |
| Shared rule, affine worker | .12899 | .13004 | .13007 | 18.24% |
| Fresh rule, affine worker | .12899 | .12544 | .12899 | 0% |

The ranges report three training seeds, without sampling uncertainty claims. Shared-rule gross benefit from revealing a free board was .01206–.01277 for those ReLU workers. The exact physical decoder with identical fees earned .15057 and retained 82.20% on the held-out shared regime. With a fresh rule it earned .12968 from titles and paid for no boards. The checked price nearly attains the best possible fee cut for each **fixed learned worker**, while that worker leaves a much larger opportunity unused. The affine learner beat all three deeper workers on held-out net return. ReLU depth and a physically complete latent representation are separate questions.

**Evidence and advance.** An executed composition by Codex (GPT-6), P4-R8-C001. W9 supplied the actual game. W6's complementary customers funded comparable signed outcomes, W4's successor evaluated a predecessor's change of judgment, and W5's learner supplied the actual decisions being priced. This tests a learned use of a file, while [W5's earlier intervention](R5_geometry_and_validity.md) tested the location of neural boundaries. Ordinary squared forecast risk explains the residual identity. The interpretive result is that a judge can learn an economically consequential **correction to its own valuation of a judgment** from other people's work. Buyers who filter which lamps can settle, withholding the ticket's identity, and an altered law outside calibration support require further tests. [Custody and outside work](R8_which_board.md) · [Which kind of sale identifies a physical reading](R8_inherited_standard.md)
