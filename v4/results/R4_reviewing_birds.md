# When is it worth reopening another judge's bird identification?

**W4.1, empirical replay with explicit costs.** A successor can ask more readers, look up how divided the original readers were, or pay for a judgment from someone whose past work was checked. On Welinder and colleagues' Bluebirds files, these choices have very different payoffs. The reference labels and individual votes are observed. Prices, handoffs and purchases are modeled, and no participant was subjected to the proposed policies.

The public CUBAM demo contains **108 photographs, 39 readers, and all 4,212 binary labels**. Forty-eight reference labels indicate an Indigo Bunting. The remaining images are the comparison class. Welinder et al.'s paper describes a larger bird experiment with 200 images and 40 annotations per image. Our counts and estimates concern the available demo. The full-panel majority was correct on 82 of the 108 images. Readers can share a difficult visual distinction. Three more readers on a difficult image need not supply three independent 75%-accurate tests. [Authors' paper](https://vision.ucsd.edu/sites/default/files/publications/pdfs/The%20Multidimensional%20Wisdom%20of%20Crowds.pdf) · [pinned annotated data](https://github.com/welinder/cubam/tree/fe5ba700f1adbb489c69af311558d64370d73d36/demo/bluebirds)

## Three initial readers, a ruling, and a possible challenge

Seed a ruling with three distinct uniform readers. A correct final decision pays one, buying another distinct reading costs .01, and changing the ruling costs .10. Initial votes are already paid for. The primary comparisons allow up to 34 further readings. For each photo, integrate over initial votes and all subsequent uniformly drawn reader orders without replacement. Each photo receives equal weight. The [calculation](../notebook/P4-R4-C001/bird_challenges.py) also repeats the comparison for a single initial reader and checks the weights of terminal inspection histories.

A stop-or-inspect rule compares keeping the ruling, paying to reverse it and buying the next report. The independence model assumes each reader is right with probability .75 under either state, with equal prior odds. The alternative learns the distribution of the *whole panel's positive count* for each reference class on 54 other photos. It adds one pseudo-image spread evenly across count values per class. From that model it computes the without-replacement likelihood of the reports actually purchased. A backward recursion prices stopping and each further read. The two folds alternate sorted photo identifiers and swap training and test roles. No held-out count or reference label enters a choice.

| Procedure after a three-person ruling | Accuracy | Further reads | Share amended | Net payoff |
|---|---:|---:|---:|---:|
| Keep the standing ruling | .6852 | 0 | 0 | .6852 |
| Buy two, use the five-person majority given the initial tally | .7131 | 2.00 | .1304 | .6801 |
| Challenge by a capped contrary tally | .7303 | 2.34 | .1640 | .6905 |
| Challenge by the scheduled four-state procedure | .7548 | 6.57 | .2059 | .6685 |
| Independent-reader decision model, original majority only | .7558 | 6.08 | .1861 | .6764 |
| Learned distribution of panel counts, original majority only | .7789 | 5.24 | .1651 | .7100 |
| Same learned model, also record whether the original vote was unanimous | .7753 | 4.11 | .1613 | .7181 |

Retaining whether the three original judges agreed saved **1.13 further readings per case**. The mean net gain was .00814 per photograph, with a paired image-resampling interval [.00542,.01079]. In this comparison the extra field improved the stopping decision even though the resulting accuracy was slightly lower. The trained count model improved on the independent model by .03361 [.00153,.06733] with only a ruling available. The intervals describe variation across these images conditional on the two fitted rules. On the 26 photos that the whole crowd mislabeled, continuing by capped tally reduced accuracy from .318 to .249. The trained count model attained .360 on those same photos. Decisions never used that retrospective subgroup label.

If the reference verdict itself could be bought for .20, the trained rule asked for it on 92.53% of cases with the original ruling alone and 80.09% with the extra field. Net returns were .76495 and .76574 respectively. Here the .20 service is a proposed outside option; the published dataset does not demonstrate a field expert available at that price. [Prior choices and analysis plan](../notebook/P4-R4-C001/record.md) · [challenger definitions and their calibrated case](R4_amending_a_ruling.md)

## A different resource is a verified record of who can tell the birds apart

On each 54-photo training fold, choose the four readers with highest smoothed balanced accuracy. In this comparison draw the three original judges from the other 35, and keep only their majority. Every named-reader method then has the **same four** available witnesses. Estimate each reader's class-specific probabilities on the training fold, or estimate their joint four-bit patterns with smoothing. Price the best next reader, further questions and stopping by exhaustive recursion over the four possible names. The fixed-order comparator can select the best of all 24 orders for the original ruling and stop after any response. It cannot reorder the remaining readers after hearing an answer. Old votes, held-out votes and charges are identical across methods. [Named-reader comparison](../notebook/P4-R4-C001/named_readers.py)

| Method | Accuracy | New reads | Net payoff |
|---|---:|---:|---:|
| Retain three-person ruling from outside these four | .6538 | 0 | .6538 |
| Ask one uniform remaining reader | .6376 | 1 | .5891 |
| Ask the one strongest on earlier verified work | .8889 | 1 | .8477 |
| Four named readers, independent class-specific model, fixed order with stopping | .9046 | 2.3640 | .85181 |
| Same model, allow adaptive choice of names | .9046 | 2.3647 | .85180 |
| Joint four-reader pattern model, adaptive names | .8794 | 1.9810 | .82729 |

The strongest past reader was right on **96 of 108** held-out identifications, including 16 of the 26 whole-panel majority errors, and missed two cases on which the majority was right. The net margin over asking one uniform remaining reader was .2586 [.2050,.3063]. Actual reader histories were substantially more valuable than optimizing the fine order of a good shortlist. The flexible joint pattern on 54 training images also transferred less well than the simpler class-specific model here. With only the ruling and a .20 adjudication option, the latter model chose outside adjudication on 2.30% of cases, compared with 92.53% for the anonymous full-panel count model in the earlier experiment. The initial reader pools differ between those two experiments.

At the assumed prices, buying all 39 opinions and an external label on 54 training images would cost 31.86. If the observed .2586 margin continued, it would recover that cost in about **124 future cases** compared with paying for one uniform new reader. This is an expected-payoff illustration conditional on repeated work from the same panel. Choosing from previously unseen people is a different decision. The original authors' multidimensional model already estimates competence, bias and image difficulty. Other work has also selected which crowdsourced labels to verify. The contribution here concerns what to hand down and what inquiry it pays to undertake on the next image, under actual disagreements and an explicit charge for amending past work. The data support neither a universal accuracy parameter for all birds nor a claim to beat the authors' full-data classifier. [CUBAM authors' implementation](https://github.com/welinder/cubam) · [selective verification for crowd labels](https://ml.cs.tsinghua.edu.cn/~jun/pub/selective-crowds.pdf)
