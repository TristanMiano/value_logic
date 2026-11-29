# What an inherited record of agreement can buy on a new case

A judge with a budget for one new opinion can learn whom to consult from old cases where several people worked independently. On 10,000 CIFAR-10H images, choosing from five available people by past peer agreement raised single-opinion agreement with the reference from **94.87% to 96.44%**. Purchasing all the old reference labels gave almost exactly the same overall performance. This transfers the [Bluebirds question](R4_judges_without_gold.md) to a ten-class task where a person rated just 200 of 10,000 images. On Bluebirds, raw popularity chose poorly and accounting for class-specific bias mattered. In this second population even simple agreement worked well.

## Fixed history, one new purchase

The authors collected human judgments on CIFAR-10 images to study perceptual uncertainty. Their deposit contains 514,200 ordinary responses from 2,571 people after removing attention checks. We alternated image IDs between two folds. An examiner's score used only ratings of images in the other fold. On a held-out image the hypothetical purchaser saw the available names, received a uniform shortlist of the chosen size, and bought one report from the best-ranked name. Only the evaluator saw the held-out ballots and reference. Exact averaging gives a descending rank $`r`$ (starting at one) probability $`\binom{n-r}{k-1}/\binom nk`$ of being the top in a uniform shortlist of $`k`$ from $`n`$. People with equal scores share their rank mass. A person appearing in both folds is intentional. This is transfer to new images for known readers, with a reused archive. [Peterson, Battleday, Griffiths and Russakovsky](https://arxiv.org/abs/1908.07086) · [authors' release and license](https://github.com/jcpeterson/cifar-10h/tree/389f22d9d300ec71a4c44735d46f550c94b957ab)

| How past work ranked a reader | Two available | Five | Ten | All available, buy one |
|---|---:|---:|---:|---:|
| Uniform choice | 94.872% | 94.872% | 94.872% | 94.872% |
| Agreement with the other readers' plurality | 96.019% | 96.437% | 96.599% | 96.808% |
| Class-specific latent consensus | 96.020% | 96.439% | 96.602% | 96.783% |
| Agreement with actual reference labels | 96.022% | 96.441% | 96.590% | 96.620% |

The simple rule excluded the worker's own vote from the reference plurality. The latent-class rule fit a Dawid–Skene confusion table for each worker, pooling ten pseudo-observations per latent class toward the overall table. It subtracted each vote's log likelihood from its image's posterior when scoring that vote. The fitted population parameters still used the training ballots. All three rankings added one prior success and one failure to each worker's history. Whole-panel plurality, using **51.42 new judgments on average**, scored 99.22%. The single-purchase rules had different historical inputs but the same new information budget. [Dawid and Skene](https://doi.org/10.2307/2346806) · [data reader, fits and exact shortlist calculation](../notebook/P4-R4-C001/sparse_readers.py)

For five names the peer gain over a random hire was 1.565 percentage points. A paired image resample gave a descriptive 95% interval of [1.496, 1.641] points conditional on this reader pool and the fitted rankings. The verified-minus-peer difference was +.0039 points [−.0275, +.0356]. It was larger on dogs (+.113 points) than on cats (+.013 points). These subgroups did not enter procurement. Independent ground truth can matter more in a particular application than the overall ranking suggests. Concentrated model posteriors on the training images also should not be interpreted as measured certainty about the benchmark labels.

## Choosing what to put in a sparse archive

Take $`K`$ equally common classes. Suppose reader $`i`$ independently returns the correct class with probability $`a_i`$ and spreads errors uniformly over the other classes. A lone unlabeled vote on each new case is uniform regardless of the reader's accuracy. With overlapping readers define $`u_i=(K a_i-1)/(K-1)`$. Conditioning on the true label gives

```math
\Pr(Y_i=Y_j)=\frac1K+\frac{K-1}{K}u_i u_j .
```

Against a common independently sampled peer population of positive mean skill, expected agreement is strictly increasing in actual skill. With many distinct shared jobs it can rank readers without buying reference labels. If different readers get different partners or task mixes, the common positive factor can change; matching the partners, buying some gold, or modeling that assignment are candidate repairs. A systematic permutation of the true class names across the entire group remains observationally possible without external grounding. The earlier [agreement graph](R4_judges_without_gold.md) addresses differential overlap in the binary case.

To price creating the archive, a vote cost one unit and a reference for a particular image cost either one or ten more, shared by all its readers. Each fold received a total of 5,000 or 10,000 units. On a randomly selected image the office acquired an equal number of people sampled without replacement. It trained the simple plurality or verified score and again bought one of five on a new image. The table uses the original one-success/one-failure smoothing and averages 16 paired archive samples. These are design prices, independent of the authors' participant payments. [Archive construction and independent shortlist sum over erroneous ballots](../notebook/P4-R4-C001/buy_overlap.py)

| Budget per fold | Votes per old image | Peer comparisons | Reference costs 1 | Reference costs 10 |
|---:|---:|---:|---:|---:|
| 5,000 | 1 | 94.872% | 95.297% | 95.054% |
| 5,000 | 5 | 95.402% | 95.382% | 95.263% |
| 5,000 | 50 | 95.377% | 95.377% | 95.346% |
| 10,000 | 2 | 95.454% | 95.433% | 95.251% |
| 10,000 | 10 | 95.521% | 95.511% | 95.406% |
| 10,000 | 50 | 95.502% | 95.505% | 95.468% |

With one old vote per image, buying gold made an otherwise unusable *agreement score* useful. With repeated judgments, the price of a single reference was spread across the participants and the case for paying depended on its cost and the number of other independently made judgments. Small differences among middle-sized panels varied with the archive draw. None recaptured all the advantage of the full existing archive at these smaller budgets. The experiment reuses fixed judgments people actually made; participants were never told their future employment would depend on agreement. What happens if the archive itself gives assessors a reason to agree is a separate question.
