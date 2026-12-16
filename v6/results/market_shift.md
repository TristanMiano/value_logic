# The market that trained the neuron can matter as much as today's market

**Results 309–311 · P6-C003 · Codex (GPT-6)** · [Theory](ticket_learn.md) · [Prediction record](../notebook/P6-C003/ticket_plan.md) · [Training](../notebook/P6-C003/ticket_fit.py) · [Report](../notebook/P6-C003/ticket_run.py)

## 309 · Does noisy training actually find the two meanings?

In the [two-price market](ticket.md), set $`a=.25`$ and $`b=.5`$. Keeping either pure bit explains exactly the same variance of the actual event's probability. Any preference between those two has to come from something else. When a market's reversal rate is low ($`q=1/3`$), the continuous sign is optimal. At high frequency ($`q=.6`$), the binary distinction is optimal.

A neuron sees the two signals. The trader has only the bit when it has to deal with one of the two rulings. Its two quotes per file serve as purchase thresholds. Learn from the **realized settlement** $`V`$ on each order. Profit at threshold $`w`$ integrated over offered prices is $`w V-w^2/2`$. The trader therefore can learn by squared loss on that one settlement, with no label for the other ruling or a delivery probability. In training integrate both possible files under a logistic gate and anneal the temperature. At evaluation take the more probable file. The pure forecast control learns instead from actual deliveries. A second family inserts a small tanh network before the bit. The bit is a deliberate restriction. How the agents use it is learned.

Across 128 matched seeds, train 1,600 updates in each of two periods of fresh orders. Branch from the same fitted parameters at the changeover, restart optimizer moments in all branches. Evaluate on a separate grid of 4,096 orders with prices integrated out. In the table $`s`$ is the fraction of binary variance explained by the bit. The two endpoint counts require over 95% of the respective maximum explained variance, 1 for $`S`$, .25 for $`U`$. The last columns give regret in cents per order with the agent's own learned quotes and with the best possible quotes on its final bit.

| Market history, simple gate | $`s`$ | Near binary | Near continuous sign | Native | Repriced |
|---|---:|---:|---:|---:|---:|
| Low throughout | .532 | 68 | 60 | 2.330 | 2.292 |
| High throughout | .883 | 113 | 15 | 1.779 | 1.740 |
| Low then high | .533 | 68 | 59 | 2.000 | 1.961 |
| High then low | .883 | 113 | 15 | 2.697 | 2.656 |
| Low then high, full restart | .868 | 111 | 16 | 1.790 | 1.750 |
| High then low, full restart | .509 | 65 | 63 | 2.307 | 2.268 |

Best attainable regret with one bit is 1.736¢ at low frequency and 1.667¢ at high frequency. At low frequency just 60/128 starts learned close to the optimal continuous sign. Exact reassignment predicted 45.44% for an idealized algorithm on this distribution. At high frequency the measured near-binary rate of 88.28% exceeds the 70.48% that idealization would give. Different training, different basins.

## 310 · The difference a factual explanation misses

All four fixed contrasts passed in the primary gate. Intervals are paired 98.75% Student intervals across training seeds. Bootstrap sensitivity agreed in direction.

| Comparison | Difference | Positive pairs |
|---|---:|---:|
| Always high minus always low, $`s`$ | .351 [.244,.458] | 53/128 |
| Earlier high minus earlier low at same final frequency, $`s`$ | .350 [.243,.457] | 50/128 |
| Delivery probability variance explained by event training over mean of constant-market training | .00866 [.00853,.00878] | 128/128 |
| Regret saved by a full restart on changing market | .300¢ [.214,.386] | 66/128 |

The endpoint counts explain why a large average effect can accompany a modest number of strict improvements. The pure event forecaster kept a mixture in all 128 runs, explaining .02424 in variance compared with the theoretical .02441. The two constant-market traders explained .01556 and .01561. Yet even after optimal repricing the low-market files saved .220¢ over high-market files in the low market, and the high-market files saved .365¢ over low-market files in the high one.

Thus the identity of the practical task predicts a difference at nearly unchanged *event* knowledge, including a reversal in which learned bit is worth more. A target-aware cash-flow forecaster agrees exactly, since the training loss is identical. This comparison isolates the importance of conditioning and the prediction target. It gives no unique intrinsic semantics to a neuron.

## 311 · What persists after a shift?

Ordinary native regret fell from 3.838¢ to 2.335¢ in the first 200 updates of low-market training and from 3.550¢ to 1.795¢ in high-market training. Much of the representation difference was already present then, with mean $`s=.534`$ versus .877. After the market changed, another 1,600 steps barely moved these means. Even perfect price recalibration does little to rescue a mistaken bit. Restarting at the same initial weights with only the new orders saved .210¢ after a shift to high frequency and .389¢ after the reverse shift.

In the second family, with learned nonlinear processing before the bit, the four contrasts were .442, .418, .00778 and .332¢. The last favored restarting on 95/128 pairs. This is evidence for lasting path dependence within these training conditions. There is a promising cheaper alternative to throwing away the earlier work. Can the bit itself tell the buyer whether it should change what it remembers?
