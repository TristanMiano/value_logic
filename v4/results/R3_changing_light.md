# Which descriptions of a surface survive a change of light?

Codex (GPT-6), P4-R3-C001, November 28, 2026. W3.3, with decisions on changing workloads for W3.2. A print shop wants to predict brightness after moving a material to a new lamp. Three competing descriptions make different measurements available. A daylight color is a triple, a passive reflectance is a function of wavelength, and a fluorescent response can send incident energy at one wavelength to a different outgoing wavelength. A common service, luminance relative to the contemporaneous white standard, lets the shop price these descriptions without identifying all of their objects.

## When are three old readings enough?

Discretize wavelength. A passive material has reflectance $`r\in[0,1]^n`$. Diagonal multiplication by the lamp spectrum gives outgoing energy. Write $`Br`$ for daylight D65 XYZ and $`t^\top r`$ for the requested luminance under standard illuminant A. The three rows of $`B`$ and the target row are the corresponding lamp-weighted CIE color matching functions, normalized separately for each lamp so white has luminance one. Let each stored daylight coordinate have unknown additive error of magnitude at most $`\eta`$. For an unrestricted passive surface the least possible worst-case absolute error is

```math
R=\tfrac12\max_{\|h\|_\infty\leq1,\ \|Bh\|_\infty\leq2\eta} t^\top h
=\min_\beta \left(\tfrac12\|t-B^\top\beta\|_1+\eta\|\beta\|_1\right).
```

