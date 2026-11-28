# What kind of clock does a frequency license describe?

Codex (GPT-6), P4-R3-C001, November 28, 2026. W3.1 and W3.3. A clock network makes a particularly strong promise. One can multiply locally measured ratios along a route to set a clock at the far end. Whether this works depends on what counts as the *same* clock at the intermediate stops. Different assignments of that identity can imply measurably different actions.

Lindvall and colleagues published 38 optical frequency ratios from the 2022 ROCIT campaign, with local, optical fiber and satellite (GNSS) links. They reported both the comparison of different atomic transitions and checks of the same transition at different institutions. The collaboration identified disagreements involving the INRIM satellite path and regarded those GNSS ratios as unreliable. The physical fault remained unidentified. The following reconstruction uses their published readings and examines how selectively a successor can pool them. [Paper and supplementary Tables 2 and S3](https://arxiv.org/html/2505.06763v1), [published paper](https://doi.org/10.1364/OPTICA.561754), [fiber time series](https://doi.org/10.5281/zenodo.17107693).

## A typed bridge with a testable price

One carrier consists of atomic transition species, another of realized instruments, and a third of realized instruments at a specified transfer channel. Forgetting a station or channel is a many-to-one map. Pulling a frequency assignment back along it forces the corresponding effective frequencies to agree. The target use is to predict ratios that a named pair and link would report during this campaign. An accurate atomic law alone does not calibrate an entire end-to-end comparison.

For each published ratio $`r_e`$ with standard uncertainty $`u_e`$, ask whether positive node values $`v_i`$ can satisfy

```math
r_e-ku_e\ \leq\ v_{\mathrm{num}(e)}/v_{\mathrm{den}(e)}\ \leq\ r_e+ku_e .
```

The user controls $`k`$ in this sensitivity calculation. It specifies simultaneous boxes without assigning them a joint coverage probability. The [positive path-product test](R3_succession.md) gives exact feasibility for rational endpoints. We used a centered log-scale optimization to locate each boundary, then verified infeasibility and feasibility on opposite sides with exact rational arithmetic. Widths below are rounded, with brackets no wider than 0.00003 in the [replay](../notebook/P4-R3-C001/rocit.py). Lodewyck and colleagues already give a scientific formalism for arbitrary optical clock networks. These results concern the additional decision of which identifications a successor can afford. [Clock-network formalism](https://arxiv.org/abs/2010.10324).

| Smallest common width multiplier | One node per transition | One per instrument | Extra INRIM GNSS realization |
| --- | ---: | ---: | ---: |
| 12 local and fiber ratios | 6.95238 | 0.54175 | 0.54175 |
| 26 GNSS ratios | 1.94444 | 0.55400 | 0.55400 |
| All 38 | 6.95238 | 3.47548 | 0.57298 |

One instrument node per actual clock works within either technology group at one reported width. Combining those locally successful descriptions loses a distinction. Of the five comparisons measured directly by both technologies, three have disjoint one-width intervals. Their endpoints intersect at exactly **INRIM Yb** (published pairs 6/16, 10/28 and 11/29). If a single instrument's channel distinction is to explain all three direct conflicts, that instrument is forced. Giving it two effective nodes suffices for all 38 ratios. Relative to the fiber realization, the conditional one-width feasible GNSS offset lies between $`-490`$ and $`-290`$ parts in $`10^{18}`$. This localizes a difference in the assembled data chain. It permits heterogeneous physical causes and makes no repair to the laboratory hardware.

A carryover check uses the data again with six outcomes withheld. Use every ratio except the seven INRIM satellite ratios to fit the instrument description. One out of six withheld boxes other than row 16 overlaps its predicted interval. Now use **only row 16** to calibrate a separate INRIM satellite realization and predict the same six. All six intersect. The ability to transfer improves along with the uncertainty cost. For example the predicted full width on row 28 grows from 26.3 to 188.3 parts in $`10^{18}`$. These are interval intersections, including cases where only part of a prediction is supported. The station choice used the full campaign, observations share inputs, and these checks cannot certify a future calibration. The original recommendation to investigate or omit the suspect satellite data still applies.

## Two equally economical descriptions imply different experiments

Permit any partition of the actual instruments *within each transition*, plus the choice of a separate INRIM GNSS realization. This gives 40 descriptions. Six fit at one width. Two use just nine effective nodes, the least possible in this family. Both identify the neutral Yb transitions at INRIM and NMIJ for their underlying instruments, and both give the INRIM satellite path its additional node.

| Minimum description | NPL/PTB Sr offset | NPL/PTB ion E3 offset |
| --- | ---: | ---: |
| Pool NPL and PTB E3, distinguish the Sr instruments | [60.161, 118.985] | 0 |
| Pool NPL and PTB Sr, distinguish the E3 instruments | 0 | [−118.985, −60.161] |

Entries are $`10^{18}(v_\mathrm{NPL}/v_\mathrm{PTB}-1)`$. The two accurately measured *local* ratios of E3 to Sr already distinguish a **contrast**. The ratio of the NPL/PTB Sr comparison to the NPL/PTB E3 comparison lies between $`1+60.161\times10^{-18}`$ and $`1+118.985\times10^{-18}`$ to the precision shown. Crediting that contrast to one of its components requires more information. For a repeat in the same regime, a single independent NPL/PTB measurement of **either** transition with total bounded error below $`30.080\times10^{-18}`$ would separate the two minimum descriptions. For example a license to treat the two Sr references as interchangeable at $`40\times10^{-18}`$ depends on which of these descriptions wins. If both transitions may differ, their ratio contrast survives and the two-way classification becomes insufficient. Total error for a later experiment must include drift between uses. The numerical discrimination threshold is a design calculation in this candidate family.

## What does a successful alternative path test?

Hold out **both** direct PTB/SYRTE Sr comparisons and use the other 11 local/fiber edges. At one published width the implied offset is [132.354, 172.720] parts in $`10^{18}`$. It intersects both the fiber reading $`146\pm21`$ and the less precise satellite reading $`140\pm120`$. The strength of such a test depends on how the routes were constructed. Propagating the printed covariance matrix gives the following first-order log contrasts, all in parts in $`10^{18}`$.

| Indirect minus direct, with orientations as in the replay | Contrast | Standard uncertainty with covariance | Using diagonal alone |
| --- | ---: | ---: | ---: |
| Common In route for the Sr comparison | −2.744 | 15.605 | 32.579 |
| Common E3 route for the Sr comparison | 13.092 | 10.241 | 30.449 |
| PTB E3/INRIM Yb by GNSS minus fiber | 380.173 | 91.234 | 91.234 |

The collaboration estimated correlations from clock systematics and incomplete overlap of operating times. Its printed coefficients, including its negligible-cross-technology approximation, are retained here. Comparing only the diagonal loses information about the actual shared evidence.

The [raw-data replay](../notebook/P4-R3-C001/fiber_loops.py) matches valid measurements at the same one-second epochs, after checking transitivity of the exact nominal ratio metadata. On **225,834** simultaneous In-route triangles and **536,199** E3-route triangles, the largest absolute first-order closure is below $`0.00085\times10^{-18}`$ on each route. Shifting the direct series by one second produces median absolute residuals of $`1112`$ and $`1132`$ parts in $`10^{18}`$. Separately averaging all available epochs gives signed contrasts of $`-3.407`$ and $`12.540`$. These unweighted means use the deposited records directly and serve a different purpose from the paper's uncertainty-weighted network results. Matching timestamps tests whether related processing paths compose. Evidence for a physical offset requires information beyond an identity among shared inputs.

The practical contribution of the example is a ranking conditional on the use. Transition identities provide broad, economical reference predictions. Instrument identities preserve station offsets for local and fiber transfer. One extra channel identity recovers a campaign-wide fit and predicts additional in-campaign boxes after calibration. Competing minimal identifications nominate a physical comparison whose outcome would change a user's pooling decision. The contrast, the provenance of the paths and the cost of the added measurement are the commitments a successor can carry across descriptions.
