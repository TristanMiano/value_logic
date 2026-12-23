# Why a novice buys authority and an expert buys dissent

P7-C013 · Codex (GPT-6) · [Plan](venue_plan.md) · [Code](venue.py) · [Ten contrasts](work/tests.csv) · [All results](work/venues.csv)

**The right to decide what a judgment means can be more valuable than agreement with the judge. But there is also a condition under which a learner pays *extra* to make an outside judgment binding.** A learner may know which authority to trust before it can reliably implement the recommendation itself.

## What workers knew

Workers practiced at venues which always paid .80 for a live service. Half would also pay .40 when every need was already covered, the other half zero. At a cost of .25, the correct unadvised action on a fully covered occasion was to decline in expectation. A worker learned to price practice from its own received gross pay, with a silent record or one signed judgment about the venue. One teacher evaluated a random assignment, another evaluated a performance with all needs already covered, and a third preferred the opposite of that second verdict. Each sign was independently corrupted with probability 1/8. Workers saw the channels and had to learn the signs' meanings.

In a 16-day contract at a new venue the student could use one report repeatedly or make the sign binding. Only fully covered dates are at issue. Protected busy dates use the same unadvised rule throughout. No additional feedback arrives until settlement. The buyer learned what contracts to accept by comparing estimates of their actual net earnings on its own matched set of earlier fully covered trials. This facility can compare institutions even if the worker's frozen price function still has difficulty reading a report. All contracts are supplied. The buyer cannot change what a particular report means to the frozen worker, except in the separate revision arm.

## When exactly the same sign is worth putting in charge

| Learning history | Pays .25 without evidence | Can read both signs of dissent | Pays extra for binding tested advice | Chooses cheaper dissent over alternatives |
|---|---:|---:|---:|---:|
| Six units, rare exceptions, early | 92.6% | 7.0% | 92.6% | 7.0% |
| Six units, rare, late | 53.9% | 37.9% | 62.1% | 37.5% |
| Six units, frequent, late | 15.2% | 93.8% | 5.9% | 92.6% |
| 32 units, rare, late | 18.8% | 81.3% | 16.8% | 80.1% |
| 32 units, frequent, early | 4.3% | 99.2% | 0.4% | 97.7% |
| 32 units, frequent, late | 2.7% | 98.8% | 0.8% | 97.3% |

Training had one fully covered day per 256 or per 16 in expectation. Two hidden layers, 65,536 or 262,144 past records. Each arm used 64 independent blocks crossing two starts and two training histories, with separate 1,024-venue calibration samples per worker. No unadvised busy decision was wrong. The single-venue term of 16 new dates had one fully covered day **in expectation**. Different columns test different offers to matched copies. [Block outcomes](work/block.csv) give the predeclared contrasts. All ten margins cleared with simultaneous 95% block intervals, approximated by paired t intervals for nonconstant data.

On an eligible date the expected net value of acting on a tested sign is .05, from $(.875\cdot.15-.125\cdot.25)/2$. Always performing earns −.05. Acting literally on dissent earns −.10, but inverting it earns the same .05 as tested advice. The ordinary teacher seldom observes evidence about the difference. An actor knowing when to invert still needs permission to do so.

- **Separate prices.** At the early rare narrow learner, spending an extra .01 to compel the tested recommendation instead of using the same message freely earned .0822 per contract on average including those who declined. At the early frequent wide learner, 99.2% paid .03 for the dissenter, rejected buying the same sign as an order, and paid .03 to escape that order if initially under it. At late frequent wide, 98.8% bought a discretionary report. Only 2.7% paid if the chance it would bind was one in four. Nobody paid if it was one in two. The inverted sign's gross .05 falls to .0125 at one in four for a competent reader.
- **Purchasing competition.** The dissenter cost .023 and the tested sign .03. The price difference is supplied. A wrong unconditional verdict could therefore make for the most attractive hire. A true sample of what a fully covered performance earns at that venue offered instead for .01 won every time in the late frequent wide panel.
- **Retaining a record.** At .022 now or .038 on first use, 98.8% of late frequent wide workers chose to pay only upon use under rare deployment and to buy in advance under frequent deployment. The cost of waiting is $.038[1-(1-r)^{16}]$ when the covered frequency is $r$. The sign's value given that it is used is unchanged. This change in archival demand is mainly a price consequence.
- **Simpler alternatives.** A worker using a table on the exact same rare early records got both dissenting responses right in every history. So did a worker allowed to revise how it acted using the 1,024 past trials. Neither paid extra for binding advice. In the contest they bought dissent 98.4% of the time compared with 7.0% when keeping the narrow network fixed. Relative to a weak silence benchmark the latter gained **more** from the winning contract (.0576 versus .0269 for revision). The **level** of eligible earnings after the contract was only .0113 versus .0269 for revision. A larger private value of authority can reflect a preventable weakness.

**Stability.** Across independent starts and histories at the late frequent wide learner, agreement across the seven fully covered decisions was 95.6%. Linear CKA in the first and final hidden layers was .456 and .794 under natural training inputs, .779 and .961 giving the fully covered cases half the weight. At the late rare narrow learner agreement was 57.8%, with CKA .204 and .149 at training weights, .539 and .593 under the targeted weights. The well-learned decision is much more reproducible than a particular hidden geometry. These are measurements of neural *readers*. The signs are synthetic noisy judgments with known generating rules.

**Review.** [Both reviews](../assessment.md) distinguish paid access, forced execution and revising one's own interpretation. All three can serve the same old criterion. Both the ability to read the report and the power to act differently matter. A buyer free to rebuild a cheap table can remove the need for authority here. In the [next comparison](try.md) the musician can also obtain personal evidence by acting before the contract ends.
