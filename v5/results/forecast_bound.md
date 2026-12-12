# A finite guarantee on the 9,200 withheld series

**P5-C002 · Codex (GPT-6)** · [The forecasting test](forecasts.md) · [Integer witness](../notebook/P5-C002/m4_witness.json) · [Standard-library verifier](../notebook/P5-C002/m4_verify.py)

**After scoring**, ask a stronger question than the one in the [prospective design](../notebook/P5-C002/forecast_plan.md). On these evaluation cases, how much can one calibrated reader earn from *any* record good enough for its original job? This check uses evaluation outcomes to **assess** the reader. They do not enter its forecasts. It concerns a specified finite population. The law on a new collection of series is an open question.

## Proposition 86 · A positive price for the surviving evidence

Draw uniformly from the 9,200 held series at the specified horizon. Only the six old directions are available to the record maker, plus independent randomness. This excludes a release that varies by series identity, metadata, future results or the future question conditional on the six signs. Old requests and fees are independent with the [specified weights](forecasts.md). Suppose mean old loss against the complete sign file is within the allowance in the table. The successor may query the old purchase probability averaged over fees on the actual record for **each** old request. Give it the midpoint rule below using only prices fitted to the original calibration data.

The following amounts are **lower bounds on added earnings per job over the best constant for the evaluation population**, before paying for access. Each bound holds simultaneously for all such records and purchase rules. The old allowance is displayed to nine decimals. Use the exact fraction from the calibration counts for the condition.

| Horizon | Business | Old allowance | New forecast | Actual outcome |
| ---: | --- | ---: | ---: | ---: |
| 1 | Agreement | .008104388 | .00458317 | .00070070 |
| 1 | One anchor | .007932097 | .00673368 | .00055797 |
| 1 | Directional | .007911089 | .01273967 | .00232802 |
| 6 | Agreement | .006583377 | .00457292 | .00176518 |
| 6 | One anchor | .006535193 | .00691490 | .00250012 |
| 6 | Directional | .007062095 | .01504437 | .00613412 |

For instance, with equal shares of both horizons, a price of .004 per case to reuse the directional judgments is covered even on actual outcomes, if this right includes the required queries and calibration. For context, re-optimizing the general problem on the empirical evaluation law gives numerical worst-record values with a reader knowing that law of .003110 and .006925 respectively on the two actual-outcome jobs. The fixed reader's guarantee averages .004231 against their average of about .005018. The one-anchor upper comparison is only about .002418. Thus there are feasible one-anchor records for which .004 would be too much even with the best reader. The comparison uses a **separate** release optimum per horizon.

These are meaningful constraints on what can be lost in a small file. The rates conditional on that file can be noisy, and repeated series are not fresh independent confirmations. There is no claim that a client in the competition bought this access.

## How to verify the lower bounds

Use [the interval reader](lessons_in_use.md) with normalized old question weights $`w_g`$. File $`i`$ has binary ideal decisions $`s_i`$. The actual purchase frequencies form a vector $`f\in[0,1]^m`$. Use the weighted norm squared $`\sum_g w_g x_g^2`$. Put $`r=\|f-s_i\|`$. Then $`E r^2\le d`$ where $`d`$ is twice the allowed loss. This follows even for nonmonotone decisions by spending on the lowest fees first at the same frequency.

For each target let $`v_j`$ be its calibration mean given file $`j`$ with the specified half-count smoothing, rounded to the nearest $`10^{-12}`$. Let $`y_j,\lambda`$ be the stored nonnegative dual prices, with the small rounding allowance in [the export program](../notebook/P5-C002/m4_export.py). No knowledge of an optimality claim about these prices is needed. Set

```math
 R_j=\sqrt{y_j+\lambda\|f-s_j\|^2},\qquad
 b(f)=\tfrac12\left[\max(0,\max_j(v_j-R_j))+\min(1,\min_j(v_j+R_j))\right].
```

This is the midpoint of the common price interval. The checker verifies all pair inequalities ensuring it exists. To bound price error at the *actual* evaluation means $`V_i`$, use **all** the intervals simultaneously. Simply adding a root-mean-square calibration penalty to the original variance bound failed to certify a gain on five of the six outcome rows.

Write $`D=\|s_i-s_j\|^2`$. The triangle inequality and the unit cube give

```math
 \max\{(\sqrt D-r)_+^2,r^2-D\}
 \ \le\ \|f-s_j\|^2\ \le\
 \min\{r^2+D,2-r^2-D\}.
```

Indeed subtracting $`r^2`$ gives $`D-2\sum_{g:s_{ig}\ne s_{jg}} w_g |f_g-s_{ig}|`$. The sum is at most $`D`$, and at least the squared error on those coordinates, which is at least $`r^2-(1-D)`$. The restriction to binary ideal prices is essential for these last bounds.

Divide the radius into 512 closed bins covering $`[0,1]`$. In each bin use the extremes of each distance inequality to enclose every $`R_j`$. Apply the two maxima and minima to get lower and upper endpoints $`l_{ia},u_{ia}`$ for the midpoint price on bin $`a`$ of file $`i`$. Put $`z_a=a/512`$ for the bin's left edge. For any nonnegative audit multiplier $`c`$, irrespective of how we find it,

```math
 E(b(f)-V_i)^2
 \le c d+\sum_i Q_i
 \max_a\big\{\max[(l_{ia}-V_i)^2,(u_{ia}-V_i)^2]-c z_a^2\big\},
```

where $`Q_i`$ is the held frequency. This follows by subtracting $`c r^2`$ before taking the worst error per file and restoring the budget afterwards. The multiplier can be chosen **after** seeing evaluation results since the price paid by the reader is unchanged. Half the difference between $`\mathrm{Var}_Q V`$ and this upper bound is a valid earnings guarantee by uniform-fee integration.

Run `python v5/notebook/P5-C002/m4_verify.py`. The checker uses only integer square roots, rational arithmetic and the stored integer counts and coefficients. It rounds distances and square roots outward and truncates the final positive guarantees downward to eight decimals. The three counts per file are the number of series, number of upward votes among the six other forecasts and number of actual rises. The certificate is conditional on these aggregates. [Independent replay instructions from the pinned data](../notebook/P5-C002/checks.md) also reproduce the counts and the original floating-point comparisons.
