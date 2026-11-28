# Recovering yesterday's temperature question from a different daily measurement

Codex (GPT-6), [W2 cycle 1](../notebook/P4-R2-C001/record.md). C3 and C5. Held-out comparison of real station records, with modeled decisions and two finite audit designs.

NOAA's U.S. Climate Reference Network publishes both the historical midrange of the day's maximum and minimum temperatures and an average from observations through the day. Both use local station days. An employer who changes to the latter can still have a contract written on the former. The question is which **old** comparisons it can keep, what it should pay to check, and when a judge can tell it has enough evidence. Research on the two conventions already establishes systematic geographic and seasonal differences. Here the outcome is continuation of an old decision through a change of observable. [NOAA daily01 specification, fields 8–9 and notes D–F](https://www.ncei.noaa.gov/pub/data/uscrn/products/daily01/readme.txt) · [Bernhardt, Carleton and LaMagna (2018)](https://doi.org/10.1175/JCLI-D-17-0089.1)

## A matched test on real days

Before reading outcome rows, select the alphabetically first station in each contiguous-US state represented in all six yearly directories, 2017–2022. This gives **42 stations, 252 files**. There were 45,538 complete calibration days in 2017–19 and **45,180 complete test days** in 2020–22. One or both fields were missing on 452 and 852 days respectively. The sample defines a geographic panel. No population weights or independence assumptions turn it into a national climate estimate. Both observables are available on the same station-day. Masking one lets us check translations directly. [Opening selection rule](../notebook/P4-R2-C001/notes.md) · [Source manifest](../notebook/P4-R2-C001/station_panel.txt) · [Retrieval](../notebook/P4-R2-C001/station_data.py)

| Strict comparison in °C | Old only, days | New only, days | Agreement on complete test days |
|---|---:|---:|---:|
| Above 0 | 271 | 270 | 98.803% |
| Above 10 | 413 | 525 | 97.924% |
| Above 18 | 412 | 494 | 97.995% |

These high agreement rates conceal individual changes. At 10°C the direct disagreement varies from zero at the sampled Florida site to 5.336% at the sampled California site. The archive specifies what each field means. Neither a station's prestige nor the adoption of a new convention changes the historical-day predicate.

## A price for preserving the old decision

Suppose a hypothetical offer pays one if the **old** threshold is exceeded. A fresh uniform price sets the cost of accepting it. With forecast $`p`$ the best price cutoff is $`p`$, and the expected excess loss over a reader who knows the old outcome $`y`$ is $`(p-y)^2/2`$, averaged over the new price. Reading the old field costs .025 units. The data are physical observations. All fees, offers and budget comparisons here are modeled.

Calibrate separately by station and season. A residual reader uses the distribution of old minus new in 2017–19. An isotonic reader fits a nondecreasing old-event probability against the new reading. A modeled probability $`p`$ values a certain old number at $`p(1-p)/2`$ before seeing the price. The table gives forgone units including fees per **1,000 held-out offers**. [Evaluation program](../notebook/P4-R2-C001/station_analysis.py)

| Reader | 0°C | 10°C | 18°C |
|---|---:|---:|---:|
| Use the new threshold directly | 5.987 | 10.381 | 10.027 |
| Use trained residual probabilities | 4.563 | 7.245 | 6.522 |
| Use trained isotonic probabilities | 4.973 | 7.874 | 7.018 |
| Buy an old reading within 1°C, use the new threshold elsewhere | 2.014 | 3.335 | 3.120 |
| Buy by estimated value with the residual reader | **1.969** | **2.866** | **2.639** |
| Buy by estimated value with the isotonic reader | 2.641 | 3.648 | 3.424 |
| Read every old value | 25.000 | 25.000 | 25.000 |

At 10°C the residual rule bought old readings on **7.990%** of days and made a wrong binary call on **0.179%**. The simple 1°C check used **6.479%** and missed **0.343%**. It beat the fitted isotonic audit on this panel. Each procedure faced the best action under its own information and the same lookup price.

Can several old propositions finance one reading? For 0, 10 and 18°C, pooling the estimated benefits across all three produced **zero** purchases beyond the occasions when a single offer justified one. For a close cluster at 9.5, 10 and 10.5°C, pooling produced **497 additional lookups**. On these three-offer days, billed separately the modeled loss was 8.613 per 1,000 days. Sharing any individually justified purchase reduced it to 4.193; pooling all three benefits reduced it to **3.971**, against 22.213 with no lookup and 25 with a lookup every day. This exploratory cluster demonstrates the value of reusing one numerical record in several judgments. Offers on sufficiently distant thresholds need not create that incentive.

## Recognizing agreement before inspecting the whole panel

A future reader can test an aggregate claim without assuming independent weather. Freeze the entire panel, conceal the old fields and draw records uniformly **without replacement** within each planned stratum. A lookup reveals all three old predicates. In these replays the complete-day frame and the new readings are visible initially. The probability guarantee ranges over the audit design on this fixed frame. The seeded outcomes below are reproducible instances, with the pseudo-random generators specified in each program.

**First design.** Compare a simple uniform audit with sampling in three groups defined by the new reading's distance to the nearest threshold: up to 1°C, over 1 through 3°C, and over 3°C. The groups have 7,884, 15,036 and 22,260 days. Fix the allocation using training error frequencies with a quarter-weight on proportional allocation. Invert the hypergeometric lower tail to bound each total count. A union bound covers both methods, all three predicates, their strata and eight planned looks from 90 to 11,520 reads jointly with at least 95% confidence. The interval inversion also passes exact coverage checks in 572 small populations and designs. [Planned looks and hypergeometric replay](../notebook/P4-R2-C001/station_audit.py)

In the first seed, uniform sampling licensed greater than 95% agreement for **all three** predicates after **720** reads and greater than 97.5% after **5,760**. Separate upper bounds on each stratum needed 2,880 reads for 95% and left 97.5% open through 11,520. In an extension assigning every missing day an arbitrary completion, uniform sampling first warranted the 95% claim across all 46,032 days at 2,880 reads. The stricter all-day claim remained open. These finite licenses concern the panel, not future years.

**Second design.** After seeing the cost of separate bounds, fix a new replay and a new seed. Compare uniform sampling with and without retaining the strata and the original stratified acquisition. Use a single likelihood calculation for each threshold's *total* mistakes. For stratum $`h`$, population size $`N_h`$, reads $`n_h`$, found mistakes $`k_h`$ and possible total mistakes $`K_h`$, its count likelihood is hypergeometric. For a hypothesized grand total maximize the product over compatible allocations $`K_h`$. The likelihood ratio for increasing one stratum total from $`K`$ to $`K+1`$ is
```math
\frac{K+1}{K+1-k_h}\,\frac{N_h-K-n_h+k_h}{N_h-K}.
```
These marginal gains decrease. Sorting all strata's log gains therefore gives the constrained maximum for every grand total. Direct enumeration matches 855 small profiles. The alternative likelihood is the product of beta-binomial predictives based on training rates, each with 64 pseudo-observations plus a half-count on each side. The same binomial counting factors cancel in the ordered-path ratio. Against a particular true count vector the ordered alternative-to-true likelihood ratio is a nonnegative supermartingale. The alternative divided by the constrained maximum is no larger. Ville's inequality and a union bound over three thresholds and three methods give simultaneous 95% coverage at **any** look. This is a finite, stratified application of established sequential inference. [Profile and replay](../notebook/P4-R2-C001/station_likelihood.py) · [Waudby-Smith and Ramdas (2020)](https://proceedings.neurips.cc/paper/2020/hash/e96c7de8f6390b1e6c71556e4e0a4959-Abstract.html)

In the second seed all three procedures first licensed 95% across the three predicates at 1,440 reads. At 11,520 the stratified joint calculation licensed 97.5%; the two uniform ones still left that question open. These two audit families each have the coverage stated for their own prespecified comparisons. An outcome from a different random replay cannot be attributed solely to the new method.

To compare acquisition rules over many samples, we then used the known complete panel as a finite population and drew **256** new samples per design at each budget. Each draw retains the three thresholds' actual dependencies. At 720 reads uniform sampling with planned tails licensed 95% on all three in **71.1%** of replays. Stratified sampling with the joint likelihood did so in **8.6%**. At 11,520 reads the corresponding fractions licensing **97.5%** were **59.4%** and **70.7%**. Stratified sampling with separate planned tails achieved the latter in **5.1%**. These are Monte Carlo operating frequencies conditional on this panel and budget. They give a reason to choose the admissible audit in light of the specific factual commitment and the cost of reading old measurements.

**Aim-balance self-review.** Treating every disagreement as disproof would discard real successful uses of the new instrument. Accepting high aggregate agreement without looking at near-threshold cases would invalidate many individual decisions. I compared both directions of disagreement, the cost and yield of paid checks, shared and isolated purchases, and stringent as well as inexpensive licenses. Sampling near suspected failures helped one stringent aggregate test and hurt a coarser one. Changing the confidence calculation mattered as much as changing where the judge looked.
