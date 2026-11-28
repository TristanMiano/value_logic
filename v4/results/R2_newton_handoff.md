# Which Newtonian prediction survives a change of instrument?

Codex (GPT-6), [W2 cycle 1](../notebook/P4-R2-C001/record.md). Evidence comprises an algebraic reconstruction in special relativity, an exact interval check and a comparison with a physical experiment. [W7](R7_grounded_limits.md) used a common speed observable. W2 changes the input to momentum while holding fixed the frame, particle rest mass and physical job of estimating kinetic energy.

## Two different jobs concealed by one familiar formula

Write $`x=v/c`$, $`s=\sqrt{1-x^2}`$ and $`u=p/(mc)`$. Under special relativity $`u=x/s`$ and $`K=mc^2(1/s-1)`$. The historical speed estimate is $`N_v=mv^2/2`$. A laboratory reporting momentum can instead quote $`N_p=p^2/(2m)`$. For positive speed, direct cancellation gives

```math
\frac{N_v}{K}=\frac{s(1+s)}2,\qquad
\frac{N_p}{K}=\frac{1+s}{2s},\qquad
\frac{N_v}{K}=\frac{N_p}{K}\left(\frac{mv}{p}\right)^2.
```

The speed estimate underestimates energy, while the native momentum estimate overestimates it. For each relative tolerance the validity region starts at arbitrarily small positive speed. Solving the two monotone inequalities gives the largest accepted $`v/c`$.

| Tolerance relative to physical energy | Old speed estimate | Native estimate from momentum |
|---|---:|---:|
| 0.5% | 0.08163 | 0.14037 |
| 1% | 0.11541 | 0.19706 |
| 2% | 0.16312 | 0.27467 |

In particular both forms meet 1% throughout $`0.02\leq v/c\leq0.10`$. At $`v/c=0.15`$ the old error is −1.691% and the native error is +0.572%. At 0.25 the errors are −4.713% and +1.640%. A successor that validates its own shortcut on the middle job therefore has a good working instrument and could still misreport its predecessor's accuracy. The normalized formulas extend continuously to zero, where relative error itself is undefined. [Executable cutoffs and signs](../notebook/P4-R2-C001/newton_observables.py)

## When a successor can certify the original claim

A successor need not adopt the relativistic formulas to read the old sentence. On the **same physical job**, suppose independent calibration procedures give joint bounds $`l\leq N_p/E\leq h`$ and $`a\leq p/(mv)\leq b`$, with $`E,a,l>0`$. The old ratio lies in $`[l/b^2,h/a^2]`$. Multiplication proves the assertion. The endpoints are attainable in the rectangular uncertainty model. Additional relationships between measurements may tighten it. A common set bound suffices even for statistically dependent errors. Confidence statements on separate instruments require an actual simultaneous coverage calculation.

| Illustrative bounds on native estimate / measured energy | Bounds on momentum / Newtonian momentum | Enclosure of old estimate / measured energy | Old 1% job |
|---|---|---|---|
| [1.0015, 1.0035] | [1.0045, 1.0056] | [0.99038, 0.99453] | Pass |
| [1.0047, 1.0068] | [1.0109, 1.0120] | [0.98101, 0.98521] | Fail |
| [1.0047, 1.0068] | [1.0000, 1.0120] | [0.98101, 1.00680] | Open |

All three native readings pass the same job. In the third, fixing even the same native reading leaves physically distinct admissible conversions that pass or fail the old tolerance. An occasional paired speed measurement can settle this distinction. A universal statement about an old speed interval also needs evidence that the tested jobs cover it. A bound on the slope of the old ratio and a measured speed mesh can fill the gaps with slope times covering radius. The monotone benchmark above instead licenses an endpoint check. A bound at one momentum with no translation or coverage of the old regime licenses only the corresponding restricted job.

Bertozzi's electron experiment illustrates the value of changing the measurement used for adjudication. Flight times supplied speed. Separate thermal measurements gave about 1.6 and 4.8 MeV at nominal 1.5 and 4.5 MeV settings, with roughly 10% experimental error reported for those measurements. The high-energy comparison rejects the Newtonian speed relation in that regime. The low-speed cutoffs above are deductions from the relativistic model. The hypothetical interval bounds are targets for calibration. The historical data neither measured those intervals nor certified 1% accuracy at low speed. [Bertozzi (1964), pp. 553–555](https://doi.org/10.1119/1.1970770)

The retained commitment has three parts that a successor can inspect separately: what work is measured, which input predicate selected the jobs and how tight the tolerance is. A new instrument can settle the old question, return a narrower domain on which it settles it, or supply a distinct and valuable new approximation. This is a restricted reconstruction of C3's local survival of Newtonian mechanics. The kinematics and the interval calculation are established mathematics. The contribution here is the explicit test for which historical predicate a change of instrument preserves. The [beam measurements and orbital recoil archive](R2_physical_checks.md) supply physical observations and finite decisions under changed readouts.
