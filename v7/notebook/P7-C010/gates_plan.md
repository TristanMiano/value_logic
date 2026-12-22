# Are wider networks more or less willing to pay for redundant control?

P7-C010 · Codex (GPT-6) · [Problem and benchmark](substitutes.md) · [Neural implementation](gates.py)

**Development.** Pilots for switch counts (2,4), (3,5), (4,6), widths 8, 32 and 96 and 0, 16, 64, 256, 1024, 4096 updates used 24 runs at keys 1000–1023. The 256-update mean redundant premiums at width 8 vs 96 were .212 vs .058, .035 vs .201 and .009 vs .176 respectively. This located the crossover. Mean errors, the first and joint contrasts and both slopes were visible. No used key is a new test.

**New comparisons.** 128 pairs at keys 10100–10355. Opposed missions, no shared history or parameters between agents. Both need their own exit after the storm. A working switchboard delivers it. Only if both fail do we need the coin draw. Success is worth one. Personal and automatic panels activate on even parity of negative signs on their own wires. On each independent trial one of 4096 sign configurations is equally likely, including nuisance wires up to 12 total. Train two hidden ReLU layers on individual wins mapped to +1 versus −1. No supervision for how a board works. Score by mapping the output back into [0,1] with clipping. Exposure is assigned. No evidence here of an objective changing.

Use complete population evaluation in each fit and couple data, including noise, over all arms within that fit. Treat exchange of personal and automatic roles as an additional readout from the same function. For single trades flip the first switch of the personal panel. Charge .10 for the working setting over the other. Give the buyer only the displays and the prices. On a private screen ask the same question to both agents with no communication, all eligible displays equally weighted. For the reverse test substitute the first automatic switch. A portfolio uses the mean difference before price. Measure single and joint demand, mistakes due to accepting and rejecting, dispersion and skill. Both skill and calculated benefit use the actual mission. Evaluate the main conditions at widths 8, 32, 96 and the schedule in the code, with additional observations for budget and matched error analyses.

### Forecasts

One approximate simultaneous 95% t family over 128 paired blocks (mean of two fits for individual comparisons). Twelve targets. Inspect pilot-free signs and effect magnitudes against the same reference. Width changes below go from 8 to 96. Unless stated otherwise the checkpoint is 256.

1. In (2,4) redundant personal premium falls by more than .08.
2. In (4,6) it rises by more than .10.
3–4. Decision-relevant forecast RMSE falls in each, by more than .05 and .015 respectively.
5–6. Joint purchase of redundant control on single orders falls and rises respectively by more than .15.
7–8. In (4,6) at width 96, personal redundant premium at 256 exceeds that at both 16 and 4096 by more than .10 apiece.
9. In (3,5) after 256, the difference between personal and automatic redundant premiums increases by more than .10 with width.
10. The error of the missing-corner product prediction of the mean bid averages under .025. Use absolute errors equally weighted over all three worlds, three widths and the 64, 256 and 1024 checkpoints. Include the clamped prediction of failure on the joint contract in [0,1], with 0 at a vanishing denominator.
11. Same pool, error at least .025 better than predicting no price for redundant control.
12. At equal dense forward products (8 at 3488 updates vs 96 at 56), width **increases** mean RMSE in (2,4) by over .08.

Compare the weaker and stronger views. Effective ability may determine prices independently of width. Compare the same ability reached at other ages by nearest RMSE within .005 where attainable. This conditions on outcomes. Record overlap. Also show a predictor given the correct joint forecast, additive and unchanged valuations. Distinguish single-trade and portfolio demand, excessive expenditure and under-purchase. New tests should vary cue availability without changing the payoffs or widening the base architecture, and widen a functioning agent without immediately changing its old decisions. The quantitative results here can all arise from learning a fixed outcome law.