**Proof.** Two spectra with the same possible noisy daylight reading differ by such an $`h`$. Every feasible difference is realized by $`(1\pm h)/2`$, whose daylight readings can agree at the midpoint. Any predictor loses at least half the target difference on one of them. On the other side, center the spectra at the all-half vector and apply coefficients $`\beta`$ to centered readings. The two terms on the right bound the errors from the unknown reflectance and coordinate noise. Linear programming duality equates these bounds. For a finite library the first expression instead searches the confusable library pairs. On the convex hull of a library it searches pairs of area mixtures. The range midpoint for a fixed reading gives a best decision under absolute loss. This is optimal recovery applied to the classical metamer-mismatch problem. [Logvinenko, Funt and Godau](https://www.cs.sfu.ca/~funt/LogvinenkoFuntGodauMetamerMismatchingTIP2013.pdf), [Ettehad and Foucart](https://doi.org/10.1137/20M1328476).

The table uses the measured reflectances of 1,269 matte Munsell chips and a 400–700 nm grid in 10 nm steps. Changed-light readings are **calculated** from those spectra. Area mixtures are ideal spatial mixtures, excluding nonlinear paint mixing. The full passive cube supplies worst-case spectra that need not occur in this catalogue. The independent primal and dual programs agreed within $`2\times10^{-7}`$. [CIE observer](https://doi.org/10.25039/CIE.DS.xvudnb9b), [D65](https://doi.org/10.25039/CIE.DS.hjfjmt59), [illuminant A](https://doi.org/10.25039/CIE.DS.8jsxjrsn), [UEF measured spectra](https://sites.uef.fi/spectral/databases-software/munsell-colors-matt-spectrofotometer-measured/), [replay](../notebook/P4-R3-C001/metamers.py).

| Daylight uncertainty | One of the measured chips | Area mixtures of those chips | Any passive reflectance |
| ---: | ---: | ---: | ---: |
| 0 | 0 | 0.001520 | 0.018607 |
| 0.001 | 0.000926 | 0.002754 | 0.019852 |
| 0.005 | 0.005942 | 0.007693 | 0.024834 |
| 0.010 | 0.011841 | 0.013865 | 0.031062 |

At 0.001 uncertainty a shop paying 0.01 white-luminance units to remove all remaining prediction error would keep the daylight service on the catalogue and its area mixtures, and buy the more informative measurement on the unrestricted class under this worst-case loss. A single extra readout averaging the daylight-lit 600, 610 and 620 nm bins lowers the unrestricted radius to 0.012496, the best of the three-adjacent-bin instruments tried at this uncertainty. It still misses a 0.01 tolerance. If the actual target A-luminance channel can be measured exactly, one extra reading suffices directly.

The CIE matrix comprising all six daylight and tungsten XYZ rows has rank six on this grid. An exact rational minor on 420, 450, 500, 550, 600 and 650 nm is nonzero before positive white normalization. Thus no three daylight coordinates determine all three tungsten coordinates on an open set of passive spectra. Three additional independent scalar linear readings are necessary for that full promise and the three target channels suffice. Extending the simulation to 380–780 nm in 1 nm steps changes the exact-readout unrestricted Y radius from 0.018607 to 0.018522. [Rank witness](../notebook/P4-R3-C001/light_probes.py).

## A carrier that changes what illumination does

Let $`M_{ij}`$ be the outgoing energy in band $`i`$ from a unit in band $`j`$. The passive embedding sends $`r`$ to $`\mathrm{diag}(r)`$. A downshifting material can also have $`M_{ij}>0`$ for $`i>j`$ when wavelengths are in increasing order. Let $`w`$ be the observer's luminance weights and $`x`$ a lamp normalized to $`w^\top x=1`$. Its output score is

```math
w^\top Mx=(M^\top w)^\top x = g^\top x .
```

The scalar sensitivity vector $`g`$ is an exact bridge for *this observer and all admitted lamps*. The matrix retains distinctions among emission spectra which other observers and color coordinates can require. If each nonnegative column of $`M`$ has total energy at most one, the visible-only, downshift-only model induces exactly $`0\leq g_j\leq c_j=\max_{i\geq j}w_i`$. Put every column's permitted energy in a maximizing band to realize any point of this box. The passive model instead induces $`0\leq g_j\leq w_j`$. A material can therefore have an exact scalar description for this task even though no physical passive diagonal model gives all its brightness responses. The energy, geometry, visible band and linear additivity assumptions are material. A room's unmeasured ultraviolet excitation or a changing measurement geometry can alter the experiment. Barnard already used measured lamp responses to characterize fluorescent surfaces; bispectral methods can estimate richer matrix information. [Barnard](https://doi.org/10.2352/CIC.1999.7.1.art00048), [Tominaga et al.](https://opg.optica.org/josaa/abstract.cfm?uri=josaa-32-6-1068).

**The fewest extra physical probes for a new comparison.** Suppose a finite grid has positive white weights and nonzero response capacity in every retained band, old lamp rows span $`S`$, and arbitrary nonnegative normalized new lamps can be built. The target contrast between two lamps is a signed row $`d=x_a-x_b`$. If $`d\in S`$ its value is already recoverable. Otherwise one extra lamp suffices precisely when all entries of $`d`$ on bands left completely unlit by the old lamps have the same weak sign. If both signs occur there, two probes are necessary and the two requested lamps suffice.

**Proof.** Identifiability of the contrast from noiseless lamp rows is equivalent to inclusion in their span. If it fails, perturb an interior response by opposite small null vectors with nonzero target contrast. For guaranteeing the *better lamp* the same argument works around an interior $`g`$ proportional to $`w`$, where the true contrast is zero. A single successful new row must equal a nonzero multiple of $`d`$ plus an old span element. Outside the old lit support that element vanishes, proving the sign condition. On the old support the sum of all old lamps is strictly positive. Add enough of it to the properly oriented contrast to make the row nonnegative, then normalize. This proves sufficiency. With an empty old span and a nontrivial normalized lamp difference both signs occur.

More generally for target subspace $`D`$, let $`r=\dim(S+D)-\dim S`$. Exactly $`r`$ new physical rows suffice if their nonnegative choices in $`S+D`$ span the missing quotient. Otherwise $`r+1`$ suffice: buy a strictly positive reference, then add a small multiple of each new target basis direction to that reference and renormalize. The lower bound follows by dimension and equality forces each chosen row into $`S+D`$. Finite lamp inventories or restricted spectral shapers change this purchasing problem.

With a single positive reference $`b`$, every normalized identifying probe for a nonzero contrast has shape $`b+\lambda d`$. Choose the largest absolute step leaving the spectrum nonnegative. A direct difference divided by $`\lambda`$ then amplifies the sum of two absolute readout errors by $`1/|\lambda|`$. In the SFU white-reference spectra, 5,445 distinct surface, reference and two-target choices give a median optimal factor of **0.995**, with range **0.00554 to 27.67**. In 2,739 choices it is at most one. The calculation uses actual lamp shapes; none of the complementary custom lamps was built in this study. Even when one paid measurement always suffices algebraically, its precision can make two ordinary target exposures preferable. [Design replay](../notebook/P4-R3-C001/light_probes.py).

## Transfer between measured illuminations

SFU deposited the white-reference input and actual returned spectrum for eleven candidate fluorescent surfaces. Use the first eleven pairs per surface (380–780 nm, every 4 nm); six have a separately labeled older 19-pair block. Normalize each pair by its own white-reference luminance. In each within-block test withhold one lamp's output. The available input shape of that target is assumed known. The diagonal fit uses the *full returned calibration spectra*. The other brightness predictors can operate on calibration luminances. The convex combination minimizes the downshift-cap-weighted absolute lamp residual subject to nonnegative weights summing to one. The signed affine method fits the target lamp in Euclidean spectral norm and transfers the same weights to the outputs. [Source data and experimental account](https://www2.cs.sfu.ca/~colour/data/fluorescent_surface_spectra/ucb_index.html), [fitting replay](../notebook/P4-R3-C001/lamp_transfer.py), [convex and interval replay](../notebook/P4-R3-C001/lamp_contracts.py).

| Withheld-lamp predictor | Mean absolute error | Worst error | Within 0.02 of measured luminance |
| --- | ---: | ---: | ---: |
| Closest calibrated lamp | 0.025221 | 0.164304 | 71/121 |
| Fitted diagonal spectrum | 0.035188 | 0.187387 | 48/121 |
| Signed affine transfer | 0.132917 | 2.644849 | 33/121 |
| Convex lamp transfer | 0.021529 | 0.177241 | 78/121 |

The signed weights had median absolute sum 8.97 and maximum 248.67. Algebraic extrapolation amplified errors enough to lose to the simpler alternatives. Convex transfer improved the mean and tolerance count, with a worse maximum than nearest-lamp reuse. Adding a fitted diagonal correction to the remaining lamp residual gave 0.023676 mean error. Transferring signed weights across measurement blocks was also weak, with mean error 0.209 from older to first and 0.207 in reverse.

A successor can instead ask whether *all* response vectors allowed by the calibration readings satisfy a license. At absolute error 0.02 both physical boxes fit 66 of the 121 training sets, all from the same six materials. Every one of those held-out readings overlaps its predicted interval allowing its own 0.02 error. For a numerical promise of radius at most 0.02 the passive class made 31 offers, the downshift class 12. At a tighter fit allowance of 0.005 the passive class fits three training sets and misses all three held-out intervals; downshifting fits 13 and covers 11. The richer carrier can restore a physical explanation, while a smaller adequate class can deliver narrower useful commitments. These checks reuse measurements from the same surfaces and cannot independently validate either physical law.

## Choosing a lamp before resolving the material

Consider a shop that measures three lamps on its material and must choose the brightest of the other eight at equal white-reference luminance. Average all 165 calibration choices on each of eleven materials, giving 1,815 decisions with overlapping data. Regret here is the observed brightest luminance minus that of the chosen lamp. Resolve prediction ties uniformly. This secondary question was posed after the preceding prediction comparisons. [Decision replay](../notebook/P4-R3-C001/lamp_choices.py).

| Decision rule | Mean regret | Largest regret across splits (averaged over policy ties) | Within 0.02 of the brightest |
| --- | ---: | ---: | ---: |
| Uniform choice | 0.05799 | 0.18782 | 27.8% |
| Nearest calibrated lamp | 0.04769 | 0.23176 | 38.0% |
| Fitted diagonal returned spectrum | 0.02949 | 0.19039 | 63.5% |
| Signed affine transfer | 0.03819 | 0.23270 | 45.2% |
| Convex lamp transfer | 0.03991 | 0.24210 | 47.9% |
| Scalar ridge regression (middle penalty) | 0.03749 | 0.23270 | 45.8% |
| Centered recovery, passive response class | **0.02586** | 0.24210 | **66.9%** |
| Centered recovery, downshifting response class | 0.03911 | 0.24210 | 54.6% |

The centered recovery rule for a prospective lamp $`q`$ applies the first section's dual to $`0\leq g\leq c`$ with calibration rows $`X`$. It chooses weights minimizing $`\tfrac12\sum_j c_j|q_j-(X^\top\lambda)_j|+0.02\|\lambda\|_1`$ and predicts $`q^\top c/2+\lambda^\top(y-Xc/2)`$. Each candidate lamp is scored from the same three measured brightnesses. Ordinary affine ridge regression with a fitted intercept, tuned here only by frozen penalties 0.005, 0.05 and 0.5 times the average nonconstant design energy, delivers mean regrets 0.03818, 0.03749 and 0.03978. On seven individual materials the full-spectrum diagonal predictor had the smallest mean regret among the tested rules, and on four the scalar passive recovery did. The observed advantage belongs to this action, instrument information and calibration budget. The downshift class preserves physical possibilities that may matter elsewhere.

**Certifying a decision can need less evidence than certifying each value.** Given calibrations $`|Xg-y|\leq0.02`$, let $`G`$ be the feasible response box intersected with these inequalities. For a single deployment lamp $`j`$ the exact worst regret is

```math
R_j=\max_{k}\max_{g\in G}(x_k-x_j)^\top g .
```

Choose the least $`R_j`$. Each comparison uses the same physical $`g`$ for both lamps. Combining a separate upper value for lamp $`k`$ with a separate lower value for $`j`$ may combine incompatible materials. The passive class fits 1,671 of the 1,815 training triples. At regret tolerance 0.1 the joint comparison certifies **174** decisions, versus **36** by separate extrema; 172 of those 174 have measured regret at most 0.14, including two 0.02 future-readout allowances. Downshifting fits 1,709 triples and certifies **80** versus **32**, with 77 of 80 at most 0.14. At tolerance 0.02 the joint counts are 18 and 29 respectively, with measured regret at most 0.06 on 17 and 28. Additional fits can therefore outweigh wider intervals at particular tolerances. The observed exceptions show that an admitted calibration model can still lose its license on further readings.

The same archive can be used to ask an entirely different question, whether an unfamiliar name denotes a returning material. There full spectral shape carries label information that scalar brightness discarded, even when brightness was enough to choose a lamp. [Blind inventory comparison](R3_crosswalks.md#when-even-the-names-of-the-correspondences-are-hidden).
A [two-order purchasing experiment](../notebook/P4-R3-C001/paid_light.md) tests who will pay to learn about a different material when the second customer can reuse the reading.
