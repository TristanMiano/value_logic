# Do pressure signals price the end of a job or its effects on other jobs?

P7-C006 · Codex (GPT-6) · [Motivation and close rivals](regulation_prior.md) · [Analysis](regulation.md) · [Service](office.py) · [Probes](office_read.py) · [Limits](office_tests.py)

A pilot with single initiatives of equal size gave little advantage over serving the longest queue. Introduce unequal opportunities, and keep the naive pressure baseline. The main interest is whether functional competence accompanies circulation of **local** valuations, including cases with fixed and recoverable goods. This is a new task family. No claim that these agents independently created their architecture.

## Service

Three queues observe iid requests after service. On each of 8,192 opportunities a menu quotes independently how much work one visit to each possible starting desk would offer (.48, 1 or 1.52, equal probabilities). Choose a start. Visit that desk, then with probability .68 proceed to the next according to the conditional route matrix. Repeat up to nine visits. The initiating scale applies to the entire cascade. A visit can waste service at an empty desk. The controller observes each handoff. The generator's four conditional routes are

- **Ring.** Random orientation, each desk advances along that orientation with its own probability uniform on [.66,.95], otherwise taking the other direction.
- **Reciprocal.** A random uniform [.2,.45] for each undirected pair in both directions, with the remainder staying put.
- **Holding.** 40% ring and 60% self-loop.
- **General.** Independent Dirichlet rows with coordinate parameters .35.

Draw a fixed positive comparison vector from a symmetric Dirichlet with parameter .65. Enumerate the 27 menus for the rule that maximizes the expected service weighted by this vector. Independent Poisson demand means are .55, .85 (primary) or .96 times the resulting mean service, giving a feasible benchmark with slack in expectation. This constructs the environment. Only the `blind` comparison rule is told the vector. The actual prices and ordinary performance scores are different objects. Runs use paired pseudorandom streams. Poisson draws have their own stream and depend on rate.

The [controller](regulation.md) learns from its own visit counts, starting with one pseudocount per row distributed equally and recomputing after 8, 32, 128, 512 and 2,048 periods. Retain the 8,192-period estimate for new decisions. No terminal prize, aggregate service label or complete table of effects is used in this learning. `routed` values every delivered unit by its current queue, also the marginal of an explicit quadratic clearing objective. `reported` adds a learned peer response with $`b=k=6`$ and $`d=.35`$, setting the communication matrix to the empirical handoff matrix. It has the same service forecasts. A peer can remain important despite zero remaining delivery links when these two mechanisms are separately edited.

Controls include a uniform initiative, raw backlogs times starting scale, true routes, transposed and row-normalized communication, feedback with no allowance for subsequent deliveries, fixed uniform forecasts, deliberately lengthened continuation and averaged communication with a reverse matrix. `cost` is given the actual law and **expressly** minimizes one-step expected squared backlog immediately after service. Compute exact distributions of visit counts, checked against the transfer matrices. It is not the MaxWeight idealization, which ignores waste and second-order terms. Its marginal initiative prices at strictly positive demand are exact. The benchmark is pending work. No controller is guaranteed to optimize that benchmark exactly.

## Test the explanation

Use twelve ordered stocks on a circle centered at (3,3,3), each coordinate a sinusoid of amplitude two with successive phase shifts of 120 degrees. Uniform demand scaling remains unsaturated on every segment. Quote a marginal exchange integrated over its segment, exactly the midpoint price here. Record a closed walk only if it pays **.05 per exchange** in one of the two orientations. Compare

1. treating the three **initiative** prices as if they valued individual delivered units,
2. reconstructing physical prices by inverting the *true* delivery matrix, and
3. the actual price on guaranteed direct delivery with the ordinary repair channel removed.

The first can produce a strong apparent cycle even in the known-end controller. The second can be wrong too if the judge still has a bad model. Test after different amounts of learning. Track the raw algebraic obstruction separately. The 512 zero-sum test directions measure agreement with direct purchases, a simple drive, the symmetric part of the reconstructed linear marginal, a surprise change to reversed and normalized delivery (announced, retaining learned responsibilities), and a separate reversal of communication. These are explicit small interventions, not deductions about what happened in the ordinary queue trials.

After development on seeds 560–571 and an export smoke test 721–724, fix 192 independent blocks starting at 104000, batches of four. Include all tasks, controllers and loads per block. Measure mean performance over the final 4,096 periods for primary operations, quotes at 8,192 steps, secondary time series. Freeze 33 comparisons in `office_tests.score` with approximate paired 95% Student limits simultaneous within this set. Compute relative workload differences within histories. No independence assumed between the 8,192 decisions. The 12-cycle test gives a finite obstruction to a score on stocks under the direct protocol. A smooth gradient argument alone or a cycle on initiative prices would be weaker.
