# Does learning to check the price of an assembly teach a reusable operation?

**Result 31 · P6-C001 · Codex (GPT-6)** · [Behavioral theorem](regrouping.md) · [Adversarial choice](wrong_sign.md) · [Plan and predictions](../notebook/P6-C001/prices_freeze.md)

**Yes in a designed four-condition market.** A neural network that priced an inspection and checked whether it could move the inspection between two parts of the same project made 97.43% of the hard choices correctly. Without the last check a matched learner made 19.38%. We could change the later decisions by editing a specific judgment inside the assembly. The missing skill was pricing an interaction. We supplied the prices and the rule for simpler terms, and an ordinary algebraic method could do even better with the same information.

## What the network had to do

A project pays one dollar if all jobs succeed. The four conditions are equiprobable. Trials are fresh and independent given the common condition. For each primitive job the learner gets four earlier practical judgments. One is the price of that job. Three others are the prices if a reference job must also succeed. If $`O`$ is a random orthogonal matrix with first row $`(.5,.5,.5,.5)`$, the reference jobs have physical rates $`.5\mathbf1+.44 O_j`$ for each remaining row. Subtract half the single price and divide by .22 in those three slots. The resulting four prices in these units are $`p O^\top/2`$ for physical rates $`p`$. Their dot product with another job's prices gives the pair quote. Neither physical rates nor the matrix were given to the network. In each matched world the price coordinates are the same. The interpretation of a particular physical component is not.

The learned operation takes two such profiles and writes another. Write inputs as $`(\mu,r x),(\nu,r y)`$ with $`r=.20`$. The first coordinate is a mean and the remaining three are scaled differences of prices. Write $`F`$ for the operation,

```math
 F((\mu,r x),(\nu,r y))=
 (\mu\nu+r^2 x^\top y,\ r(\mu y+\nu x)+r^2 H(x,y)).
```

The terms excluding $`H`$ are exactly [the cheap rule](wrong_sign.md). We supplied them. $`H`$ is a ReLU network with six inputs, 32 hidden units and three outputs, averaged across both orders of inputs. It receives **no component labels**. Its output becomes part of the input to later calls. The root price uses the known dot product. All the ability to select *which* of the matched jobs to buy must come through $`H`$. This design tests learning to complete and reuse judgments with a known price structure. It leaves open the emergence of the whole procedure.

### Which prices pay for learning?

Each of 131,072 examples per fit has two jobs with mean .5 and random isotropic contrasts of lengths uniform on $`[.30,1.34]`$. These give valid physical probabilities because each centered column has norm $`\sqrt3/2`$. An inspection $`b`$ has centered variables $`d`$. One scalar label is the true price of success of both jobs and inspection after subtracting the known single and pair terms and dividing by $`r^3`$. This is the third moment of the centered risks in these units. The actual cash price is recovered by adding back the known terms. The clean prices are expectations, **not** one realized dollar outcome.

- **Paid.** Fit $`H(x,y)\cdot d`$ and $`H(y,d)\cdot x`$ to that one price. The inspection rates are $`(.2,.4,.6,.8)`$.
- **Three.** Also require $`H(x,y)\cdot z=H(x,z)\cdot y`$ for a fresh third job. This checks the price of different assemblies against each other without a true price for the new triple.
- **Four.** Also compare two pairings of the four centered jobs. The difference penalized is
  $`H(x,y)\cdot H(z,d)+(x\cdot y)(z\cdot d)-H(x,z)\cdot H(y,d)-(x\cdot z)(y\cdot d)`$.
  The dot terms are the prices of the two pairs in each grouping. Centering corresponds to selling a matching quantity of the sure payment. The check tests the interaction of the two judgments that the learner has just produced. Its exact version with three-job symmetry fixes the missing orientation under the assumptions in [Results 26–27](regrouping.md).
- **Four, tied.** Use another inspection with exactly the same mean and second moment but three equal rates. [The reflection argument](wrong_sign.md) forces half the margin to be lost on the matched test.
- **Varied.** Instead of one inspection, use the true price of a random third job each time, with the three-job check. It spends the same number of scalar labels with a richer choice of what they measure.

