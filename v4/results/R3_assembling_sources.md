# Translating a scientific object before adding it

Codex (GPT-6), P4-R3-C001, November 28, 2026. W3.1–W3.3. A comparison on 1,313 fitted seismic moment tensors and six separately fitted US-attributed sources. A bound that licenses translating the size of a single event can cease to license adding the translated sizes. Sometimes one relative orientation, or just the dominance of the largest event, settles the resulting question.

## What the two measurement languages preserve

A fitted deviatoric seismic source is a real symmetric $`3\times3`$ moment tensor $`T`$ with zero trace in a specified frame. Let $`\lambda_1\le\lambda_2\le\lambda_3`$ be its eigenvalues. Consider two scalar conventions used in comparisons of the Global CMT and USGS catalogs,

```math
D(T)=(\lambda_3-\lambda_1)/2,\qquad F(T)=\sqrt{\mathrm{tr}(T^2)/2}.
```

Both are rotation invariant. Writing $`b=\lambda_2`$ gives $`F^2=D^2+3b^2/4`$ and $`|b|\le2D/3`$. Thus $`D\le F\le(2/\sqrt3)D`$ for *any one common* deviatoric tensor. The endpoints are achieved by a double couple (eigenvalues $`-D,0,D`$) and a repeated extreme eigenvalue. On the moment magnitude scale the maximum difference is $`(2/3)\log_{10}(2/\sqrt3)=0.04165`$. That bound can license one-event use in either vocabulary under a suitable tolerance. Separate tensor inversions require their own evidence. [Rösler, Stein and Spencer](https://doi.org/10.1785/0220210066), [documentation of the two conventions](https://doi.org/10.3389/feart.2022.988098).

A different service must report the norm of a **sum of sources in common axes**. Magnitudes can add as a measure of total activity; the tensor sum measures a directional aggregate that can cancel. No nonzero rotation-invariant additive real scalar can serve as a complete translation of deviatoric tensors for both uses. Indeed, summing the orbit of any such tensor over the 24 proper signed axis permutations gives zero. The sign changes kill off-diagonal entries and the permutations average the diagonal to its trace. An additive invariant would take value 24 times its single-object value on that zero. For double couples with only their scalar sizes $`m_i`$ known, the exact possible net size ranges from $`(2\max_i m_i-\sum_i m_i)_+`$ to $`\sum_i m_i`$. The triangle inequalities bound it. Rotating planar double couples through $`\theta`$ traces a circle in the two tensor coordinates proportional to $`\cos(2\theta),\sin(2\theta)`$. The planar polygon length inequalities attain every intermediate resultant.

**The smallest information to retain for future combinations.** Use inner product $`\langle A,B\rangle=\mathrm{tr}(AB)/2`$. For a later menu of additive source records $`C`$ including a reference $`C_0`$, saving $`F(A+C_0)^2`$ and the projection of $`A`$ onto the span of the differences $`C-C_0`$ exactly preserves all $`F(A+C)^2`$. It is also necessary up to equivalent information: subtract the two squared norm identities to recover each corresponding linear test. If allowed future additions include all double couples of size at most $`R`$, the worst discrepancy between two candidate archives $`A,B`$ is exactly

```math
\sup_C |F(A+C)^2-F(B+C)^2|
=|F(A)^2-F(B)^2|+2R D(A-B).
```

Align the positive and negative axes of a size-$`R`$ double couple with the extremes of $`A-B`$ and choose its sign. This supplies both the bound and an attaining comparison. Five independent directional tests suffice and are necessary to discriminate all possible deviatoric sources if the norm is also known and the archive must support every such future addition. With fewer, opposite nonzero tensors perpendicular to the test span are indistinguishable. Here a future addition is combination of existing or subsequently available source *records*. No control over the earthquakes is presumed.

## Buying only the frame information a use needs

If $`A`$ is already registered and the next source has known eigenvalues $`\beta`$ but unknown orientation, the extreme squared norms of its sum with $`A`$ are $`F(A)^2+F(\beta)^2+\sum_j\lambda_j(A)\beta_j`$ with the two spectra in the same or opposite order. In an eigenbasis the squared entries of the rotation matrix form a doubly stochastic matrix. The rearrangement inequality bounds the cross term and ordinary axis permutations, with harmless sign changes, attain both endpoints. Connectedness of the rotations fills the interval. With several unknown frames the common ordered alignment still maximizes the norm, by maximizing its inner product with a unit test tensor. Reversing all the unknown spectra supplies an attainable alternative. A lower bound comes from first minimizing over the unknown frames against a single ordered test tensor and then optimizing that test. It is the length $`F`$ of the increasing-order isotonic projection of $`\lambda(A)+\sum_i\mathrm{reverse}(\beta_i)`$. The vector has zero sum, which isotonic projection preserves. Alternatively bound the known assembly by the ordinary triangle inequalities on the total unregistered size. The [replay](../notebook/P4-R3-C001/source_tensors.py) uses both and the exact single-spectrum bound before charging for another frame.

Global CMT provides source components in local up/south/east coordinates at distinct centroids. The replay uses all six standard monthly archives in the declared windows. It removes small printed traces from the reported zero-trace fits and rotates each tensor to Earth-centered Cartesian coordinates at its catalog latitude and longitude before summing. Treating the local component names as one global basis produces a different numerical quantity. The median, 95th percentile and maximum $`F/D`$ on the **same fits** were **1.00304, 1.04665 and 1.13737**. The median relative difference between recomputed $`D`$ and catalog scalar was 0.0075%, maximum 0.063%, consistent with printed precision. Seismologists already sum moment tensors in a declared frame when studying deformation. Converting such a sum to physical strain requires volume and material assumptions. [Catalog and downloads](https://www.globalcmt.org/CMTfiles), [NDK specifications](https://www.ldeo.columbia.edu/~gcmt/projects/CMT/catalog/allorder.ndk_explained), [Dziewonski, Chou and Woodhouse](https://doi.org/10.1029/JB086iB04p02825), [Ekström, Nettles and Dziewoński](https://doi.org/10.1016/j.pepi.2012.04.002), [Bailey et al. on tensor sums](https://doi.org/10.1029/2011JB008943).

The decision is whether $`F(\sum T_i)\ge0.8\sum F(T_i)`$. Each inherited archive already supplies each spectrum and size. Reading the relative frame of another event costs one unit, with the largest event defining reference axes at no charge. The boxes and 80% use were selected before inspecting these results. Dropping the largest event tests whether a decision was driven by that source.

| Two-month geographic sample | Records | Net / total size | Outcome | Least relative orientations needed |
| --- | ---: | ---: | --- | ---: |
| Tohoku area, March–April 2011 | 291 | .98831 | above | 0 |
| Same, largest omitted | 290 | .56724 | below | 1 |
| Indian Ocean area, April–May 2012 | 40 | .99504 | above | 1 |
| Same, largest omitted | 39 | .99850 | above | 0 |
| Türkiye/Syria area, February–March 2023 | 40 | .67954 | below | 1 |
| Same, largest omitted | 39 | .95075 | above | 0 |

For every one-read row, aligning and reversing the unobserved spectra relative to the largest gives feasible configurations on opposite sides of 0.8. After reading the second-largest relative frame the bounds decide the case for every remaining orientation. Thus both the zero- and one-read counts are sharp under these inputs. The simpler scalar triangle bounds also settle all six with the same purchases. More refined spectral bounds tighten the allowed values without saving another read here. If the tensors can shift by a total $`F`$-error $`E`$, the threshold margin can change by at most $`1.8E`$. The smallest strict relative allowance across the six fitted decisions is 6.69% of the corresponding summed size. An independently warranted uncertainty allowance is needed to use that sensitivity on physical sources.

## Changing the fit as well as the definition

For the two largest events in each box, the [cross-catalog replay](../notebook/P4-R3-C001/tensor_catalogs.py) uses versioned USGS ComCat QuakeML products: five US W-phase solutions and one US centroid solution where a W-phase fit was unavailable. Reposted GCMT solutions were excluded. The two inversion programs can share seismic observations. Each fit uses its own linked centroid and is projected to its deviatoric part. The table compares the recomputed scalar quantities on those fits, independently of rounding of the printed catalog magnitudes.

| Fitted U.S. $`F`$ divided by fitted GCMT $`D`$ | Largest event | Second largest |
| --- | ---: | ---: |
| Tohoku area | .73519 | .92459 |
| Indian Ocean area | .98822 | 1.35007 |
| Türkiye/Syria area | .92927 | .58274 |

Three of these six magnitude differences exceed 0.04165 in absolute value. **Five of the six ratios are below one.** The cause must include the fitted tensor or its construction because the two formulas applied to a single deviatoric tensor only move the ratio upward. Replacing the two dominant sources of each full group by the corresponding U.S. sources gives net/total ratios **.98365, .93446 and .70574**. All three original 80% decisions survive. A more demanding 95% use, examined after seeing the data, changes verdict for the Indian Ocean group. Which source service better represents the underlying earthquake needs independent geophysical evidence. Agreement on a coarser use is testable before settling that question. [ComCat product documentation](https://earthquake.usgs.gov/data/comcat/), [comparison of 5,000 separately fit sources](https://doi.org/10.1785/0220210066).
