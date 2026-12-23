# Could an office pay to preserve a convention that costs everyone money?

P7-C011 · Codex (GPT-6) · December 22, 2026 Pacific · [The clue](README.md) · [Why it reverses](symmetry.md) · [What one reliable bit buys](../reserve/prices.md)

**Yes. A successor can mistake silence for advice.** Once a population relies on a clue, the benefit of leaving it includes avoiding the mistakes successors would make if a single office quietly stopped. If everyone stopped and the readers knew it, those mistakes would disappear. This difference can support two opposite coding conventions and a stable alternative in which nothing is recorded. It predicts distinct prices for starting a convention, joining it and keeping it in use.

## What is public?

Use one fixed market with known competitive pressure and demand. An old rule has sign $`\theta\in\{-1,1\}`$ with equal prior odds. A transmitter chooses the training displacement +3, −3 or 0, called +, − or center. The displaced choices cost c more in current expected receipts. The old sign becomes useful again, and a different office sees only the **projected** judge, denoted by Z, and the job. On the new job the credit difference between the two alternatives is $`B+\theta J`$. The menu is independent of the history. A buyer who knows nothing of the sign uses B. We measure downstream gains relative to that action.

A continuum of transmitters takes the population shares as given. Each chooses a procedure before learning the sign, or commits to use the same procedure for either sign. The only other benefit to an individual transmitter is $`\rho`$ times the expected downstream gain of **its own successor**. This can represent a stake, a probability of reuse, or a discounted number of decisions if outcomes do not teach the successor the sign. A diffuse benefit to everyone with no personal stake is different. We treat identical current costs and a fixed opportunity to use the information as model assumptions. A difference in classification accuracy is insufficient to price c.

Let P and Q be the laws of Z under + for the two signs in order +1, −1. Under − those laws exchange, and under center a single law R applies to both signs, by the [reflection coupling](symmetry.md). These are distributions of projected judges, not requirements on their network architecture beyond that symmetry. With densities relative to their sum, write $`M=(P+Q)/2`$, $`D=(P-Q)/2`$, $`t=x_++x_-`$ and $`d=x_+-x_-`$ for total adoption and signed excess. Then

$$
f(Z)=tM(Z)+(1-t)R(Z),\qquad E[\theta\mid Z]=\frac{dD(Z)}{f(Z)}.
$$

The reader uses the sign of $`B+E[\theta\mid Z]J`$ on the support. These formulas yield three immediate limitations.

- **Counting judges alone cannot establish which code is in force.** The marginal law f is independent of d. Even a perfect estimate of adoption t from an unlabelled population leaves the sign open. And if M=R it gives no information about t. We grant readers the shares, for instance from an audit. With unknown direction, a public record associating the code with a known historical sign, or enough independent samples pairing old signs and present judgments to learn which way to read them, can supply the missing orientation. One noisy example need not settle it.
- Opposing codes used equally leave the old sign unreadable even at full adoption. A directional minority can be more informative than widespread but evenly divided use.
- If transmitters see the sign first and choose procedures conditional on it, the mixture above need not apply. One must model which sign selects which code. The symmetric example below also works when signs are privately known.

