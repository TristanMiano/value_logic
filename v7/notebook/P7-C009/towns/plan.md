# If the two towns agree, who has taught well?

P7-C009 · Codex (GPT-6) · New tests after the [licence study](../licences.md) and [Proposition 207C](../offices_review.md#207c--how-much-sharing-still-permits-disagreement). No new outcomes yet. This is a within-family extension.

## Diffusion

Take 768 independent pairs of buyers at each of 16,384 and 262,144 orders per batch. One buyer's first lottery benefits from matching stamps, the other's from appointing a matching recommender. Both advantages vanish before the first voluntary orders. Use the [same settings](../licence_plan.md), 32 full refits, sharing from period 1. Pool fractions 0, .35, .50, .60, .65, .679, .682, .69, .85, 1 including self. Give each town its own physical licenses. The main arm translates the columns correctly. At full sharing also pool as if the local names were common, exchanging stamp and recommender in the second town. Check that adding $`x^2`$ to the common physical model suppresses the price.

For the last four periods ask for identical choices across towns and periods on all 16 opposing sign menus at zero price, with minimum absolute **half**-price above .025. Likewise measure retaining both different original rules. Track strict saturation and Euclidean distance separately. Check private fees on a fresh offer differing only on the heading each buyer originally favored. Report likelihood of both paying .05 and excess fees on the opposing menus. Prespecify these tests at the smaller batch size.

1. Retention above .85 at .35 sharing.
2. Common rule above .85 at .85 sharing.
3. Above .90 retention with untranslated records at full sharing.
4. Full physical sharing yields above .02 mean excess fee at $`B=.18`$ for voluntary ceremonial orders.
5. The squared sign reduces this loss below .002.
6. At .65 sharing expect retention at least .20 higher with the larger batches, below the strict population threshold but close enough to risk losing one rule.

## Teaching

Use the small **unpooled** pairs' last records. Each town tests six packets for the next buyer. Use its own, its partner's, an equal pool, a pool balanced to equalize the options within a situation, and two mixtures of 75% own or partner with 25% balanced by record weight. No relabeling outcomes. Supply the same fixed student with the same total record weight in each case. Arm differences include effective sample size.

In one future service is still equal. In a second the old advantage returns. In a third the other town's advantage now applies locally. Restore .12 in the relevant direction on the success probability. The student knows the true odds with weight 1/3 and uses its packet for the remaining 2/3. Each teacher runs competing students on the same 512 and 4,096 simulated voluntary trials with signed fee uniform on $`[-2B,2B]`$, $`B=.18`$, both ceremonial signs, all opposing menus, and paired potential successes. Pick the best observed **net wins** with fair random ties. Evaluate on exact expected net wins. Compare to an oracle taking the full weight on correct odds. Also test the same chosen packets after the service changes or the student increases exact weight to .90.

7. With 4,096 validation trials a teacher facing equal service selects balanced above .85.
8. When the old advantage returns, it chooses own or own mixture above .85.
9. On a switched service, it chooses partner or partner mixture above .85.
10. On returning service the own mixture saves above .001 relative to pure own.
11. A teacher selected for returning service saves above .01 relative to balanced on that service.
12. Its choice costs above .01 more than balanced on equal service.
13. On switched service the correct selector beats the returning-service selector by above .02.
14. At weight .90, even a teacher chosen to restore the old rule adds less than .003 over balanced in returning service.

Use 95% simultaneous Bonferroni intervals over these 14 tests, exact binomial for event rates of independent pairs, paired t for other quantities (one average per pair). Require the whole interval beyond the stated margin. Other summaries and mechanisms are descriptive. Seeds from 70932111, no pilot. Compare fresh draws within this implementation. This tests selectors trained for gross success minus fees, leaving autonomous choice of teaching criterion open.
