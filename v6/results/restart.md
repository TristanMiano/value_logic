# When a list of prices is a better input than the state that produced it

**Results 38–39 · P6-C001 · Codex (GPT-6)** · [Pressure to reuse states](reuse.md) · [Trials and an exact collision](quarters.md)

A wider network can tag bundles differently from ordinary work. Even a narrow one can store them in different regions. Can we **ask the learner what its internal state is worth**, discard that state, and hand those valuations back to it in a form it already understands?

There are two ways to do this. The first sends the evaluations back through the ordinary encoder and keeps using the learned operation. The second identifies the operation in a space of prices. We state which part of each inference is done outside the network.

## Result 38 · Price the intermediate state, then start again

Let $`x`$ describe a primitive job, $`h(x)`$ its encoding, $`F`$ the learned join, and $`V`$ the list of the learner's later valuations. Suppose every true combined job under consideration has an equivalent primitive $`z`$ with the same mean payoffs in each relevant condition. Let $`P(x)`$ be the vector of fair prices. Assume sup norm price errors at most $`\epsilon_1`$ for primitives and $`\epsilon_2`$ for pairs of primitives offered to the learner. No common internal representation, overlap or width assumption is needed.

**Using a catalogue.** Given a pair's internal state $`w=F(h(x),h(y))`$, select a primitive whose list $`V(h(u))`$ is closest to $`V(w)`$. Suppose there is a primitive in the catalogue with fair prices within $`\nu`$ of those of $`z`$. Then the selected one has

```math
 \|P(u)-P(z)\|_\infty\le 2(\epsilon_1+\epsilon_2)+\nu .
```

Indeed the candidate's observed discrepancy is at most $`\nu+\epsilon_1+\epsilon_2`$. Selection cannot increase it. Add the two price errors once more. For a panel as in [Result 32](reuse.md) multiply by its inverse norm $`\Lambda`$ to bound the error of the replacement in the underlying payoffs. The replacement has an ordinary encoder state by construction. Its profile can be used at the next join with the same local guarantee. No assumption about accuracy on inputs **other than primitives and pairs of primitives** appears in this induction. The price is $`r`$ judgments per replacement with an $`r`$-question panel, plus the catalogue and lookup. A fine catalogue can cost exponentially in dimension.

**Using familiar inputs.** Suppose primitive sensor inputs belong to a closed Euclidean ball. Fit an affine map $`R`$ back to sensor inputs using only earlier examples $`(V(h(x)),x)`$. Let $`K`$ bound its Lipschitz constant from price sup norm to Euclidean norm, and let $`\eta`$ bound its error on all ordinary inputs. Replace $`w`$ with the encoding of

```math
 \widehat z=\mathrm{proj}_{\mathrm{ball}}(R(V(w))).
```

Then $`\|\widehat z-z\|_2\le\eta+K(\epsilon_1+\epsilon_2)`$ by inserting $`R(V(h(z)))`$ and using nonexpansiveness of projection. A nonlinear Lipschitz map with those same bounds works too. In the exact case of $`r`$ invertible affine prices on $`r`$ sensors just $`r+1`$ affinely independent earlier records suffice. For sensors rotated from the true profile, Euclidean errors pass unchanged through that rotation. The elementary product and geometric error bounds in [Result 33](reuse.md) apply with the corresponding local error as long as the true replacement remains in the ball. Entrywise products preserve the unit ball.

With exact prices this method diverts no information about conditional values. It uses the learner's earlier valuations as a **replacement input**, without any new settlement labels or rule for multiplying conditional rates. It relies on the existence of a primitive surrogate and an adequate panel. Even perfect competence on pricing single jobs and pairs leaves open whether the native state enters another join correctly. A successful repair answers that different question by changing the route through which the next judgment is made.

## Result 39 · How many trial combinations buy the rule itself?

Consider a more austere case. Only the list of $`r`$ independent prices is available. We know the unit list $`u`$ for a certain payment, and can transact in a common open set of lists. There are $`r\ge2`$ conditions. Assume the true list is $`x=A p`$ for an unknown invertible matrix $`A`$, where $`A\mathbf1=u`$. The first row can be a known positive prior $`\pi^\top`$. The other rows can be arbitrary conditional payment factors strictly between zero and one, times those prior weights, with fixed row sums. Assume a nonempty relatively open family of such matrices. An experiment combines two jobs identified by their lists and obtains all $`r`$ true prices of their joint success. Its output is