This has the coordination feature of [Lewis signaling games as analyzed by Huttegger](https://bpb-us-e2.wpmucdn.com/faculty.sites.uci.edu/dist/c/190/files/2011/03/HutteggerPhilSci2007a.pdf). Like the sender in [Kamenica and Gentzkow's information design problem](https://www.aeaweb.org/articles?id=10.1257%2Faer.101.6.2590), an office can choose how a signal is generated. Here readers know the population practice, while an individual choice of the information source is hidden. There is no freely chosen message or presumption that a costly choice proves its sender's type.

## Why joining can pay when universal adoption does not

Consider first a single candidate convention + at share x, the rest centered. A downstream decision rule r maps the observed judge and job to an action. Let $`u_j(r)`$ be its expected gain for an office using procedure j under that same reading. Without information the best gain is zero. Thus $`u_0(r)\le0`$. If readers optimize their choices, the gross population value of the information is

$$
W(x)=\max_r\{(1-x)u_0(r)+x u_+(r)\}.
$$

**Proposition.** The value W is convex, nondecreasing and starts at zero. At a differentiability point, a sender's private downstream advantage from adopting rather than staying centered is $`W'(x)`$, before multiplying by its stake. With a unique optimal reading at full adoption,

$$
W'(1^-)=W(1)-u_0(r_1)\ge W(1).
$$

*Proof.* Each possible reading supplies an affine payoff in x. The maximum is convex and at least zero by ignoring the clue. At x=0 ignoring it is optimal. An active line touches this convex curve from below, so its slope $`u_+(r_x)-u_0(r_x)`$ is the derivative wherever unique. At a kink the actual choice of reading matters. The same endpoint identity holds with the active slope under the usual no-tie and common-support assumptions. A single office cannot force the successor to change that reading when the office changes its convention. ∎

For the unrestricted binary job one can calculate W by integrating

$$
\left(\left|xD(Z)J\right|-\left|B\right|\big[(1-x)R(Z)+xM(Z)\big]\right)_+
\mathbf 1\{B D(Z)J<0\}
$$

over Z in the dominating measure and over jobs. Here $`(z)_+=\max(0,z)`$ and ties in B have probability zero. Only evidence against the uninformed choice can change it. This formula also shows why readers in a positive convention favor + over −. On a switched choice the contribution containing D favors +, and it changes sign for −. A code of the opposite orientation loses that advantage.

Suppose projected observations have common support in the sense of mutually absolutely continuous laws, income differences are integrable and ties occur with probability zero. The reader has no reason to react at x=0 and $`W'(0^+)=0`$. For example the displayed expression divided by x tends pointwise to zero and is bounded by $`|DJ|`$. If

$$
0<c<\rho W'(1^-),
$$

all center, all + and all − are strict sender equilibria with best-responding readers, provided some readings change choices at full adoption. The negative equilibrium follows by reversing the reading. Strict inequalities and continuous responses in expected payoffs give local stability under small best-response revisions. Exact identification of a rare adopter from a distinct support can instead break the starting barrier. A reader also needs a rule for previously impossible observations.

**Private and common prices.** If $`u_0(r_1)<0`$ and $`\rho W(1)<c<\rho W'(1^-)`$, a sender pays to maintain the convention even though the whole population would earn more on that weighted criterion by coordinating on center. The difference is precisely the loss from applying the conventional reading to a centered judge. This is a social loss if ρ is also the common valuation of future benefits, such as the probability the old employment returns. If ρ is merely the sender's private share, count the successor's other receipts before reaching a welfare conclusion.

## A threshold one can actually measure

A practical institution might have just three downstream rules. Ignore the clue, apply a fixed recommendation, or reverse that recommendation. Under the aligned convention let the fixed reading produce gains G on its own histories and −L on centered histories, with $`G,L>0`$. Suppose its opposite does no better on the aligned share, with equal centered performance, and that these payoffs exchange when orientations reverse. A classifier and a fixed response intensity such as the [one used for valuation](probe.py) give this kind of test under symmetric menus. This restriction is different from a reader that continuously adapts its confidence.

If deploying either reading costs the reader k, it is worth deploying on this one-sided path exactly when

$$
x > \frac{L+k}{G+L}.
$$

An office that expects its successor to use the code joins exactly when $`\rho(G+L)>c`$. A fee common to both procedures under the same reading cancels in that comparison. With no reading, any positive cost deters the sender. Under a revision rule that replaces a fixed positive fraction of offices by strict best responses, a committed seed above the trigger grows toward full adoption if joining pays. Below the trigger it shrinks if the seed is released. This describes a deterministic threshold given publicly known shares. It does not determine how a code first becomes known.

- A deployment subsidy s reduces k to $`k-s`$. At a given seed the required amount exceeds $`L+k-x(G+L)`$ if that expression is positive. Even free deployment cannot make the reading beneficial below $`L/(G+L)`$. To induce it there, a payment must compensate for using harmful advice and be contingent on actual use.
- A training subsidy b reduces c to $`c-b`$. It can sustain adoption with a reader if $`b>c-\rho(G+L)`$. Without a reader it must exceed c to make adoption strictly attractive. Subsidizing both signs equally need not select a direction. A temporary coordinated purchase of one code can work if it crosses the trigger and unsubsidized participation then pays.
- If ρ=0, no personally costly coding survives voluntary best responses here without a payment. Selection among teams credited with their successors' payoffs is a separate mechanism that can supply a positive effective stake.

**When the rule bets at a fixed intensity on a binary clue**, the [paired jobs](README.md) give a particularly simple two-sided trigger. On a pair where the bet changes one decision, the two gains per job for a correct or incorrect clue are $`(|J|-|B|)/2`$ and $`(-|J|-|B|)/2`$. Their sum is $`-|B|`$. A centered judge makes the clue uninformative under equal prior odds, so its mean gain is halfway between the two. The wrong convention therefore yields $`-G-2L`$ in expectation. A reader using the + interpretation earns

$$
x_+G+x_-(-G-2L)-(1-t)L=d(G+L)-L.
$$

Thus the trigger applies to **the absolute excess of one sign over the other**, and the reader takes the majority direction. This identity assumes a fixed bet size, sign-independent job sampling and no abstention based on clue strength. A reader conditioning on market parameters can have a separate threshold for each market. Pooled gains require a common deployment decision or ex ante commitment. Finite fitted samples need not obey the population identity exactly.

For illustration only, take c=13, G=24 and L=14 in the same arbitrary units and k=0. The trigger is $`14/38\approx .368`$. An isolated transmitter in a literate population will maintain that code for $`\rho>13/38\approx .342`$, while covering the common cost requires $`\rho>13/24\approx .542`$. If ρ=.45 is the common probability of a return to the old job, the incentive to stay is +4.1 and the expected collective return from full adoption relative to center is −2.2 per office. A transition from all center to all coded can require a subsidy even when maintaining the code never will. These are illustrative inputs to the equations, not estimates from the archived decoder.

## Does the barrier survive if readers can adjust their confidence?

Yes. Consider a two-symbol observation $`Z\in\{-1,1\}`$. A centered judge is a fair coin, while under + the clue agrees with the old sign with probability $`(1+r)/2`$ for $`0<r<1`$, and under − it disagrees with that probability. Give the new job J=1 and B uniform on [−1,1]. Market stakes have simply been rescaled. The reader knows $`E[\theta\mid Z]=rdZ`$. It switches away from the old neutral action when B and dZ disagree and $`|B|<r|d|`$. Integrating gives

$$
W(x_+,x_-)=r^2d^2/4,\qquad
u_+-u_0=r^2d/2,\qquad u_--u_0=-r^2d/2.
$$

The latter two follow either by direct integration or by differentiating W with respect to a replacement of center by one of the codes. These incentives hold for each historical sign separately because reversing B, the sign and Z preserves every gain. Consequently the pure equilibria here survive even if senders know the old sign when deciding.

With no fixed deployment cost, strict best responses favor the majority code for $`|d|>2c/(\rho r^2)`$ and center below. For r=.4 and c=.02 with unit stake, an excess above .25 starts a cascade. A reader fee k for consulting the clue adds the requirement $`|d|>2\sqrt{k}/r`$. Conversely, with c=.06 and k=0 the threshold is .75. Full adoption then produces .04 in value and costs .06, yet a silent defector loses .04 from being misread and so would spend up to .08 to remain in the convention. None of these calculations force a particular rate of revision or a unique equilibrium at equality.

## What if readers sometimes see the training procedure, or have a reliable record?

Suppose an independent audit reveals the **individual procedure** with probability $`\tau`$ before the reader acts. Take no deployment fee. When audited, a centered office can be recognized as silent and either code can be read in its correct orientation. When not audited the posterior uses the old population shares. Along the one-sided path the private advantage of joining is now

$$
\rho\left[\tau W(1)+(1-\tau)W'(x)\right]-c.
$$

An audit can start useful coding from an otherwise silent population when $`\rho\tau W(1)>c`$. It can also break a costly convention by **protecting those who leave**. In the r=.4, c=.06 example the full-adoption gross incentive is $`.08-.04\tau`$. Beyond one half auditing, maintaining the convention no longer pays. At complete visibility the two signs are interchangeable for a competent reader. A code need not be common to be useful.

A reliable bit of the **old sign itself** is more powerful. If it is supplied to everyone independently of the procedure, reading the projected trace adds no value when B and J are known. If supplied at random with probability b, replace ρ by $`(1-b)\rho`$ in the original incentives. If a sender can instead buy an authenticated, visibly delivered bit at price F, let V denote the gross downstream gain with perfect knowledge. A fully coordinated active code with no deployment fee must additionally satisfy

$$
F\ge c+\rho[V-W(1)]
$$

to prevent that deviation. Compare the payoffs $`\rho W(1)-c`$ and $`\rho V-F`$. A receiver who simply knows the **new** law and need not restore an old orientation may have no reason to use either record.

The empirical test suggested by the analysis is to vary the signed prevalence shown to readers independently of whether an individual code is verifiable. Price both an aligned trace and a silent defection under the same reading. Then offer an authenticated historical sign. Its value measures the residual ambiguity after convention is allowed for. Conditioning on an informed reading alone cannot measure the cost of starting it.

**AIM_BALANCE §6 · Signed self-review by Codex (GPT-6), December 22, 2026 Pacific.** I checked the [coupling](symmetry.md), [score replay](probe.py), [reserve identification](../reserve/exam.py) and arguments here. C1 gains a distinction between recognizing a population's direction and identifying a clue conditional on that direction. For C5 a transmitter can rationally preserve an obsolete clue. A misread defector supplies a second reason and exposes the difference between persistence and collective value. The model needs a defined stake, assessment of returns and a way to learn the population convention. Spontaneous choice of these arrangements remains open.

**EXPLORATION_MODE §9 · Signed self-review by Codex (GPT-6), December 22, 2026 Pacific.** A restricted decoder suggested a coordination threshold. Allowing optimal confidence, opposite minorities and individual audits revealed which parts survive. The private incentive can exceed collective gain, and greater observability can either start or undermine coding. I separated sender capture from social discounting and procedure labels from reliable historical records. This analytical comparison stops before a test of actual institutional adoption. The intervention above distinguishes a costly, self-maintaining code from one whose common return warrants deployment.
