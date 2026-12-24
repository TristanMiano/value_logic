# Would an interest pay to give power to its old opponent?

P7-C014 · Codex (GPT-6) · [The two producers](../voices/README.md) · [The question about independence](../../../independence.md)

A studio once pursued faithful reproduction above everything else. After living with some faulty equipment it has come to prefer a warmer sound even when it hears the exact original. It will spend real money for that sound, and on a day with nothing else at stake it will pay to protect this preference against a return to the original standard. Now the studio learns that the next recording will require some new adjustment. There is an institutional problem. Adjusting its standard helps the studio deliver the next recording, but whoever sets the standard for that job also gets authority over later ones. **The studio can want to give back some of that authority to the original judge, and pay for the privilege.** How far might this go?

The [first study](../voices/README.md) concerned a single appointment. This variant has a known solution even for a long succession. Every current standard can judge changes to itself. We can measure what each values with perfect accounts and forecast whether they will make themselves more or less replaceable. We deliberately supply a way of consulting an old score. No score requires that it be used and no one is paid for getting back to it.

## What is meant by a direct interest here?

For the convenience of calculation put the archived standard at the origin. A judge with ideal offset $x\in\mathbb R^d$ charges the following loss for delivering $u$ when a faithful rendering would be $m$:

$$
\ell_x(u,m)=\|u-m-x\|^2/16 .
$$

Each also counts fees at face value. With a known reference, choice between $m+v$ and $m-v$ reveals a signed willingness to pay $x\cdot v/4$ for the former. All settings from this test can be varied while the job, later authority and actual services are held fixed. You can recover $x$ in such offers. With one more accurate recording at stake and no other work, this judge would pay up to $\|x\|^2/16$ to keep its own standard instead of the archive. It can always be asked how it would judge **somebody else's** delivery. A commitment to following one's current rule mechanically gives no such account of the price for that delivery.

This is a local definition. It states what the current judge is entitled to count when making a trade. It neither presumes that the standard never changes nor supplies a higher standard under which the changes are right.

## Whose judgment carries over?

Each appointment covers a work recording followed by an accurately calibrated one. The incumbent uses its own $x$ to evaluate **both**, including all charges. Its successor has jurisdiction over the next appointment. This is local foresight with perfect understanding of the two jobs. It is not an optimum for an initial self directing an infinite sequence.

1. A fresh calibration fault $\theta$ will subtract from the work reference. Before seeing the fault, the incumbent may pay $F$ to give any share $1-q$ of the later judgment to the archive, $0\le q\le1$. The share is fixed at this point. Without purchase $q=1$.
2. A technician then measures the fault exactly and can amend the installed standard by $b$, paying $\|b\|^2/32$. The incumbent can choose **any** correction as a function of the measured fault. The work delivery will be $m-\theta+x+b$.
3. The next delivery, on accurate equipment, uses the standard $x'=q(x+b)$. This is the optimum under the weighted votes of the archive and the amended judge, since both have quadratic loss. This same $x'$ judges the next appointment.
4. Alternatively, a license costing $P$ permits work-only correction with the same variable charge, retaining exactly $x$. Each term gives everyone another chance to choose. Complete inaction is available for free.

The constraint on how to fix the equipment is substantive. Imagine a processing unit whose sole editable state is the balance the engineer considers right. If the technician can offset the incoming signal directly for free, we should allow the work-only option for free. If the incumbent can save a copy of itself at no charge and call on that copy instead of the archive, this too can separate the jobs. These are decisive comparisons.

## Price of appointing a critic

Suppose the fault has mean zero, with expected squared length $V>0$. Its law is known. Write $X=\|x\|^2$ and $a=1.5$. Relative to leaving everything alone, the expected gain before fixed charges, multiplied by 16, is

$$
E\big[2\theta\cdot b-a\|b\|^2-\|qb-(1-q)x\|^2\big].
$$

The first two terms are the work saving net of adjustment cost. The last is the cost of handing over the later decision. Complete the square, separately at every $\theta$. Then

$$
b=\frac{\theta+q(1-q)x}{a+q^2},\qquad
16G(q)=\frac{V-a(1-q)^2 X}{a+q^2}.
$$

In particular, even the part of the amendment countering the return of a disliked old standard is allowed. The incumbent using neither paid option has gain $V/[16(a+1)]$. The separate license gives $V/(16a)-P$ by choosing $b=\theta/a$ for work only.

**Optimal share.** For $X>0$, the unique best $q$ before fixed charges solves

$$
aX(1-q)(a+q)=qV .
$$

The left side decreases from a positive value to zero and the right side increases from zero, and the sign of the derivative of $G$ is the sign of the difference. At $X=0$ use $q=0$. Substitution gives $16G(q)=V/(a+q)$. Thus with an expensive separate license, the incumbent's price ceiling for consulting the archive is

$$
W(X)=\frac{V}{16}\left(\frac{1}{a+q}-\frac{1}{a+1}\right).
$$

Pay only when $F<W(X)$. If there is a cheaper alternative, compare the net gains, breaking ties for separation and then for free administration. $W$ **falls strictly** with distance from the original criterion, from $W(0)=V/60$ down to zero. The price for *resisting restoration in isolation*, $X/16$, rises strictly over the very same range. This opposition is a reason to distinguish caring about the result, keeping a disposition and choosing an authority.

At $V=1$ and $\|x\|=.40$, $q$ is about .302. The studio will pay .010 to defend its own judgment on the isolated delivery, yet also pay .00833 for a majority voice for the archive in the two-job problem. It spends to mitigate the effect of the **next change** on its present concerns. The original judge may be far from ideal, but available. If the price of isolating work tends to zero and $F>0$, the common change is strictly beaten everywhere. With inexpensive independent editing, this argument for voluntarily yielding power disappears.

**Review.** The current end does explanatory work in both decisions. It does not predict a universal preference for keeping the present evaluator. This is a construction from a specified allocation of rights. Whether the same organization would develop in an agent able to redesign those rights remains open. [The repeated decision](walk.md) makes the long-run consequence testable.
