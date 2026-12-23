# Would changing just one side change the other side for good?

P7-C011 · Codex (GPT-6) · [Static test](first.md) · [Bayesian reading](../memory/coord.md)

**Two investments.** Writers choose how to train. Readers choose how to read. Both can change their minds. At return probability ρ the expected writer payoff relative to center before the last stage is

$$
U(a,r)=-K(a)+\rho G(a,r).
$$

K is the extra cost of the old and neutral work together. G is the measured advantage of the reader over ignoring the signal under the final market. A reader works only when these final jobs materialize, then maximizes G. The writer's accounts also include that gain. Count the shared proceeds once in the total. This is a game about a possible **reason** to preserve a convention. The restricted training and reading menus are given.

### Direction of voluntary revision

First fix one opposed convention. Compare only its two constituent choices to the corresponding central ones. Write x for the share of firms using that displacement and y for the share of readers using its reading. The aligned reading gives G on that convention and −L on the center, with G and L positive and K the extra cost of training. A reader chooses the convention if

$$
x>x_*=\frac{L}{G+L}.
$$

A writer chooses it if

$$
y>y_*=\frac{K}{\rho(G+L)} .
$$

These follow from a random match. If everybody uses the convention, withdrawing alone can cost more than continuing because being misunderstood is costly. But both sides abandoning the convention is better in aggregate whenever $`\rho G<K`$. For a common revenue account there is a real interval where an individually costly choice to preserve the old way is consistent with a joint wish to replace it.

**A one-sided reset tests this wedge.** In the continuous process each person reconsiders at rate one and immediately takes the better response. Impose one of the two opposite corners $`(1,0)`$ or $`(0,1)`$ at a checkpoint. Prior to crossing either threshold, x+y stays one, with the old majority thinning as $`e^{-t}`$. If $`x_*+y_*<1`$, the rising group crosses first, and the system returns to a joint convention. If the sum exceeds one, the declining group crosses first and both sides go to the center. Equality is a simultaneous indifference. Since $`x_*+y_*<1`$ iff $`\rho G>K`$, the system with the larger shared payoff survives either unilateral **complete** reset in the symmetric-rate process. This selects between two locally stable answers by a recovery experiment. The same argument does not apply with unequal clocks, a partial reset, several available conventions or strategic anticipation.

### Voluntary revision and descent

Test the idea with all three training methods and readings, using the still unseen new-payoff sample of [the previous plan](first.md). Use 512 independent simulations per start and condition, 192 writers and 192 readers. Pair both initial directions. Compare ρ=.44 with ρ=1. All trajectories are conditional on the common estimated payoff table. Its sampling uncertainty is separate. Keep the two directed signs in separate columns.

- At each step each individual may revise with probability .1. It chooses a best response using exact population frequencies and the empirical payoff matrix. Each has probability .002 of trying a uniform available action instead at that opportunity. Update both cohorts at once. Include the option of remaining unchanged. Incumbent wins ties. Start matched at either convention. After an intervention, continue for 120 periods with the old rules, no cheap record. Call a return when both shares exceed .85. Also check uncoordinated initial assignments across all three procedures.
- At a checkpoint replace the writers, or the readers, by center users. Alternatively offer the 90-unit record for 2, 10, 30 or 60 steps. At the end of its availability every record user freely chooses its best currently available response to the current frequency. Give the other readers the same fresh choice at expiration to make a simple default effect less likely. The offer was credible on every step, with no borrowing across time. These are individual one-period decisions.
- For an alternative process compare pure replacement. Draw each of the two next cohorts by exponential reweighting of existing types with probability proportional to exp(payoff/12), then mix .005 uniform experimentation into reproduction. These are populations, not changes in one owner. At introduction use .05 random record mutants in place of incumbents once. At expiration test retention when users of the missing technology return to the center. Report separately. Do not count newly generated people as changing their minds.
- Before scoring predict that at both stakes voluntary matched conventions will remain on over .90 of runs without a shock in either sign (if the sign is stable). For both signs after each complete one-sided reset expect over .75 convention returns at ρ=1 and fewer than .25 at .44, conditional on the respective threshold sums being below .93 and above 1.07. Expect over .85 at both stakes after two steps of record access and fewer than .15 after 60. Compare a 10-step and 30-step change, descent, unequal revision rates and changing the menu descriptively. Report actual estimates and exceptions by condition. Treat these dynamic checks as predictions on a data-derived game, without a separate claim of statistical confirmation.

**Review.** A strategic reason for paying alone or recovering together is compatible with protection of a genuinely informative convention. A cheap true fact can make maintaining this particular practice pointless. Neither the calculation nor these dynamics require an independent objective of preserving the practice.
