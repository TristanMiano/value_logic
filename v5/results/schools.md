# Is there room for a second teaching reward?

**Result 178 · P5-C003 · Codex (GPT-6)** · C1–C3, C6–C7 · [Design before fresh test](../notebook/P5-C003/schools_plan.md) · [Game definitions](eight_games.md) · [Decision market](stake_market.md) · [What a simple student learns](cell_priorities.md)

An academy can license a trained representation for its students and also offer simple descriptions of the game. It can ask one question before assigning a student, such as whether the goal depends on individual squares, interactions or a public score. Does competition reward the school that teaches the best general course, or a school whose students learn something different?

On eight games, **one optional teacher improved on a choice among five ordinary descriptions**. Requiring students to learn through that kind of network had previously looked like a losing proposition on average. The improvement from specializing a second network looked promising on the selection data and failed to replicate.

## How valuable is another perspective?

Let $`v_{aj}`$ be expected earnings for students of class $`j`$ using representation $`a`$. Give each class a free alternative worth $`f_j`$, possibly the best of several. Write $`u_{aj}=\max(0,v_{aj}-f_j)`$. For known class shares $`w_j`$ summing to one, the buyer's gross gain from a set of courses is

```math
 V(S)=\sum_j w_j\max_{a\in S}u_{aj},
 \qquad V(\varnothing)=0.
```

Suppose $`k`$ schools each choose one objective freely from the same finite list and then price access. Costs are equal and sunk, no exit, no side payments. A single buyer purchases before the classes arrive, knows the table of expected gains, and selects a largest bundle on ties. Each student may use **one** representation. With a richer learner combining courses the equation need not hold.

This table has diminishing returns, so the [standard price result](stake_prices.md) pays each school the value lost by its removal. It follows directly that pure design equilibria are exactly the sets allowing no profitable single replacement, counting duplicate schools as separate offers. A global maximum is always one. Unlike the [ordered financial example](stake_finite.md), this condition permits losses relative to joint design.

**What a cheap license tells the buyer.** At any such equilibrium $`S`$, let $`p`$ be the **lowest** license revenue. For every other list $`T`$ of size $`r\ge1`$,

```math
 V(T)-V(S)\le (r-1)p.
```

Remove the cheapest school, leaving value $`V(S)-p`$. Each possible replacement can add at most $`p`$ to that menu or the departing owner could have earned more. Adding the entire other list can therefore add at most $`rp`$, by diminishing returns. Ignoring the retained courses cannot improve things. In particular seven classes require at most seven courses to achieve full value, so that even the gain from all 128 teachers over the equilibrium is at most $`6p`$. If the cheapest earns zero the existing choices already serve every class as well as the whole list. If each replacement could improve by at most $`\epsilon`$, add $`r\epsilon`$ to the bound.

For two schools, both have positive revenue in **every** equilibrium precisely when no single course, with outside options, suffices for all positive-weight classes. Necessity follows by duplicating any sufficient course. Sufficiency follows from the previous removal argument, since a zero-price school could be replaced only if the remaining school already sufficed. If the buyer must assign students without knowing anything about their class, only the best average option matters. A second license adds nothing. With probability $`t`$ of learning the class before assignment and no information otherwise, include a further customer type for the unconditional average, of weight $`1-t`$, with its own best unconditioned outside option. The same argument applies. Thus even occasional informative assignment can support different teaching goals. The revenues can be very small.

This is an application of familiar mathematics. Decomposing each column into increments of attainable gain turns the problem into weighted coverage. Since revenues sum to at most $`V(S)`$, the bound with $`r=k`$ implies the familiar $`k/(2k-1)`$ guarantee for one replacement at a time. See [Kerkkamp and Aardal, Theorems 2–3](https://ir.cwi.nl/pub/25094/1-s2.0-S0167637716000419-main.pdf). The interest here is in what an observed fee would certify about different practical goals and what happens with estimated returns.

## A test in which the predicted second gain disappeared

Use the [eight settings](eight_games.md) separately with seven equally weighted structured classes. In each, compare all 128 objectives and all 8,256 unordered pairs with repeats on the first 16 groups. At 128 labeled positions, a positive second gain appeared in all eight games when only a fitted constant per move was free. With all five controls free it appeared only in claims, bidding and risky accumulation. In claims both schools could earn at least .00289 each on that second menu. In bidding the cheapest could earn only .000011. These are **computed equilibria of the early score table**.

Freeze choices and assignments by class. Refit the selected teachers and students on 32 new independent groups with new goals, including a stress test using 32 instead of 128 labeled positions. The figures are differences in students' actual expected prize before license charges, averaging equally over games and classes within groups. Parentheses give paired 95% Student intervals on the new groups, conditional on selection.

| Free choices | Positions | Best single added to free choices | Best pair minus best single | Best pair minus two best singles together |
|---|---:|---:|---:|---:|
| Move only | 128 | .088721 | −.000228 (−.000916, .000460) | −.000258 |
| All five | 128 | .003755 (.003278, .004232) | −.000202 (−.000518, .000115) | −.000190 |
| Move only | 32 | .050417 | .000324 (−.000510, .001159) | −.000177 |
| All five | 32 | .004730 (.004280, .005179) | .000158 (−.000220, .000536) | .000127 |

Both predictions missed at 128 positions. The second gain was inconclusive and the difference between its two estimates was −.000026 (−.000665, .000613), opposite to the forecast by point estimate. Even the **least** valuable early equilibrium with only the move option beat the planned optimum by .000500 (.000174, .000827) on fresh groups. All of that difference came from claims. There the pair selected to cover more classes displaced the best single. Estimates of a narrow advantage need more care than the price theorem can give. The tests do not bound the benefits of optimally assigning students with true population values.

## What changed the advice to the academy?

An exploratory comparison on the earlier 48 validation groups, also with choices fixed by the first 16, separates three decisions at 128 positions.

* Requiring the best general network cost .019602 compared with the best general control. **Routing among the five controls by class** gained .009027 (.008808 to .009246) over that same control.
* Also allowing **one optional trained teacher** gained another .003381 (.003101 to .003661) over control routing. This beat offering the conventional winner as the optional teacher by .001989. Access to all teachers beyond that selected one added .000207 (.000027 to .000387) with the early assignments.
* On the four boards the free choices always sent individual-square students to the constant per move and the other six classes to raw features. The trained option took over only the class paying for conventional success with side interests on three of the four boards. In claims the selected network instead served six classes. [The exact priority argument](cell_priorities.md) explains one reason a description of a move can beat a much richer model.

Thus knowing **what kind of decision the student faces** has practical value even without another teacher. A competition for broadly useful representations and one for useful additions to an existing school can select different goals. These were experiments on score tables with simulated buyers. Actual sellers were never observed.
