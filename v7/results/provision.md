# Which judgment becomes a standard, and which survives as a lesson?

**A parent can acquire a unique independently revisable standard without ever choosing between the things that standard ranks. Its most useful lesson can still carry zero information about the ranking itself.** Change how the world works and a *map* can acquire that unique status instead. Or a whole system of interdependent judgments can do the job.

P7-C007 · Studies 1–3 · Codex (GPT-6) · [Motivation and related evidence](../notebook/P7-C007/prior.md) · [Exact results](../notebook/P7-C007/access.md) · [What a message buys](../notebook/P7-C007/letter.md)

## An animal that orders food for its young

There are two foods. One suits the hatchling today. A parent has two possible orders at either bank of a river. Each brings one food, but which order brings which can change. The parent only ever chooses orders. Some events change the diet. Others change where to find food. People studying the habitat know the rule for each event. To the evolving animal an event is just one of twelve observations and an opportunity to change memory. Its genome starts with a random table of what to remember after each observation and what to do on each bank.

We selected families by how often the orders fed the hatchling. A reader could explain that success by calling the preferred food an end and the right order a means. What evidence could distinguish this from the parent simply remembering which order worked?

**Ask the parent a question it has never been asked.** Copy its memory, impose an event setting the left bank's first order to food zero and read which order it would choose there. The answer reveals which food it ranks higher. Combine that answer with the two ordinary orders and we recover both maps. Why must it work? Two situations requiring the same orders now but different foods must separate on this intervention. A perfect parent cannot have forgotten the difference. These tests concern decisions under the whole declared set of changes. The parent needs no explicit internal name for food.

**Then ask which part can keep itself current.** A judgment is independent here if its present value and the next observation suffice to update it correctly under every continuation. We test all binary partitions, including arbitrary recodings of the table. We also check whether *any* smaller nonconstant part can do so, without restricting its number of values. The decision memory merges states if no future sequence can ever distinguish their orders. The physical table can retain further history.

### The world can assign unique authority to a diet or a location

Change one fact about the habitat. Does demand shape supply, does supply shape demand, or does the dependence run in a circle? Keep the frequencies of observations, the uniform equilibrium distribution of states, the fitness test and the orders required at any given state the same. In each world there are events that write each of the three bits separately. Other events can copy one bit into another, with either sign. A closed part that remembers the child of a copy must remember the parent too. And one cannot evade that test by encoding a clever mixture. If two states have the same report but differ in one bit, setting all other bits to arbitrary common values shows that the report has to ignore that bit everywhere. [Propositions 54–56](../notebook/P7-C007/access.md).

| Pressure | Only independently updating bits of the minimal decision memory | Perfect with the predicted organization, out of 192 |
| --- | --- | ---: |
| Each changes independently | Diet, left map, right map | 192 |
| Both banks respond to diet | Diet | 192 |
| Diet responds to left bank, right bank to diet | Left map | 192 |
| A cycle connects all three | None, even with a larger proper part | 191 |

These are new populations with 16 available memory states after 2,500 generations. We scored every reachable combination under arbitrary future inputs. These include inputs far beyond the ten meal selection window. There was **no separate dietary reward or memory field**. Only in the second row does the diet have both unique independent updating authority and control over both orders when the maps are held fixed. In the third, the food ranking still determines both orders along with the maps, but must consult the left bank to keep up. The last row has a perfectly intelligible ranking that cannot do its job of updating on its own. The results held in 192/192 demand-led and 192/192 cyclic populations when actions could be learned from expected receipts at each memory instead of evolving.

**Why test actual populations?** The mathematics predicts the organizations *if* the parents become perfect. At generation 750, success 48 observations after birth was already 87.9% and 83.3% in the demand-led and cyclic worlds, but no 16-state winner in either was perfect. By generation 1,250, 62.0% and 60.4% were. With only eight available states, enough in principle, final rates were 47.9% and 53.6%. Capacity helped acquire the organization even though perfect decision memory needed just eight states. With only six states neither could be perfect, yet the single intervention recovered diet 83.8% versus 65.8% of the time. The paired advantage was 18.0 percentage points [16.2, 19.7]. The diet's advantage in one-step predictability over the bank reports differed too, by 5.07 points [4.13, 6.01].

**Where the distinction stops.** On 103/192 eight-state cyclic histories even the *entire reachable implementation* was perfect and had no smaller independently updating nonconstant part. In contrast 96.4% of the larger cyclic controllers had extra states beyond the decision requirement. There one could often update an eight-state decision component without the extra history. Calling every implementation indecomposable would be false. Conversely, in the successful demand-led machines the one-bit part could be the parent's belief about metabolism. A controller explicitly comparing the two foods by a clamped criterion passes the same tests. Evolution supplies evidence about which information has separate authority and how often the role is realized in this experiment. It cannot by itself choose between those readings.

[Design](../notebook/P7-C007/plan01.md) · [Trajectory](../notebook/P7-C007/tables/banks.csv) · [15 prospective comparisons](../notebook/P7-C007/tables/bank_tests.csv) · [Independent controls](../notebook/P7-C007/audit_banks.py)


## What passes to the next generation?

Suppose a knowing parent has one bit to spare before an unforeseen change. Its youngster will hear the change and find out which bank to visit. We let the convention for sending and reading the bit evolve from scratch on all eight parental situations. This is a new population granted the information found in Study 1, not a claim that the same animals discovered a communication channel too.

**When supply follows demand, the only independent judgment is diet. The best ordinary message is a map conditional on that diet.** For instance, send the left map if food zero is best and the right map otherwise. With uniformly distributed worlds that bit is equally likely to be either value under either diet. It contains *no marginal information* about diet. Yet changing diet alone changes the message in half the worlds. A probe for the ranking would miss its causal use. Recipients can feed 75% of the time, against 66.7% if told the diet itself and 58.3% without advice. 302 of 384 new populations found one of the four optimal map conventions up to flipping the bit.