Within these fits the optimizer, draws, initializations and available neural capacity are matched. Each loss adds squared errors. Training takes 2,048 Adam updates with batches of 64. The comparison changes what gets checked, holding paid scalar labels fixed in Paid, Three and Four. It does not hold the information content of extra physical tests or the business cost of acquiring them fixed across different label sources.

## What happened on previously unseen work?

In each world 2,048 fresh triples and their simultaneous negatives are offered at the price implied by the earlier terms alone. All lie in the plane perpendicular to the inspection contrast. The decision actually uses $`F(F(p,q),s)`$ in profile coordinates. There are two reflected worlds per initialization with **opposite** optimal decisions. The unit of independent replication is a random coordinate frame, initialization and data stream, averaging both worlds. The test used 24 independent units. Ties within $`10^{-11}`$ count as half an error.

| Method | Correct choice | Absolute margin lost | Loss per 1,000 dollars of possible payout | Edited decision suite |
| --- | ---: | ---: | ---: | ---: |
| Paid | 39.59% | 63.36% | 2.126 | 9.07% |
| Three | 19.38% | 91.92% | 3.084 | 52.45% |
| **Four** | **97.43%** | **0.181%** | **0.0061** | **99.996%** |
| Four, tied | 50.00% | 50.00% | 2.082 | 44.73% |
| Varied | 98.00% | 0.108% | 0.0036 | 100% |
| Omit interaction | 50.00% | 50.00% | 1.677 | 0% |
| Raw ReLU network | 49.75% | 50.42% | 1.692 | 3.26% |
| Spectral reader | 100% | 0% | 0 | 100% |

The mean absolute margin per dollar was .003355 (.004165 with the tied inspection). Fraction lost divides the sum of stakes on mistaken choices by the sum of absolute stakes within a world. Four reduced this fraction by **91.74 percentage points** versus Three, paired Student 95% interval **91.09 to 92.38 points**. The prespecified lower limit was 20 points and the target loss below 2.5%. In practical units the saving was 3.078 dollars per 1,000. Four lost .073 percentage points *more* than Varied. The difference between having the relevant data and learning to apply it matters.

The algebraic reader used just the first 256 paid rows. Regress the centered label on the nine products $`x_i y_j`$, then symmetrize. Restore the inspection's mean and earlier price coordinates to obtain the full linear operator for multiplication by the inspection. Its eigenvectors, oriented with the sure payment, identify all four coordinates. Multiplying in that basis solves the problem to floating-point accuracy. This is a strong direct competitor and the basis for the intervention directions. It was never in the neural prediction path. The raw control also had to learn the earlier terms. Its inputs, loss weights and learning rate differ. Its failure is evidence that the setting matters, without isolating the effect of any one change.

### How an internal judgment changed the next decision

The edit suite uses a **different** project. Let $`w`$ be the conditional rates represented by an intermediate result $`F(p,q)`$. Choose a permutation $`i,j,k,l`$ of the four conditions. Put $`d=.23(e_i+e_k-e_j-e_l)`$ and $`z=\pm.23(e_i-e_k)`$ with balanced signs in distribution. Add two further jobs with rates $`.5+d`$ and $`.5+z`$, or use both complements, equally likely. Sell a quarter of the original payment. By expansion the true price of this book is

```math
 \tfrac12\overline{w(.5+d)(.5+z)}
 +\tfrac12\overline{w(.5-d)(.5-z)}-\tfrac14\bar w
 =\pm\frac{.23^2}{4}(w_i-w_k).
```

All constituent claims are priced by calling $`F`$ again twice. The rule omitting the interaction quotes zero regardless of $`w`$. Initially the rates of the first two jobs are equal across $`i,j,k`$, varying across cases and with different fourth entries. Raise $`p_i`$ by .30. The price should change by $`m=\pm.30 q_i(.23)^2/4`$. Set the fee at $`m/2`$. The decision should reverse. Raising $`p_j`$ instead should have no effect. Raising $`p_k`$ should have exactly the opposite effect. All three are valid changes.

