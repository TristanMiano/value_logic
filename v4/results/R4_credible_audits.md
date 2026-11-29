# When a judge can credibly elicit the evidence it hopes to inherit

A peer archive can [pick a good reader before buying ground truth](R4_sparse_readers.md). If readers know their standing depends on the record, producing useful independent evidence is a separate achievement. Here a judge's ability to *spend a receipt again on its successor's decisions* can make sincere, costly judgment a strict best response. The reviewing office chooses each audit after seeing the reports. How often a successor actually needs the evidence separates existence of the high-effort practice from selection of it.

## A reviewer's incentive and an examiner's incentive

Two examiners see a shared fair bit $`U`$ with no connection to an independent fair truth. Each can pay $`c`$ to see a private sign correct with probability $`s>1/2`$, independent conditional on truth. After choosing whether to buy, they submit simultaneous binary reports. They see $`U`$; the office sees only the reports. On agreement the office can follow the common report, on disagreement it can choose a verdict, or it can buy an independently correct reference at $`g`$ and use that verdict. A correct decision is worth one. Each examiner loses a bond $`B`$ on an audited error. The funds go outside the office, so its own reason to verify is the gain in its decisions. Participation and collecting the bond are assumed. These are institutional counterfactuals, separate from the arrangements in the human data.

If both examiners buy and report sincerely, they agree with probability $`A=s^2+(1-s)^2`$. The error of agreement is $`e_A=(1-s)^2/A`$, and either report on a split errs with probability one half. For $`e_A<g<1/2`$, the office would audit *only disagreements*. If the probabilities of auditing a split and an agreement are $`d,a`$, the private benefit of buying instead of using a free convention against a sincere peer is
```math
B(s-1/2)[s d+(1-s)a].
```
Given an erroneous report, the peer is correct with probability $`s`$ and triggers the split rate. Given a private sign a true report minimizes this expected penalty. All reports with no information have error one half. Thus buying and reporting truthfully is a strict best response exactly when the displayed benefit exceeds $`c`$.