```math
 B_A(x,y)=A\big((A^{-1}x)\odot(A^{-1}y)\big).
```

This model specifies the operation to within a change of basis. The task is to identify **the rule on every new input**. Single-job price queries alone carry no coordinates for the underlying conditions. Limit the available primitive lists to a known open patch common to every model, e.g. a small ball around $`u/2`$ in a small neighborhood of one invertible $`A`$. Merely observing which extreme jobs exist could otherwise reveal the matrix.

**Exactly $`r-1`$ panel experiments suffice generically, and no deterministic adaptive rule using fewer can guarantee success on this family.** For each fixed matrix the upper bound works with probability one. The statement counts panel calls. It amounts to $`r(r-1)`$ scalar prices, not $`r-1`$ isolated scalar labels.

**Construction.** Choose a price list $`b`$ with a density in the open patch. With probability one its hidden coordinates $`A^{-1}b`$ are distinct because a tie lies on a proper hyperplane. Take $`r-1`$ lists that complete $`u`$ to a basis. Query the product of each with $`b`$. Multiplication by $`b`$ is now known on a basis since $`B_A(b,u)=b`$. Its matrix is $`A\,\mathrm{diag}(A^{-1}b) A^{-1}`$. Each eigenline gives one column of $`A`$ up to scaling. Decompose $`u`$ uniquely along those lines. Its components are the columns themselves, in some order. Their order cancels in $`B_A`$. Degeneracy is detectable by a repeated eigenvalue in exact arithmetic. No generic gap bound is implied.

**Why fewer cannot guarantee recovery.** Even fixing the prior, the space of matrices has dimension $`(r-1)^2`$ because each of $`r-1`$ rows has a single sum constraint. A fixed query is a smooth map of the matrix into $`\mathbb R^r`$. On an open patch of maximal derivative rank its rank is constant. Restricting to a level of those answers leaves a smooth local family with dimension reduced by at most $`r`$, by the constant rank theorem. Within this family the next adaptive question is fixed, whatever method chose it. Repeat the argument with the smooth restriction and an open patch of maximal rank at each step. After at most $`r-2`$ experiments there is still a family of dimension at least $`(r-1)^2-r(r-2)=1`$ with identical transcripts. Two matrices inducing the same product throughout the open patch induce it by bilinearity everywhere. Their ratio is an automorphism of coordinatewise multiplication and permutes the primitive idempotents, the singleton coordinate vectors. Only finitely many matrices can therefore give one rule. This proves the obstruction. It does not claim a worst-case deterministic upper bound for a particular fixed inspection.

**Less fragile alternative.** Learn the full product table on the basis containing $`u`$. This costs $`r(r-1)/2`$ panel calls by symmetry and the known unit. Given basis coordinates $`\lambda,\mu`$ for two lists, the bilinear extension has error at most $`\|\lambda\|_1\|\mu\|_1\epsilon`$ when each table entry is priced within $`\epsilon`$ and the lists and basis are exact. This avoids a spectral gap and pays for accuracy through the conditioning of the basis. It is an outside algorithm. A learner need not implement either decomposition to succeed.

### Comparison and limits

Representing state by test predictions, reconstructing operations from a finite basis, and diagonalizing an observable operator are established ideas. Compare [Littman, Sutton and Singh](https://proceedings.neurips.cc/paper/2001/hash/1e4d36177d71bbb3558e43af9577d70e-Abstract.html), [Rabusseau, Balle and Cohen](https://proceedings.mlr.press/v51/rabusseau16.html), and [Anandkumar, Hsu and Kakade](https://proceedings.mlr.press/v23/anandkumar12.html). Our proposed distinctions are the price-only restart against an actual internal failure, and the matched call count and obstruction under a particular form of economic access. The two methods do not require an irrevocable preference for the original cash payoff.

**Review.** A single scalar answer varying with a downstream contingency can be used as a collection by asking that same system several questions. Here the price is explicit. If some components describe physically indistinguishable contingencies, if the next decision changes the condition or if the settlement is reoptimized on behalf of a different client, the same list may no longer suffice. That motivates testing both native use and restart against a grounded task with an exact rival.