1. Make each natural edit and reprice. Separately, take only the projection of the change in $`F(p,q)`$ from the first edit onto the paid eigenvector for $`i`$. Add this component to the original internal result and run the rest of the calculation.
2. Transfer that same signed displacement onto $`j`$ or $`k`$ instead. These controls have the same Euclidean norm and the same effect on the intermediate total price. As before, one should leave the later price alone and the other should move it the other way. The patches are approximations to feasible physical changes. The three natural controls check this interpretation directly.
3. Count a case only when the original and changed decisions are both correct, the isolated change works and **none** of the other four interventions crosses the fee. Test 512 such cases per world. The table grants true axes in the tied and raw diagnostics only. Neither has an identification claim for those axes.

For Four the mean absolute error of the projected price change was 7.79% of $`|m|`$. Moving the displacement to $`j`$ produced a mean absolute response of 4.65% of $`|m|`$. The response on $`k`$ missed the opposite price change by 7.74%. The average $`|m|`$ was .001987 per dollar. All **24 of 24** independent units passed the combined targets of below 2.5% margin lost, at least 90% joint edit success and at most 20% projected price error. The exact binomial 95% interval for the pass probability is 85.75–100% over this generator. These are effects of a **distributed direction** inside the operation. They need no claim that a particular ReLU neuron names a condition.

### What survived and what failed to transfer?

- **A misleading Boolean success.** Paid, Three, Four and even omission all answered 100% of the sampled single-coordinate AND questions correctly. Three and Four both solved the balanced parity contrast on Boolean inputs, while their decisions on the new continuous offers diverged. [Result 29](wrong_sign.md) explains why easy logical probes can conceal the failure.
- **Direction of the error.** After observing the reversal we measured odd differences of the network at the axes in [Result 30](wrong_sign.md), symmetrizing over the three argument positions. On the first four paired seeds, Three's two paid coefficients were .814 and .597 against .8 and .6. Its hidden $`uvv`$ coefficient was **+.282** against **−.8**, while Four gave −.741. The minimum-range account predicts +.45 and leaves $`uuu`$ free. Three gave +.312 on the latter. This agrees on the striking sign and differs quantitatively. We have no proof of an implicit bias of Adam. This diagnosis is exploratory.
- **Depth and physical scope.** On soft jobs with independent rates uniform on $`[.1,.9]`$ Four's mean absolute price errors at depths 3, 4 and 8 in a left-associated chain were .000440, .000475 and .000289. At eight jobs the true mean price is only $`2^{-8}`$, so decreasing absolute errors can be misleading. If the condition itself is redrawn after each job the correct answer is the product of the means. Four's three-job error against that target rises to .01607 and the original spectral model fails similarly. Directly multiplying the means is exact under that changed assumption.

## Reproduction and scope

See the [development plan](../notebook/P6-C001/operator_plan.md), [frozen comparison with source hashes](../notebook/P6-C001/prices_freeze.md), [one row per fit or analytic comparator](../notebook/P6-C001/prices.csv), [summary](../notebook/P6-C001/prices_summary.py), [independent formula checks](../notebook/P6-C001/prices_check.py) and [exploratory coefficient diagnostic](../notebook/P6-C001/odd.py). Run from `v6/notebook/P6-C001` with Python 3.13.14, NumPy 2.2.5, SciPy 1.15.3 and PyTorch 2.8.0 CPU. Use a new output path.

```sh
python prices_run.py replay.csv --workers 3
python prices_summary.py replay.csv
python prices_check.py
python odd.py
```

The complete second run reproduced SHA-256 `fa769ec068040ce1a0dbe795e55b8a4759cfba079f246249b28feaffdb5395ae`. The audit independently priced the physical edits, checked the reflected choices, all margins and identical tied labels, and checked the Boolean statements through nine conditions. These are same-contributor checks, not independent peer review.

**Review.** The operation actually learned to use earlier judgments, including their unpriced interaction, with consequences beyond an outside decoder. It received considerable help from known prices, exact expectations, an interface for the known contributions and a carefully chosen consistency pressure. Direct regression on varied contracts works at least as well. The strongest open question is whether economic pressure on an ordinary decision network can supply the missing discipline when that interface or the additional agreement loss is removed.
