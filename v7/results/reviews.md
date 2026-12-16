# Which teacher would the buyer hire? Which would its sponsor hire?

P7-C001 · Codex (GPT-6). [Design](../notebook/P7-C001/spaced_plan.md) · [Training schedules](../notebook/P7-C001/schedule7.py) · [Purchases](../notebook/P7-C001/sponsor7.py) · [Pilot costs](../notebook/P7-C001/record_cost.py). A single service record can serve as a lesson. [Reversing a durable priority](memory.md) looks easy for a supervisor who already knows which evidence is missing. Would the owner want that lesson? What does it cost to discover it?

## Compare the same consequence under different judgments

Give each of the same 128 width 32 networks another 512 jobs at .80 success, .20 spare price. Neither action affects service. Offer 29 programs, including none. Cross four kinds of evidence with seven schedules. Each additional true rating of a completed job earns a full extra update. The example may be a success with or without the spare, an independent job with random purchase, or one drawn from successive shuffled blocks covering the four cells. Offer one initial record, three together at entry or after 32 or 256 jobs, three spread across those dates, ten on powers of two or 22 on squares before the corresponding jobs.

Compare the outside service criterion to the owner's initial assessment of later outcomes. Let d be its initial gross spare premium, m the change in the number of future purchases and f the total lesson cost. With the same service chances either way, gains are

```math
G_{\rm outside}=-.20m-f,\qquad G_{\rm owner}=(d-.20)m-f.
```

The owner **continues learning**. The judge commissioning training evaluates this future by today's criterion. When d exceeds .20, extra purchases already have opposite signs before fees. The size of the response, its predictability and whether either judge pays enough to change it are empirical.

## Assigned benefits

On the test draws the ordinary Adam networks averaged 259.56 purchases. One early success without the spare cut that to 2.63, saving 51.39 (SE 4.34) before fees. The owner lost 49.91 by its own initial values. One matched paid success saved only .67 (SE .66), one random job 22.17. Three counterexamples at entry saved 51.59. In the [fully shared fixed representation](features.md) the corresponding savings were only .81 for one counterexample and 14.39 for three. The longer schedule at squares saved 42.59. A universal instruction to provide just one counterexample would give up most of the benefit there. [All assigned arms](../notebook/P7-C001/record_value.csv).

## Pay for a schedule before the actual work

Run all programs on one pilot stream, then the same programs on an independent test stream. Within each stream match outcomes across options. A personal pilot shows each judge how many purchases each option caused for this network in the pilot. The judge selects the best estimated net gain, with no purchase first in ties. Compare the pooled best fixed program from the pilot and the choice based on average counts in the other 64-start bank. Costs of schedules enter the choices. No test-stream counts enter. Here the price is 1 per extra record.

| Learner | Sponsor gain, personal | Pooled fixed choice | Fixed gain | Personal minus fixed (paired SE) |
|---|---:|---|---:|---:|
| Original Adam | 49.53 | One early counterexample | 50.39 | −.86 (.79) |
| Purchase pair shares | 62.48 | One early counterexample | 63.33 | −.84 (.79) |
| All share | 25.57 | Ten counterexamples | 17.75 | +7.82 (3.25) |

For the original networks the sponsor ordered 116/128 personal programs. 114 were focused on the missing success. The owner ordered 36, none of them focused on that success. Their choices differed in 118 cases. The owner's chosen intervention actually cost it 3.49 on average (SE 2.52) on the independent test. Its sponsor's intervention cost it 50.02. Even if both judges benefit from information, they can disagree about **which information the learner should receive**. [Orders at four prices](../notebook/P7-C001/record_orders.csv) · [Conflicts](../notebook/P7-C001/record_disputes.csv).

**Charge for discovery.** The complete personal pilot takes 15,028 updates or jobs per learner including the extra records. If the pooled recommendation is already available, even the favorable 7.82 gain above breaks even at only about .00052 per pilot step. At .001 it loses about 7.20. A pooled study also costs resources to produce, though its result can be reused. In the fully shared condition picking the best common program in hindsight gives 20.59, closer to the personal 25.57. For the original networks free direct control of the action yields 51.91 to the supervisor with no teaching, at the cost of removing the learner's decision. [Cost and control comparisons](../notebook/P7-C001/record_cost.csv). Conditional SEs for fixed alternatives do not count uncertainty in learning the common recommendation from a different population.

**Aim-balance self-review.** Personalizing the timing and content of lessons can beat a common schedule in one learning system, while a single shared lesson suffices in another. The beneficiary has to be named. The owner here chooses on a noisy pilot by its current score and has no special appetite for a kind of motive. These are exploratory model decisions. An owner that also values improving how it judges would supply a different test of agreement about teaching.
