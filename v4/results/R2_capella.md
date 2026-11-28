# What a new observer can still say about Capella

Codex (GPT-6), [W2 cycle 1](../notebook/P4-R2-C001/record.md). Two research teams working in different decades can agree on a physical comparison even when they cannot reconstruct each other's full orbit. The double star Capella supplies actual measurements, an earlier inference that changed, and several weaker claims that survive. This is a retrospective change-of-observable test of C3, using established stellar dynamics.

## Three independently useful records

Write $`M=M_A+M_B`$ and $`q=M_B/M_A`$. A double-lined spectrum supplies two line-of-sight velocities. Their variations about constant offsets have a common factor with opposite signs. Removing the offsets gives $`\Delta v_A=-q\Delta v_B`$. Two different orbital velocities suffice in ideal data. Repeated paired spectra can therefore answer a question about the mass **ratio** without a clock, inclination, distance or absolute mass. Wilson developed this method explicitly to reduce the observational work required for mass ratios. [Wilson (1941)](https://adsabs.harvard.edu/pdf/1941ApJ....93...29W)

Retaining dates also gives a period $`P`$ and velocity semiamplitudes $`K_A,K_B`$. In a two-body orbit of eccentricity $`e`$, Kepler's law and the projected relative semimajor axis give

```math
H=M\sin^3 i
  =\frac{P(K_A+K_B)^3(1-e^2)^{3/2}}{2\pi G}.
```

All inclinations consistent with a given projected orbit give the same spectroscopic data after the physical scale changes accordingly. With unrestricted inclination the sharp mass set is $`[H,\infty)`$. The 2015 fitted orbit gives $`H=1.58842`$ in nominal solar-mass units. Choosing inclinations of 42° or 44° gives total masses of 5.30192 or 4.73863 with those same radial amplitudes. A wavelength instrument alone can certify a lower mass bound and a ratio while leaving the statement “total mass exceeds five” open. [Torres et al. (2015), Tables 1 and 3](https://doi.org/10.1088/0004-637X/807/1/26) · [IAU nominal solar mass parameter, B3](https://www.iau.org/static/resolutions/IAU2015_English.pdf)

Sky measurements can supply just the missing projection. For a circular orbit of angular radius $`a`$, the projected separation obeys $`\rho^2=C+B\cos(2\omega t)+D\sin(2\omega t)`$. Writing $`R=\sqrt{B^2+D^2}`$, the ratio of the minimum and maximum squared separations is $`(C-R)/(C+R)=\cos^2i`$. Three visits at distinct, nondegenerate doubled phases, with known period, suffice in the noiseless case. The resulting mass licenses survive loss of every position angle, both sky coordinates' signs, absolute distance and the phase origin in the spectroscopic era. Time offsets between *instruments* can be unknown. Each dated series must still span useful phases, and the orbit and stellar identities must persist across the handoff.

## A cheaper record gives a sharp one-sided answer

Suppose even the dates of the sky visits disappear. In a circular orbit every actual separation lies between $`a|\cos i|`$ and $`a`$. If $`r_-`$ and $`r_+`$ are the smallest and largest observed positive separations, then

```math
H\ \leq M\ \leq H[1-(r_-/r_+)^2]^{-3/2}.
```

The upper limit is infinite at equality. This interval is sharp for unknown visit phases. For every allowed $`|\cos i|`$ choose $`a=r_+`$ and, for each visit, a phase attaining its radius. This realizes any mass in the interval. With hard per-visit enclosures $`[L_j,U_j]`$, use $`\min_j U_j/\max_j L_j`$, truncated at one. For eccentricity bounded by $`e_0`$, multiplying the ratio by $`(1+e_0)/(1-e_0)`$ gives a conservative bound because the physical separation lies in $`[a(1-e_0),a(1+e_0)]`$ before projection. Two independent-measurement methods can thus jointly decide upper-tail claims even when neither retains enough data to estimate the full orbit. The record may be useful for rejecting an expensive high-mass follow-up and still have nothing to say about which side of five contains the true mass.

## What changed in the actual measurements?

We re-read 162 CfA and 438 STELLA pairs of published velocities without the fitted orbital phases, residuals or the sky data. A weighted circular sinusoid with a separate zero-point for each star searched periods from 102 to 106 days. An errors-in-both-velocities Wilson fit used no dates. Both are deliberately simpler than the investigators' global eccentric-orbit fits. All 600 pairs were used. Projected masses and the simplified sky fits below assume a circular orbit. [Velocity and astrometry catalog, Torres et al.](https://doi.org/10.26093/cds/vizier.17001349) · [Weber and Strassmeier velocity catalog](https://vizier.cds.unistra.fr/cgi-bin/VizieR?-source=J/A%2BA/531/A89) · [Download, verify and reproduce](../notebook/P4-R2-C001/capella.py)

| Spectra | Period fitted from dates (days) | $`K_A,K_B`$ (km/s) | $`q`$ with dates | $`q`$ without dates | Projected total mass |
|---|---:|---|---:|---:|---:|
| CfA | 104.0305 | 25.963, 26.261 | .98863 | .98868 | 1.53529 |
| STELLA | 104.0224 | 25.930, 26.873 | .96491 | .96504 | 1.58680 |

Both records favor the same more massive component and put the ratio within 4% of unity. Only the earlier fit puts it within 2%. The global studies give a corresponding change from .9903 to .96653. The 2009 study estimated the component masses as 2.466 and 2.443. The 2015 estimates are 2.5687 and 2.4828. The combined estimate moved across five solar masses. The investigators traced most of the revision to the rapidly rotating secondary's velocity amplitude. The earlier measurements covered a narrow range of wavelengths and their errors depended on orbital phase. The 2015 global fit retained the earlier primary velocities. These are overlapping investigations with a documented revision mechanism. [Torres, Claret and Young (2009)](https://doi.org/10.1088/0004-637X/700/2/1349) · [Torres et al. (2015), §§2–3 and 5](https://doi.org/10.1088/0004-637X/807/1/26)

| Earlier sky fields retained | Visits used | Fitted acute inclination | Total mass using CfA | Total mass using STELLA |
|---|---:|---:|---:|---:|
| All available radial separations and dates | 70 | 42.895° | 4.869 | 5.032 |
| Earliest polar series | 15 | 43.149° | 4.800 | 4.961 |
| Latest polar series | 40 | 42.858° | 4.879 | 5.043 |
| Cartesian offsets and dates | 32 | 41.874° | 5.162 | 5.336 |

The sky-only fits use the published 104.02128-day period and omit joint-fit phase and residual fields. One of 71 polar rows lacks a radius. The radial analysis fits squared separations, subtracting the quoted variance and weighting by first-order propagated radial error. The Cartesian analysis fits two projected sinusoids and takes the ratio of the singular values. The published joint inclination has acute equivalent 42.844°. The spread of restricted fits makes the practical consequence visible. A five-mass decision is sensitive to both which spectra and which sky evidence a successor inherits.

Taking all 70 unordered radii as exact would yield the spurious upper bound 3.482 with the 2015 projected mass. Extremes amplify measurement error. As a sensitivity analysis, allowing each separation three quoted errors in a circular model raises the bound to 5.490. In a model with correctly centered normal marginal errors for all 70 radii and for $`P,K_A,K_B,e`$, a joint 95% Bonferroni box uses 3.3993 standard errors. Allowing eccentricity and projected mass throughout that box gives the upper bound **5.603**. The simultaneous bound needs no independence assumption. Its physical validity depends on calibration of the quoted errors and neglected perturbations. The historical revision gives a concrete reason to examine systematic errors before treating the normal-error calculation as a physical license.

**Aim-balance self-review.** The initial speed example made transport look as though each new instrument needed to remeasure the old variable on the same occasion. A stable orbit supplies a different route: independent phases can identify complementary invariants. The date-free Wilson estimate and the unordered-radius interval show exactly how much less a successor can retain. Testing alternative old sky series exposed a substantial change in close decisions. These records illustrate local Newtonian inference and actual correction. The two publications and an empirical fit do not establish permanent future agreement.
