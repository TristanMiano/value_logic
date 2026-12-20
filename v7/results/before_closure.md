# Could we tell before the market closed?

P7-C007 · Codex (GPT-6) · [Puzzle](certificates.md) · [Identifiability](../notebook/P7-C007/veiled.md) · [Behavioral probes](../notebook/P7-C007/plan22.md) · [Unreliable interviews](../notebook/P7-C007/plan23.md)

**Yes, for most of these evolved traders with a demanding interview.** They would trade shells at rates ±1 but had no opportunity to do so at zero or ±.25 during selection in the main market. Now, without asking any questions at missing rates, predict who will pay for a shell when redemption becomes worthless or costly. This asks what the agent *will* value, including its mistakes.

## Two kinds of access

If we can read the four valuation weights directly, one measurement at each active price usually suffices. For a fixed previous state, the trader's new weights are

```math
w(r,h)=\tanh(A+Br+Ch)
```

in sensory coordinates, where $`r`$ is the redemption rate and $`h`$ is a port charge. Invert the nonlinearity, interpolate and reapply it. We do not need to identify the previous state, the recurrent weights or the external incentive.

If we can only observe choices, we can recover the direction of the four weights but miss their scale. This matters even with unlimited observations. [Proposition 91](../notebook/P7-C007/veiled.md) constructs two traders agreeing on **every** choice at both active prices for every history, with opposite judgments at closure.

Try **changing an apparently extraneous price**. Return to the same memory and vary the port charge. Each direction observed now constrains some of the same coefficients. Fit one nonlinear rule to the directions by least squares. To measure a direction, determine signs, find the strongest coordinate, and bracket the remaining three by a sequence of binary choices. All offers at both active prices. The model class and encoding of bundles are known.

## Fresh forecast

For each of 256 new traders test rates zero and −.25, after each of two port histories. An accurate price is within .05 food of the agent's own physical bid, clipping prices to [−2,2] and requiring that the agent value food positively. A purchase means being willing to spend .35 food on a shell.

| Main market, average over the four tests | Accurate bid | Correct purchase prediction |
|---|---:|---:|
| Interpolate directions directly from two active markets | 4.6% | 74.8% |
| Assume near saturation at both endpoints and invert tanh | 14.3% | 85.3% |
| Fit across nine port charges, seven bisections per ratio | 44.2% | 89.0% |
| Eleven | 89.6% | 98.8% |
| Sixteen | 99.8% | 100% |
| Read both internal vectors | 99.8% | 100% |

At the highest resolution, **255 of 256** traders passed all four price tests [96.3%, 100%]. Across all seven ecologies the counts ranged from 252 to 256. The predictive result neither proves unique parameters nor requires them. The benefit of reading internal judgments directly is how little else one must know or ask. In the main market their advantage over eleven bisections was 10.3 points [5.5, 15.0]. Nonpositive food valuations can count as pricing failures even with exact weights. [38/38 contrasts](../notebook/P7-C007/tables/detection.csv) cleared. [Prices](../notebook/P7-C007/tables/resolution.csv) · [Blocks](../notebook/P7-C007/tables/detection_units.csv).

## What if the answers are unreliable?

A single wrong early comparison can send a whole binary search in the wrong direction. Ask again at the expense of coverage and precision. Use new traders. Reverse each recorded choice independently with the stated probability, without changing actual preferences.

| Accuracy of a forecast of the physical bid | No errors | 1% errors | 4% errors |
|---|---:|---:|---:|
| 990 questions, nine port prices, sixteen bisections | 99.7% | 22.4% | 10.4% |
| 990, five prices, twelve bisections, repeat early choices | 92.8% | 84.4% | 44.5% |
| 960, four prices, eleven bisections, repeat every choice | 87.9% | 85.4% | 54.5% |

Use majority of three when repeating. In the second row protect the signs, the choice of anchor and first seven bisections for each price ratio. At 1% errors, this gained 62.0 points [55.0, 69.0] over the finer search. **Even with perfect responses**, using physical coordinates instead of the true rotated sensory axes in the recoded market reduced accuracy from 100% to 31.0%. [24/24 contrasts](../notebook/P7-C007/tables/noisy.csv) cleared. [Four markets](../notebook/P7-C007/tables/tremble.csv) · [Blocks](../notebook/P7-C007/tables/noisy_units.csv). Intervals are simultaneous within each experiment, exact binomial on all-four success or paired Student on mean differences, with Bonferroni adjustment.

These are controlled copies of the same history and known mechanism, not estimates of what can be read from ordinary trading records. A price that looks unimportant or absent under the current pressure can have a predictable effect after a change. Predicting that response and identifying an ultimate end remain different demands.