**Commitment benchmark.** A reviewing office able to promise the least costly random audits supporting full effort should spend on splits first. A unit of split-audit probability costs $`2s(1-s)`$ expected audits and contributes $`s`$ inside the brackets. A unit for agreements costs $`A`$ and contributes $`1-s`$. The former is more efficient since $`A>2(1-s)^2`$. Fill $`d`$ up to one before increasing $`a`$; equality buys weak incentives and any available slack buys strictness. A report-independent gold lottery instead needs probability at least $`c/[B(s-1/2)]`$. These calculations concern supporting full effort at the sincere profile, not dominant implementation. Report-sensitive spot checking and the perils of actively rewarding consensus are established results. [Gao, Wright and Leyton-Brown](https://uwspace.uwaterloo.ca/items/19ea8bc1-f265-48d7-8ce4-8591b86a928a) · [Report-Sensitive Spot-Checking](https://www.ifaamas.org/Proceedings/aamas2020/pdfs/p1593.pdf)

**Discretion has its own positive force.** If both reports together carry no information, the office wants to audit every observed combination when $`g<1/2`$. Each examiner then incurs expected penalty $`B/2`$. A unilateral purchaser reporting the private sign can lose at most $`B(1-s)`$, even if the office handles unprecedented reports differently. Thus $`c<B(s-1/2)`$ rules out *any* completely uninformative equilibrium of this kind. Yet when $`Bs(s-1/2)<c<B(s-1/2)`$, the fully sincere profile also fails under a single discretionary owner. Its successful agreements make the promised extra checks unattractive. A partly informative equilibrium explains where the practice can settle.

## Solving for partial effort

Consider symmetric strategies in which each examiner buys independently with probability $`x`$, reports the sign if bought, and uses $`U`$ otherwise. The calculation of deviations permits use of $`U`$ even by a purchaser. Agreement probability and its error are
```math
A(x)=1-x+Ax^2,\qquad e_A(x)=\tfrac12-\frac{(s-1/2)x}{A(x)} .
```
These follow by conditioning on zero, one or two purchasers. Agreement error decreases strictly because $`A(x)-xA'(x)=1-Ax^2>0`$. A split remains indifferent between the two state labels by symmetry and exchangeability. At the $`x_g`$ with $`e_A(x_g)=g`$, the office can mix its audits of agreement. Else it strictly prefers to audit them below that effort level and to skip them above it.

With every split audited, the advantage of acquiring the sign before paying its fee, including the best choice of report, is
```math
G(x,a)=B\left[a(s-\tfrac12)+(1-a)\frac{Ax-(1-s)}{2}\right]_+ .
```
To see this, a blind examiner minimizes its expected verified errors by reporting $`U`$. When its private sign agrees with $`U`$, that choice remains optimal. On the half of cases when it differs, reporting the sign corrects an error with conditional probability $`s`$ but can introduce an error with probability $`1-s`$. In the first case an error from copying $`U`$ would face audit probability $`a+(1-a)xs`$. In the second an error from departing from $`U`$ faces $`a+(1-a)(xs+1-x)`$. Taking the positive part of the difference and multiplying by one half gives the formula. It covers selective reporting after paying.

Let $`s=.75,\ B=1,\ c=.21,\ g=.26`$. The point $`x_g=.60`$ is the unique equilibrium effort frequency in this symmetric class with a single office. Below it the audit of every report makes effort worth .25; above it split-only audits can make it worth at most .1875. At the boundary the office audits agreements with probability $`59/75`$, giving exactly .21. The office audits 86.67% of cases and its own accuracy net of audit fees is .740, the same as obtaining a reference every time. Full effort could be supported if audits were precommitted, with $`d=1`$ and $`a=.36`$ at the weak boundary, 60% total. Once the reports arrive, a lone correct decision justifies no such agreement checks in the fully sincere population.

## A successor whose decisions matter

Suppose with probability $`h`$, after reports arrive, a successor also needs two decisions on the *same underlying fact*. One reference settles all three decisions. The reviewing office values the subsequent users' actual correct decisions as well as its own. At full effort, agreement error is .10. The office voluntarily buys on high-use agreements because $`3(.10)>.26`$; it skips a low-use agreement because $`.10<.26`$. Every split warrants a check. Thus $`a=h`$ without a precommitted gold lottery. The incentive to buy genuine information is now $`.25(.75+.25h)`$.

| Availability of the two later uses | Equilibrium effort per examiner | Audit fraction | Accuracy of current verdict | Current payoff net of audit fees |
|---|---:|---:|---:|---:|
| None | .600 | .8667 | .9653 | .7400 |
| On 40% of cases, lower-effort equilibrium | .600 | .8667 | .9653 | .7400 |
| On 40%, full effort | 1 | .6250 | .9625 | .8000 |
| On 80%, full effort | 1 | .8750 | .9875 | .7600 |

At 40% there is also an interior equilibrium with effort $`74/75`$. Full effort is strict against individual deviations, yet starting from an expectation of less effort still supports a different audit practice. For the stated parameters, $`h>59/75`$ selects full effort throughout this symmetric class. High-use agreements always warrant buying since $`3e_A(x)\ge .30`$. At $`x_g`$ even the lowest credible audit rate for agreements then gives $`G(x_g,h)>.21`$. Above $`x_g`$ the advantage grows with $`x`$; below it even low-use agreements are audited. Fewer than 36% high-use arrivals cannot support full effort, and equality admits indifference. Making many inherited receipts worthwhile can restore a unique effort frequency at a higher present audit cost. Other asymmetric strategies, exit, correlated side information or strategic decisions about disclosing the downstream demand require their own analysis. [Exact enumeration of every reporting deviation and the office's best responses](../notebook/P4-R4-C001/audit_equilibrium.py)

Classical costly-verification models distinguish a precommitted monitoring scheme from an audit the principal will carry out after receiving a report. The contribution here is to connect that distinction to the *creation* of an inherited peer record and price it in independent later uses of the same fact. Earlier [outcome settlement](R4_settlement.md) assumed enforceable audit probabilities; this construction supplies one reason an incumbent would choose the requisite checks at decision time. A policy that merely pays readers for matching each other has a different incentive structure from using past agreement to choose whom to ask. [Halac and Yared](https://economics.yale.edu/sites/default/files/halacyared_2017.pdf)