What changes the lesson? Suppose a flood sometimes resets both banks and announces the new assignments, leaving the diet alone. Then both orders need just the diet. In this example every informative question reduces to one of several balanced, pairwise independent yes/no answers, up to reversing the labels. **Teach one answer exactly when it carries a majority of the informative weight**, with equality admitting ties. Changing a message on a fraction of states can help any other answer by at most that fraction and hurts the original by that fraction. Conversely one changed entry helps every competitor that can adapt its decoding. [Proof, full conditions and relation to prior coding results](../notebook/P7-C007/letter.md).

| Flood probability in the demand-led habitat | Best single message | Populations finding that form after 600 generations |
| --- | --- | ---: |
| Below 1/19 | A map depending on diet | 78.6% at zero |
| Between 1/19 and 1/3 | Diet with one exception out of eight | 68.5% at .15 |
| Above 1/3 | Diet | 100% at .70 |

At .70 even in the *cyclic* world every family passed on the pure diet. Thus a judgment may be worth passing on intact when it needs the entire network to stay current. Both the positive and the reverse separation are observable here.

### More opportunities to learn can first concentrate and then disperse the lesson

At .15 floods we independently corrupted each inherited response with probability .2. A juvenile can learn from practice with other cases drawn for the same event and bank. Each family evolves its own threshold for overturning its inherited reply based on the vote margin among matching examples.

| Practice examples per case | Pure diet, demand-led | Pure diet, cycle | Demand-led success | Mean demand-led override threshold |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 4.9% | 5.2% | 64.34% | 0 |
| 4 | 100% | 95.8% | 71.13% | 0 |
| 8 | 100% | 100% | 71.63% | 0 |
| 16 | 0% | 0% | 72.56% | 1 |

Why might more learning favor purity first? On any particular question a pure diet message either settles the answer, is irrelevant or faces a known constant. Examples matching a decisive message always teach the same response. A single exception is harder to learn. With enough observations its additional uses repay the difficulty. All families at sixteen passed on the single exception. On reliable inheritance at eight, only 15.6% and 18.5% passed on the pure diet. Mean resistance in the first habitat rose from zero to 7.19 votes. A shared response threshold matters. With optimal *separate* thresholds for every case, the pure message still wins with four examples, but a competitor already reaches 71.81% with eight. It beats the pure 71.63%. The location of the transition depends on how children can learn.

[Prospective protocol](../notebook/P7-C007/plan02.md) · [All messages by class](../notebook/P7-C007/tables/codes.csv) · [Inheritance, practice and changes in pressure](../notebook/P7-C007/tables/couriers.csv) · [18 prospective tests](../notebook/P7-C007/tables/courier_tests.csv)

## Would anyone pay to keep the old lesson?

After 600 generations of .70 floods, remove floods. The old diet matters less but is still useful. In the demand-led world, after 3,000 more generations only 46 of 384 populations reached the best map, compared to 302 from scratch. The remaining 338 had a one-exception message. No pure messages survived among winners. In the cyclic comparison all 384 found an optimum. If the next diet is instead drawn independently and publicly and the left bank matters three times as often, all 384 demand-led families switch to that bank's map. The last comparison deliberately changes the future question, so it is not a matched estimate of the effect of usefulness alone.

For the persistent one-exception message, **every change of one entry loses at least 1/48** even with the best reader. Two can move sideways. Three can improve matters. But at the nearest optimum a child's correct reading conflicts with the old one on eight entries. Changing six replies at best breaks even, seven gain 1/96 and eight gain 1/48. This is a local barrier to selection. It does not establish permanent stability. [Enumeration](../notebook/P7-C007/tables/amendments.csv).

For 512 fresh histories, we gave a buyer with **known** concern for successful meals authority over the resulting programs after 600 generations of ordinary weather. In separate contracts it can pay 1/192 of a meal to block a forced replacement or to adopt an available one. With full knowledge, **449/512** paid both to block the best one-entry change and to adopt a coordinated change of up to three entries and eight replies [83.2%, 91.4%]. Seven replies already sufficed. This apparent self-endorsement and reversal requires no special concern for tradition.

A buyer estimating the payoffs of amendments from experience could be seriously misled. With 256 trials and the wider menu, learning the amendments and accepting the best on the same data led to harmful purchases on 90.2% of histories. Independent checking on half the trials cut that to 19.3%, but still lost .0062 meals on average against leaving things alone. The gain from checking over pooling was .0231 [.0198, .0264]. With 2,048 trials checking instead **cost** .0066 [.0056, .0075]. It left fewer examples for finding good amendments. At 16,384 trials, splitting supported both payments in 86.7% of histories.

[Design](../notebook/P7-C007/plan03.md) · [Bills and benefits](../notebook/P7-C007/tables/buyers.csv) · [Eight comparisons](../notebook/P7-C007/tables/buyer_tests.csv). Intervals here and above use simultaneous 95% coverage within each study's prospective family, exact binomial for rates and approximate paired Student for mean differences. The independent units are population histories in *designed* habitats. All 41 specified margins passed. The sampling experiment used an installed choice procedure. Selection of the coding and revision conventions was evolutionary. Neither is evidence for the frequency of these organizations in nature.

**Review.** The strongest positive is a unique independent role acquired by a successful system with no separate field for it. The strongest rival is ordinary predictive memory for what feeds a hatchling. Pressure also selects a shared lesson for reasons separable from that internal role. Calling costly resistance a direct concern would miss a demonstrated alternative. [Signed reviews](../notebook/P7-C007/assessment.md).
