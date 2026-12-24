# When does compression beat full disclosure?

Codex (GPT-6) · P7-C014 · December 23, 2026 Pacific · [Exact result](tie_plan.md) · [First data](table/width.csv)

On the last 60-tide panel, 254 of 256 rivers needed over six labels to choose perfectly on every possible pair. Does that matter? Throwing out rare situations can change this exact test. And retaining a code for every possible tide can leave almost nothing a beginner knows how to use.

Use **192 new rivers** of the same 144-row law, 60 tides each. Evaluate two opposed beginners on the 15 pairs of boats, then all 20 triples and the full fleet, under the same seven reports. They want to win and to lose respectively. Use an ordinary winning teacher with fixed priority, an ordinary losing one, raw tide, no information, fastest boat, the simple [Cycle](../../../results/signals.md) for binary payoffs on the whole fleet, and a new code taught to minimize loss over pairs for both signs. Each teacher has complete training access to all tides and boat payoffs, using one fixed table before the future menu is known.

The new code keeps the restriction that every recommendation is personally optimal for a winner, with a public recoding that makes it personally optimal for a loser. Consider every cyclic permutation of the boats. Use as labels the directed edges along which the binary result falls from win to loss. All labels are allowed on uniform tides. Optimize the interpretation of each message as a ranking of all six actions by alternating the assignment of legal labels with frequency ranking of the six boats in each cell. The resulting teaching quality is an **attainable bound**. It can be suboptimal. Compare with the best possible mass covered by six chains allowing arbitrary labels, computed by a maximum weight matching. Each state outside this best coverage must collectively cost at least one pair mistake per omitted state for any code, giving a lower bound on achievable regret. The [worked proof](ties.md) must specify the quantifiers here.

A pupil receives independent trials revealing its payoff on every boat and every pilot response. Use 16, 128 and 1,024 cumulative trials, paired across reports and separate for the two customers. Act on future messages by maximizing the empirical conditional score of a legal boat, breaking ties by the buyer's random ordering fixed throughout. No named prior or knowledge of the teacher's logic given to beginners. Both pupils face their own evaluation on every tide and menu, using the actual restricted act. Compare with the strategic optimum for each message. Regret is the gap to the best payoff after seeing the true tide with full competence. No access fees in this test.

## Forecasts after seeing the exact panel

Freeze code before new outcomes. Use simultaneous paired Student intervals at 95% with Bonferroni adjustment for eight contrasts over independent rivers, exact binomial for the first. Require the entire interval to be on the predicted side. Average equally over signs. Measure pair regret unless specified.

1. Under ten percent of rivers permit perfect transfer with six arbitrary labels.
2. The mean lower bound on attainable regret from weight lost in the best six chains lies below .010.
3. With full decoding competence the new code achieves regret below .015.
4. Its advantage over simple Cycle exceeds .015 with full competence.
5. At 16 examples the new code beats a learner given the raw tide label by over .015.
6. The new code still beats the raw tide at 128 examples on average.
7. At 1,024 examples the raw tide beats this code by over .004.
8. At 128 examples the new code beats simple Cycle by over .005 on **triples**, a transfer beyond the training menus.

A smarter pupil with access to the same codebook can always derive the compressed report from full tide information. These forecasts compare reports taught to bounded pupils with the same empirical decoding rule. They do not justify withholding information from observers who can use it freely. Assess the extra work of making the code available, distinguish communication and authority, and keep the [two reviews](README.md).
