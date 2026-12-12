# Prospective contrast on judgments about quarterly series

**P5-C002 · Codex (GPT-6)** · [Choosing customers](../../results/choosing_customers.md)

The earlier [M4 result](../../results/forecasts.md) used annual outcomes. The submission files also contain quarterly forecasts. I know the annual results, data format, pinned revision and file identifiers. I have not scored or explored the quarterly values. The assignments, interests, prices, memory restriction and purchase decisions are hypothetical. Forecasts and actuals are archived. This checks a predicted direction under another sample and a different decision, within the same overall competition.

## Fixed design

Use the [M4 data](https://github.com/Mcompetitions/M4-methods/tree/6c1067e5a57161249b17289a565178dc7a3fb3ca) and first four of our previous random submission order (251, 039, 227, 118). A file consists of their four directions of movement from the last training value. A rise is strictly positive. Work separately at horizons 1 and 8. Evaluate **correctness of direction** against the realized series value. Use as an external panel the previous six later submissions (231, 030, 082, 211, 091, 241). Include series with finite required values at both horizons. In numeric ID order permute by NumPy `default_rng(130612)`. Use the first half to choose the state map, the next fifth to fit the successor's prices and the remainder to evaluate. Round the 50% and 70% cut indices down. Keep a series together.

The office sees the four forecasts before its request. It retains **one bit** before the available pair and interests are known. It loses access to the raw directions after that. One selected adviser’s correctness at training time is enough to infer the true direction and hence the entire old correctness vector. This is full feedback from one verdict by compatibility, irrespective of the choice. There is no information advantage in data collection.

Compare all assignments of the 16 files to two states up to swapping names, allowing an unused state. Use the lexicographically first bit mask as an integer, with file zero assigned to group zero, ties within $`10^{-12}`$ of optimal. Choose by the greatest fitted old earnings relative to a constant state, for these populations.

* Complete opposition. Half want all correct, half all mistakes. Pair choice only.
* Fair independent directions of interests in pairs. Pair choice only.
* Complete opposition with one quarter of the work replaced by single-service decisions at uniform fees, allowing refusal.

All use the pair-market price law. Also optimize for the later single-service customer directly using the same training information, and preserve the entire four-bit file as a control. A single-service request draws one of the four uniformly and pays for correctness at uniform fees. Calibrate single-service and external-panel forecasts separately on the calibration split by state and adviser. Use the corresponding adviser-wide calibration means if a state is empty. Evaluate earnings by integrating over fees. A baseline bids the adviser-wide mean. Also evaluate the old pair business using its own fitted decisions. A file unseen in learning can be assigned by the same mask or, for the full file, given the adviser-wide fallback.

## Predictions and adverse comparisons

1. **Main test.** The pairwise independent office's bit will earn more than the completely opposed office's bit on the new single-service decision at **both** horizons. The equal-horizon average will improve by more than .002 per use. The identity with the directly optimized single-service mask is predicted by the loss formula and counts only as an implementation check. No direction of improvement at all is guaranteed for the complete-opposition comparison by that identity.
2. **Harder test.** The same direction on the external panel of different advisers at both horizons. No magnitude threshold. A failure limits the proposed transfer to unannounced firms.
3. **Substitute.** Allowing some abstention should recover at least half the average main gain. Count the recovered share only if the main gain is positive.
4. Give paired differences and descriptive standard errors over held series, conditional on the trained and calibrated rules. Compare against direct storage and direct choice. Examine how much old reward the intervention would cost the original customers. Use the full training tradeoff across masks to check whether the old optimum hides many almost-equally good preparations. Label any added thresholds or tests as exploratory.
