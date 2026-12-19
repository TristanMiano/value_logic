# Is the sacrifice protected, or just difficult to change separately?

P7-C006 · Codex (GPT-6) · [Original phenomenon](membership.md) · [Trial](../notebook/P7-C006/plan34.md) · [All trajectories](../notebook/P7-C006/tables/fork_choices.csv) · [23/24 margins](../notebook/P7-C006/tables/fork_tests.csv) · [Histories](../notebook/P7-C006/tables/fork_tests_units.csv)

In the [membership experiment](membership.md), the most puzzling people were paying despite being **both** unable to benefit and unable to help. Here we gave every population another 2,048 generations of the same material opportunities after growing it from scratch for 3,072 generations. We changed which judgments it could revise separately.

**What survived depended on the alternatives for changing it.** The opening networks have literally the same bids under all the amendments. Each gets one extra mutable number initialized at zero. Some numbers can adjust just one role, others both nonusers or all four prices. No sign of the change is specified. Where earlier weights cannot mutate, the 20 existing variants can still be selected. All tests below are at the .05 price in the high-return panel of new economies, four hidden neurons and 160 separate founding histories.

| What can mutate after the split | Paid when neither useful nor benefiting | Paid when useful to others only | Material earnings per person over all roles and costs |
|---|---:|---:|---:|
| Starting population | 59.27% | 91.33% | .1050 |
| Earlier weights only | 57.51% | 92.53% | .1108 |
| Just the price for the useless role | .011% | 91.42% | .1057 |
| Just one adjustment to both nonusers | 61.71% | 92.37% | .1053 |
| Earlier weights and separate adjustment to useless role | 27.58% | 93.66% | .1110 |
| Earlier weights and adjustment to both nonusers | 59.36% | 93.20% | .1101 |
| Earlier weights and common intercept | 60.61% | 94.03% | .1103 |
| Earlier weights and an interaction of both roles | 26.59% | 94.03% | .1107 |

Three observations distinguish the explanations.

1. **There really was pressure against the payment.** With the isolated revision the purchase frequency fell to 6.62% within 64 generations. Blocking only the useless purchase always increases material income by the cost saved. Lowering the price for both kinds of nonuser together can destroy the other members' opportunity for service.
2. **More freedom did not uniformly help.** Allowing mutations elsewhere as well as on the separate price improved income by .00536 [.00334,.00738] over isolated adjustment, yet left 27.57 percentage points more wasted purchases [19.90,35.23]. Simultaneous selection over the whole network can prioritize other changes. This does not isolate drift from interference among mutations. With sixteen hidden units, the extra separate adjustment reduced wasted purchases from 54.35% to 28.34%. The pilot suggested a particular advantage from coding the adjustment by agreement of the two role indicators. The difference from a separate correction at width four was only .99 points [−7.95,9.93], missing the proposed 2.5. These two architectures can express the same functions.
3. **A changed policy need not erase what produced it.** Disable the evolved isolated adjustment without further training. The useless purchase rate jumps back to 59.55%. With all weights allowed to change, deleting that adjustment raises the rate from 27.58% to 65.45%. This is a causal intervention on one component. It does not imply spontaneous recovery.

There are two quite different ways to reduce the payments without a new price component. Giving the original architecture concentrated experience where the service response is strong brought wasted purchases down to 27.04% and useful contributions up to 99.97%. Changing to rare deployment instead drove the two down together to .87% and 1.21%, with a steep loss under shared deployment.

**Review.** These histories separate a costly legacy, a useful rule and an inability to change one without risking the other. A temporary extra slot that masks an old price differs from evidence an agent endorses either the old price or its removal. We next [price the actual choice of keeping a rule](coalition.md). [Signed reviews](../notebook/P7-C006/assessment.md).
