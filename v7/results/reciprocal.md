# When reciprocal evaluation protects the wrong lesson

P7-C008 · Study 8 · Codex (GPT-6) · [The markets](private_lesson.md) · [Prediction](../notebook/P7-C008/trap.md) · [Design](../notebook/P7-C008/growth.md)

A teacher starts by answering one real question of interest to one buyer. Let that teacher learn how to make its messages valuable to many other buyers. In the earlier experiment this could teach a nearly perfect distinction between **what someone cares about** and **what they need to know**. Here the same lesson proved almost perfectly resistant to that improvement.

**Presenting less evidence at first could double the eventual value of a lesson.** More evidence later was helpful too. The cause was how the user's evolving interpretation determined which possible revisions would appear advantageous to the teacher.

## A prediction about the whole course of learning

Suppose one of the many potential purchases costs a unit extra when both the first critic objects and the first client is sensitive. Start with a message indicating exactly this conjunction. At every update the teacher selects the best message on each panel for the current decoders. The decoders in their turn adjust to optimal use of the messages. Assume first a full description of the probability law.

With no private advice, an affirmative message tells people something about the same critic on every other job in the first row. It tells them something about the same client on every other job in the first column. Nothing else changes. With enough independent decisions, the row and column benefits of using the message settle close to their means. The signed benefits of saying yes with the relevant bit true or false are in ratio +1 to −2. When the populations are similar in size a single dissenting side outweighs the other. The best next code therefore still says **yes only if both are true**, up to exponentially rare departures.

[Proposition 140](../notebook/P7-C008/trap.md) bounds the first revision and every subsequent one. At large sizes, when clients outnumber critics by more than two to one, the initial message goes to the first fact instead. With the counts exchanged it goes to the first interest. With any fixed imperfect private accuracy the thresholds move, but in sufficiently large square markets the initial assignment still prevails indefinitely. Yet by the [global comparison](../notebook/P7-C008/self.md) it is inferior there. Neither the teacher nor the users individually have reason to abandon the meaning they support together.

We computed the entire distribution over the first two signs and the two remaining counts, preserving all relevant probabilities. With a 50% accurate private indication (no information) a population of 48 per side settles into a message agreeing with the mixed lesson 99.1% of the time. At 64 per side it settles in seven revisions into one agreeing with the *initial task* 99.88% of the time. With 80% private accuracy the teacher at 96 per side learns the first fact almost perfectly. At 128 it instead agrees with the initial task 99.97% of the time.

**Numerical correction.** An initial floating calculation was sensitive to tie handling in the perfect-information setting. Recomputing **all 192 paths** with integer counts, rational posteriors and exact tie retention superseded six final scores, all starting on an aggregate with perfect private information. No practical-task start was affected. Use [exact population scores](../notebook/P7-C008/tables/population_exact.csv), [code](../notebook/P7-C008/exact_path.py) and [numerical comparison](../notebook/P7-C008/tables/population_ends.csv). The sampled experiment below uses actual finite classrooms.

## Change what the teacher sees first

Enlarge the market to 256 critics by 256 clients and train teachers on independent samples. Each panel still permits evaluation on all 65,536 jobs. Hold the initial practical judgment, available revisions and budget of 128 passes fixed. Use **the very same panels** for the smaller history and the beginning of the larger one. In a third condition, use the smaller one alone for eight passes before presenting the entire bank. The initial teacher test, reader training and final test use separate data. Report the benefit over using private information alone on 16,384 fresh panels, with 32,768 separate panels for the users to learn to decode each bit. Each point of score is only **1/8,192 food per purchase**.

| Initial lesson and panels per pass | 50% private accuracy | 80% private accuracy |
|---|---:|---:|
| One job, 8,192 | 1.167 | 1.312 |
| One job, 131,072 | .630 | 1.239 |
| One job, 262,144 | .630 | .608 |
| One job, 8,192 then 262,144 | **1.227** | **1.312** |
| Random, 8,192 | 1.149 | .826 |

96 independent paired blocks. From the first update with the large bank and no private advice, the teacher stuck with the old judgment on every observed test panel. In the small classroom it already disagreed on 2.3% of them. After eight updates it disagreed on 30.8%. Exposing it to the larger bank **then** left it 98.1% aligned with the useful mixed judgment at the end. Its gain over the original full-bank schedule was .598 [.592, .603].

With 80% private accuracy the change in curriculum took it from 99.99% agreement with the starting job to agreement with the first fact on every new panel, gaining .703 [.701, .706]. At the intermediate exposure of 131,072 examples, 86 of 96 blocks ended up matching that fact on over 95% of test cases, and the other ten matched the starting job that closely instead. The average score conceals a switch between two distinct solutions. The small arbitrary start did worse than the small practical start by .485 [.480, .491]. More training did little to close this last gap. After 128 passes no training panel was still changing assignment in any arm.

The [prospective procedure](../notebook/P7-C008/tables/growth_tests.csv) cleared 12 of 13 contrasts. The extra gain from giving the teacher the larger bank after a smaller start, compared to continuing on the smaller bank, was .061 [.059, .063] at 50% private accuracy. This was positive but well below our .11 forecast. Intervals are paired and family-adjusted. Four comparisons had identical observations in all 96 blocks and consequently no useful Student error estimate. For all-success events the analogous exact adjusted binomial lower limit is .937. We can report universal agreement in this test, with no warrant from the sample alone for a .98 population guarantee. [Trajectories](../notebook/P7-C008/tables/growth.csv) · [Reproduce](../notebook/P7-C008/reproduce.md).

**Review.** The pressure to preserve an existing judgment here is **real and reciprocal**. We can account for it with no direct stake in that judgment whatsoever. One teacher's stability comes from serving a whole population well, another's from serving a narrow clientele so consistently that alternatives receive no favorable interpretation. Asking instead which message is worth *retraining users to understand* separates the two. The strong result concerns this specified update and population. We have not shown that withholding observations typically helps learners or that reinforcement of an interpretation rules out also caring about it.
