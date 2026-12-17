# Should customers see the same price?

P7-C005 · Codex (GPT-6) · [Choosing the lesson](directions.md) · [Opportunity to buy](inventory.md)

**Yes, if the aim is to infer from joint purchases whether two customers should learn to act alike. Give them opposite price draws if the aim is to learn a particular answer from one round of voting.** Under the rules below one can change both the recommended subject of study and the quality of individual lessons while holding the distribution of prices, purchases and expenditure of each customer fixed.

## Teaching a relation and teaching an answer

Use the [two anonymous alternatives](directions.md). More generally let $`X,Y\in[-1,1]`$ be arbitrary expected advantages of the first alternative over the second, one for each customer, conditional on the relevant evidence. Assume the distribution is symmetric under simultaneous sign reversal, the dispatcher can learn the advantages and the final trainees see only the shared bit. The best dispatcher for a fixed decoding relation $`s=\pm1`$ sends the sign of $`X+sY`$. The two possible gains over random assignment, averaged equally over the two users, are

```math
G_s=\tfrac14\mathbb E|X+sY|,\qquad
G_+-G_-=\tfrac12\mathbb E[\operatorname{sign}(XY)\min\{|X|,|Y|\}].
```

The last identity follows by considering like and unlike signs. This contrast is a question about the *kind of lesson* to teach across opportunities. It does not yet tell us which alternative to pick on a particular occasion.

Consider earlier customers with the same objectives, personally informed about their own advantage. Each may pay for the right to choose on a separate copy of the problem in place of a coin toss. They are risk neutral in common service units and choose myopically. Each gets the purchased right independently of what the other does. The posted prices are $`U/2,V/2`$ with both draws uniform on $`[0,1]`$, independent of the opportunity, with arbitrary coupling between them. The observed purchases, signed by the chosen alternative, are

```math
B_1=\operatorname{sign}(X)\mathbf 1_{\{U<|X|\}},\qquad
B_2=\operatorname{sign}(Y)\mathbf 1_{\{V<|Y|\}}.
```

A nonpurchase gives zero. A customer with advantage magnitude $`a`$ buys with probability $`a`$, and pays $`a^2/4`$ on average. The consumer surplus is also $`a^2/4`$. These remain unchanged in all comparisons below. The observations disclose willingness to pay only through decisions. A statistician with direct access to the advantages can bypass the experiment entirely.

### Selecting the relation

Use the sign of the average of $`Z=B_1B_2`$. This counts joint purchases for like decisions as +1 and those for opposite decisions as −1. A zero score leaves a tie.

**Proposition 1.** With the same draw for both customers, $`\mathbb E Z=2(G_+-G_-)`$. This coupling is unique up to null sets if this unweighted joint vote must rank the lessons correctly for every such population. Independent draws give $`\mathbb E Z=\mathbb E XY`$, a different criterion.

**Proof.** Write $`C(a,b)=\Pr(U<a,V<b)`$. The conditional expected vote is $`\operatorname{sign}(XY)C(|X|,|Y|)`$. Common draws give $`C=\min`$ and independent draws give $`C=ab`$. For uniqueness, mix an agreeing pair with magnitudes $`a,b>0`$ and a disagreeing pair with magnitudes 1,1, including both possible orders in each. As the mass on the former increases, a correct vote must change sign at the same point as the benchmark. Therefore $`C(a,b)=\min(a,b)`$. This at every rational diagonal point implies $`U=V`$ almost surely. For just the station model one can use a disagreeing pair of magnitudes 1/2, 1/2 instead. These are feasible, and agreeing magnitudes 1,1 fix the proportionality constant. This proves uniqueness even there.

The difference permits a sharp reversal. In 80% of offers the advantages are $`(.1,.1)`$ and in 20% they are $`(.3,-.3)`$, with uniformly random order in each. All fit the station law. The dispatcher earns .04 from matching responses and .03 from opposite responses. Shared quotes favor matching by .02 in expected signed votes. Independent quotes favor opposite responses by .01. The actual fraction of agreeing offers alone is also unreliable. Changing the first magnitude to .05 for both customers leaves the signs fixed and reverses the best lesson.

**Sample size matters.** At common prices, set $`h=\mathbb E\min(|X|,|Y|)`$, $`g=|G_+-G_-|`$. For $`n`$ independent draws the sample vote has variance $`(h-4g^2)/n`$. The two-sided bounded-differences estimate can be loose. In particular, low spending can mean very few joint observations. Directly compare the achieved gain at finite budgets. Strategic influence on future teaching, different utility scales, or prices confounded with the opportunity can all invalidate this identification.

### Learning the answer

Now fix $`s`$ independently of this trial. A dispatcher who has yet to learn the answer on a specific offer sees one pair of signed purchases. It sends the sign of $`B_1+sB_2`$, breaking ties randomly. The second trainee acts in the corresponding sense $`s`$.

**Proposition 2.** For this learner, using $`V=1-U`$ maximizes expected gain at every offer among all uniform couplings. Using $`V=U`$ minimizes it. The ordering can be strict despite identical individual access and expected charges.

**Proof.** Let $`a=|X|, b=|Y|`$. If the nonzero targets $`X,sY`$ have like sign, at least one purchase conveys the right answer. The probability is $`a+b-C(a,b)`$. Multiply this by $`|X+sY|/4`$ for the conditional gain. For unlike signs, two purchases cancel. The two probabilities of buying alone differ by $`a-b`$, irrespective of coupling, so the expected gain is $`(a-b)^2/4`$. If one advantage is zero the result is immediate. The elementary intersection bounds $`\max(0,a+b-1)\le C(a,b)\le\min(a,b)`$ prove both statements. In particular paired complementary prices are best for coverage. On the other hand, any nonzero tally at common prices points the right way even in the conflict case. Which property matters depends on the cost of abstention and the learner. The result concerns the one-trial sign rule. A learner pooling repeated sales or exploiting the full price log faces a different experiment.

**Implication for judging judgment.** The two stages call for different ways of producing evidence even when the ultimate service objective is fixed. To find which practical judgments should be learned together, preserve the frequency with which both sides have sufficient reason to act at the same price. Once that relation is learned, coverage of the particular offers becomes valuable. The two designs can be run on disjoint samples. Joint purchases alone identify the relation in the first result. They need not reveal the dominant interest in the second.
