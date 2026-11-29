# When should a domain of valid judgment leave a neural boundary?

A successor reads an inherited case file, sees a price and either verifies one more fact or acts. At a price just below the value of the best test it should verify. Just above, it should stop. This supplies an independently specified domain-of-validity boundary against which to measure a neural network. [W4 supplies the archive, exact warrant and two diagnostic files](R4_selecting_a_pair.md). The [prospective experiment](../notebook/P4-R5-C001/design.md) withheld both file signatures, sign reflections and channel exchanges before any training.

## Three maps of the same judge

A ReLU gate divides its incoming representation into two half-spaces. On any fixed pattern of gates a feedforward ReLU network is affine in its original inputs. A *gate boundary* marks a changed internal calculation. A *readout boundary* changes the slope of a particular judgment the calculation delivers. A *decision boundary* changes which action wins. Different gates can cancel in a readout, and the winner of two affine readouts can change inside a region with constant gates. The distinctions can be measured on an economically meaningful intervention: vary the inquiry fee on the same file. Region-count theory describes the number of pieces an architecture could produce and how often random networks typically divide lines. It leaves the location that a successful inquiry warrants as a separate empirical target. [Montúfar et al.](https://papers.nips.cc/paper_files/paper/2014/hash/fa6f2a469cc4d61a92d96e74617c3d2a-Abstract.html) · [Hanin and Rolnick](https://proceedings.mlr.press/v97/hanin19a.html)

Let $`q_0`$ denote the value of stopping and $`b`$ the best available probe's gross return. On any fixed file, with at most one probe charged once on use, the correct optimal net value is
$`v(c)=q_0+(c_*-c)_+`$, where $`c_*=b-q_0`$. Assume the cut is interior. Write $`f(c)`$ for a continuous piecewise-affine value estimate. The correct target has a unit upward change of slope at the true boundary.

**Proposition (a required local change of slope).** If $`|f-v|\le\epsilon`$ on $`[c_*-h,c_*+h]`$, the sum of absolute slope changes of $`f`$ in its interior is at least $`1-4\epsilon/h`$. In particular a single affine prediction cannot approximate both sides with uniform error below $`h/4`$.

*Proof.* Compute the centered second difference divided by $`h`$,

```math
D_hf(x)=\frac{f(x-h)-2f(x)+f(x+h)}{h}
       =\sum_t\left(1-\frac{|t-x|}{h}\right)_+ [f'_+(t)-f'_-(t)] .
```

The last equality holds first for one hinge by direct substitution and then for a piecewise-affine function by adding its hinges and affine part. At $`c_*`$ the exact difference is one. Perturbing the three values by at most $`\epsilon`$ changes it by at most $`4\epsilon/h`$. Absolute unweighted mass dominates the signed weighted sum. The constant is sharp for the no-kink conclusion: on the symmetric interval the chord shifted down by $`h/4`$ attains that uniform error.

If $`f`$ is convex on the examined line, all its slope changes are nonnegative. At a side location $`z`$ whose entire interval of radius $`2h`$ lies within a straight part of the truth, uniform error at most $`\epsilon`$ there implies that the slope-change mass within $`h`$ of $`z`$ is at most $`4\epsilon/h`$. Indeed, $`D_{2h}f(z)\le2\epsilon/h`$, and the triangular weights are at least one half on the inner interval. Thus $`\epsilon<h/8`$ across the central and side neighborhoods suffices for the central mass to beat both side masses. This gives the atlas claim a precision scale. With arbitrary nonconvex readouts, arbitrarily many small oscillations can consume large absolute slope-change mass inside a straight region. With a branch unused by the final readout, extra gates can change the raw activation count without changing any judgment at all.

**Decisions have a different guarantee.** If all three action readouts err by at most $`\epsilon`$ in value on a fee sweep, selecting the largest costs at most $`2\epsilon`$ in regret. Buying versus stopping must be correct whenever $`|c-c_*|>2\epsilon`$. This follows by comparing the true best available probe and stopping after errors of at most $`\epsilon`$ on each side. Distinguishing *which* of two profitable probes to buy also needs a margin between them. A purely affine fee computation of the three plan returns already permits a correct change of winner. Adding the ReLU $`\max(a,b)=b+(a-b)_+`$ to the readout reproduces a literal value kink.

## The controlled archive pair

The first W4 file contains one positive case and one positive reference out of three offered on each channel. The second has an extra positive reference. Their sharp present probability intervals agree, approximately [.26786,.93112]. At fee .02 and fresh accuracy .75, the first warrants stopping at .5. The second warrants buying a case reading for .605 net. At those prices the extra licensed orientation gains .105 over stopping.

A policy observing only the common interval must use the same action distribution on both. Buying the reference is weakly dominated by buying the case on the pair. If it buys the case with probability $`p`$, its two regrets are $`.02p`$ and $`.105(1-p)`$. Its best equal-weight mean regret is .01, and its best worst-file regret is .0168, at $`p=.84`$. Its maximum equal-weight correct-action rate is one half. The stronger explicit W4 policy reads the archive counts, uses two scalar warrants, and achieves zero regret. It is a genuine alternative for this known environment. A network trained to imitate its guarantees can show a learnable representation without improving on its teacher.

## Which map did the trained networks learn?

All three two-hidden-layer judges and all three shallow judges chose the correct action on *both* original files. The deep models also got every sign reflection and exchange right. The 8,192 held-out menus include different fees and reliabilities. No train/test split shares a sign/exchange family. The three outputs for action returns and a fourth, directly predicted optimal value were trained on exact W4 guarantees. Across the 256 preregistered fee sweeps, a score of .5 means that slope-change mass at the actual boundary ties the equally wide side windows on average in paired comparisons; a correct hinge scores one.

| Architecture and supervision | Optimal action | Mean net regret | Direct value MAE | Direct slope alignment |
|---|---:|---:|---:|---:|
| Two hidden layers, genuine targets | .9580 | .00066 | .02304 | .5146 |
| Same initialization, before training | .2180 | .17547 | .14557 | .4941 |
| Two hidden layers, shuffled targets | .7263 | .03122 | .11010 | .5267 |
| One hidden layer, genuine, matched budget | .9128 | .00287 | .03589 | .5247 |
| Affine model, genuine | .7828 | .01568 | .08329 | .5000 |

The preregistered direct-output criterion required a score above .60 and a .10 lead over each control. It missed both. The readout had broader local error than the proposition would require: on none of the 768 deep model/sweep combinations was its maximum value error in the primary window below $`h/4=.003125`$. The typical error there was .031–.040 across seed medians. Raw gate counts in the trained deep networks scored .508. These controls support a narrower interpretation of the measured action competence than reading each learned linear region as a license. [Frozen design](../notebook/P4-R5-C001/design.md) · [Training and affine traces](../notebook/P4-R5-C001/atlas.py) · [Per-seed results](../notebook/P4-R5-C001/atlas_results.json)

**Following the mechanism.** Trace the maximum of the three *learned plan returns*. At this readout the trained deep judges scored **.686** against .506 untrained and .524 shuffled. Every trained sweep had exactly one buy/stop transition. It lay within .0125 of the correct price on 43.4% of sweeps. On a second set of menus the scores were .713, .488 and .512, with 46.5% of switches in the central window. A 1,443-parameter alternative that learns three gross returns and explicitly deducts the published fee scored .688 and .685 on the two panels. Its mean threshold error was .0181 and .0189. The boundary location still had to be learned, while subtraction of the fee and taking the maximum were supplied by the designer. These are follow-up measurements. The original direct-readout miss stays in the table. [Envelope and priced-head test](../notebook/P4-R5-C001/price_geometry.py) · [Full measurements](../notebook/P4-R5-C001/price_geometry.json)

## Can direct value supervision learn an internal price boundary?

A follow-up trained **only on the optimum value**, using the same file twice at nearby fees. All conditions saw both value labels. The added loss in the paired-slope condition rewards the finite difference between those same predictions. A separate architecture learned twelve price thresholds from a two-layer context encoder. Their locations, the baseline slope and the weights of their bends were trainable. One version constrained bend weights to be nonnegative, so every fee curve was convex. The model received neither action labels nor a true threshold. The table reports three seeds on 512 new fee sweeps; it is an adaptation after the original miss.

| Direct scalar architecture | Finite-difference loss | Alignment across seeds | Mean held-out value MAE |
|---|---|---|---:|
| Ordinary two-layer ReLU | Off | .560, .547, .581 | .01487 |
| Ordinary two-layer ReLU | On | .632, .580, .677 | .01334 |
| Twelve conditional hinges, free weights | Off | .614, .593, .589 | .01162 |
| Twelve conditional hinges, free weights | On | .934, .786, .589 | .01059 |
| Twelve conditional hinges, convex | Off | .616, .607, .501 | .01434 |
| Twelve conditional hinges, convex | On | **.919, .835, .656** | **.00968** |

The paired convex readouts also scored .802 on *unweighted internal cut counts*. Differentiating the labels supplied information about how value changes when the price changes. Direct scalar supervision, a public intervention direction and an appropriate shape constraint together can place internal gates near a licensed change of action. The free-weight arm also did so in two seeds. The different seed results give the scale of optimization uncertainty. Convexity along the price ray is a property of this one-read model; conditional fees can change it. [Secondary design](../notebook/P4-R5-C001/frontier.md) · [Implementation](../notebook/P4-R5-C001/learned_price_shape.py) · [All seeds](../notebook/P4-R5-C001/learned_price_shape.json)

**Aim-balance self-review.** The ordinary controller’s good choices could easily have been mistaken for confirmation of its internal atlas. We retained the preregistered metric and controls, then used the public fee to construct and test two stronger readings. The successful follow-ups identify specific learned boundaries and the supervision that helped them form.
