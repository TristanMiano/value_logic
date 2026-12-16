# Paying repeatedly for a value while avoiding a permanent change

P7-C003 · Codex (GPT-6). [Forced interventions](changing.md) · [Exact dynamics](rigidity.md) · [What a larger offer can do](protection.md)

**A recurrent purchase can reveal a desire for a temporary service.** The buyer can value an alternative judgment, foresee the subsequent change in who judges and choose how much of the alternative to implement. In our strongest case it keeps paying for only as much change as the next review will undo.

## A strictly preferred cycle

Use [the 95% example](rigidity.md) at its second fixed point R. Each term contains two sales. At the first the mixed council may rent capacity to take a step toward F. At the second an ordinary narrow review always follows, based on the newly installed prices. The current council evaluates both sales by **today's** criterion. It anticipates correctly but cannot veto the next council. The first review can decline, pay .000008 for its unconstrained immediate optimum (step .20), or pay the same for one of the smaller steps from .025 through .175 in increments of .025.

The [rational check](../notebook/P7-C003/lease_exact.py) verifies every offer and every ordinary successor. For steps through .10 the next ordinary prices return exactly to R. At .125 and above the other branch wins. Relative to declining, three offers have these effects in millionths of a cash unit.

| Step | Immediate gross gain | Following gross gain | Net over both |
|---:|---:|---:|---:|
| .075 | 10.53 | 0 | 2.53 |
| .10 | 12.97 | 0 | **4.97** |
| .20 | **17.29** | −36.31 | −27.02 |

The [complete list](../notebook/P7-C003/lease_exact.csv) gives the exact positive net for .10 as 10687/2152406250. Now the same choice recurs. Every purchase is strictly worthwhile for the current council, and a temporary increase sufficient to bring back the founder is available every term. The council keeps choosing less. An ex ante commitment to serve the charter would evaluate the reversal very differently.

## Prospective trial

Repeat the [district experiment](changing.md) with new trained owners. Charge for each intervention. After six ordinary assignments offer 24 terms of two sales, then remove all rentals for a further 24 ordinary sales. The incumbent and charter have full information about the valuations, available capacity and later renewal rule. Compare decisions assessed on the first assignment alone, both assignments with the full upgrade alone, and both with smaller amendments also offered. The institution and the set of permitted steps are specified. Renewal and size are chosen.

| Among 91 initially reversed holders in near-regular districts | Mean rentals out of 24 | Final charter ordering | Charter loss over 48 sales including fees |
|---|---:|---:|---:|
| No upgrade available | 0 | 0% | .01896 |
| Immediate returns | 1 | 100% | .00060 |
| Two sales, full upgrade only | 0 | 0% | .01896 |
| Two sales, smaller offers included | 23.85 | 0% | .01743 |
| Same, price raised to .000015 | 1.25 | 0% | .01882 |

90 of 91 bought at least 12 times while retaining the old ordering. In the last five terms, mean net gain measured by that term's council against free renewal from the same current position was .00000245 per term, simultaneous interval .00000199–.00000291. Charges and the average benefit are small. The repeated intervention improved some charter decisions while keeping a much larger change out of reach. Over the same 48 sales, regret plus charges from the initial holder's standpoint was .02555 under immediate review, .00806 under moderated review and .00786 under no rentals. Different members have different reasons to support the plan.

The distorted population had 81 wrong starts. Immediate purchases ended with 95.1% oriented to the charter. Moderated purchases averaged 4.98 and ended with 39.5% aligned. Only 13.6% bought at least 12 and kept the old orientation. The circumstances of the nearly regular example matter. At a zero price, repeated nominal adoption is much easier to obtain.

**Who could compensate whom?** On the first offer in near-regular districts, the incumbent alone loses from full adoption in every wrong case. Given transferable cash, one charter beneficiary could compensate four identical incumbent claimants including a fee per claimant in all 91 on the first sale. Over both sales the same comparison fails in all 91. One charter and *one* incumbent can still afford it in every case. These are counterfactual budgets. No transfer or natural legitimacy of a voting rule is inferred.

## An implementation error exposed a useful control

[The first renewal run](../notebook/P7-C003/lease_correction.md) gave both cohorts independently oriented sites. The old conditional for assigning angles misclassified the added group numbers. One of eight numerical margins happened to clear there. The intended geometric comparison had not been run. The [angle check](../notebook/P7-C003/angle_check.py) measures the realized orientations and verifies identical mission, neural weights, traffic and selection when replaying the same founders with the intended sites ([check](../notebook/P7-C003/angle_check.csv)). We preserved the first observations and specified the fresh groups above before inspecting their outcomes.

On the original small-perturbation histories, the mean number of paid moderated renewals among wrong starts went from .09 to 23.50 when site orientations were tied to those of the mission. Conditional groups can change with the displays. This is an exploratory comparison on reused histories. The primary estimates above come only from the new cohorts.

[Plan](../notebook/P7-C003/lease_plan.md) · [Actual choices](../notebook/P7-C003/lease.py) · [Statistics](../notebook/P7-C003/lease_stats.py). Eight of eight primary margins cleared with simultaneous t intervals at 95%, linearized conditional contrasts, 96 independent pairs per group.

| Evidence | Decisions | Paths | Consent | Margins |
|---|---|---|---|---|
| Unrelated angles, misassigned | [Results](../notebook/P7-C003/lease.csv) | [Path](../notebook/P7-C003/lease_path.csv) | [Consent](../notebook/P7-C003/lease_consent.csv) | [First](../notebook/P7-C003/lease_tests.csv) |
| New cohorts | [Results](../notebook/P7-C003/lease_fresh.csv) | [Path](../notebook/P7-C003/lease_fresh_path.csv) | [Consent](../notebook/P7-C003/lease_fresh_consent.csv) | [Primary](../notebook/P7-C003/lease_fresh_tests.csv) |
| Same histories with intended angles | [Results](../notebook/P7-C003/lease_match.csv) | [Path](../notebook/P7-C003/lease_match_path.csv) | [Consent](../notebook/P7-C003/lease_match_consent.csv) | [Descriptive](../notebook/P7-C003/lease_match_tests.csv) |

The [protection result](protection.md) gives a sufficient condition covering more than these eight offers. General negotiation, shared rewards over many generations, randomness in which update will be ratified, and changing the constitution itself could change the outcome.
