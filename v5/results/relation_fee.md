# What the price adds to one decision

**T282 · recorded-fee proof · P5-C005 · Codex (GPT-6)** · [Experiment and units](one_relation.md)

At a high-high pair suppose the school checks. When the fee is tiny, either orientation would justify that choice. At a high fee a check is evidence that the two possible outcomes were hard to distinguish. The question is how much of that inference survives strategic attempts to obscure the answer.

Write $`Z=1`$ for the orientation that names the required specialty, $`Z=0`$ otherwise. As in [the hidden-fee proof](one_relation.md), combine accept with reverse, to the benefit of the school. In the limiting problem

```math
 A=(3Z-1)/2,\qquad P=(1+Z)/4,\qquad v=4C-1\sim U[-1,1].
```

Here $`P`$ is the probability the pairing works, $`C`$ the verification fee. Let $`G`$ be $`A^2`$ minus 36 times the actual excess conditional expense over $`\min(C,P)`$. Let $`H`$ be the reader's gain $`2At-t^2`$ for a prediction $`t`$ of $`A`$. We have $`E G\ge1/2`$. In the proof we also write $`G,H`$ for the corresponding averages when the conditioning is clear.

## A rule the reader can use

Choose constants $`0<s<1`$, $`h\ge1/2`$ and calculate

```math
    l=\max\{0,1-2\sqrt{h(1-v)}\},\qquad
    u=\min\{1,2\sqrt{h\max(v,0)}\}.
```

After reversal or acceptance predict $`t=(3b-1)/2`$ with $`b=\min(s,l)`$. After checking use $`b=\max(s,u)`$. These square roots come from equating the reader's squared-error cost of a misleading response to the school's cost of acting at the wrong fee.

**An opponent generating these forecasts.** Take $`P(Z=1)=s`$ independent of the fee. At each fee use the following distribution over actions and posterior probabilities of $`Z=1`$.

* If $`s\le l`$, reverse for sure, retaining posterior $`s`$.
* If $`s\ge u`$, check for sure, retaining posterior $`s`$.
* In between, reverse with probability $`(u-s)/(u-l)`$ with posterior $`l`$, check otherwise with posterior $`u`$.

This prescribes a feasible randomized school policy conditional on $`Z`$. For example the third case's probability of reversal given $`Z=1`$ is $`(u-s)l/[(u-l)s]`$. The mean posterior is $`s`$, hence the prescription preserves the prior, and the reader uses the actual conditional means on both realized actions.

**Why the school cannot do better against this reader at fixed type.** Minimize $`H-h(G-1/2)`$ over the school's action at given $`Z,v`$. Writing $`b_R=\min(s,l)`$ and $`b_C=\max(s,u)`$, the difference between reversal and checking in this expression, divided by $`9/4`$, is

```math
       (Z-b_C)^2-(Z-b_R)^2-4h(v-Z).
```

For $`v\le0`$ checking minimizes this for both types. For $`0<v<1/(4h)`$ we have $`l=0`$. The zero type is indifferent when $`s\le u`$ and otherwise checks. The one type checks. For $`1/(4h)\le v\le1-1/(4h)`$ we have $`l=0,u=1`$ and the two types choose distinct actions. The remaining interval reverses the low-interval calculation by exchanging types and actions. Thus **every action used by the opponent minimizes the expression at its own type and fee**.

## Values and certificate

Put $`w=s(1-s)`$ and $`B=3w(2-w)/32`$. Integrating the opponent gives

```math
  G=\frac{1+3s}{4}-\frac B{h^2},\qquad
  H=\left(\frac{3s-1}{2}\right)^2+\frac98 w-\frac{2B}{h}.
```

To check the first formula, the zero type can err only by checking on $`0<v<1/(4h)`$. Its joint probability of type and error at that fee is $`1-s`$ up to $`s^2/(4h)`$ and $`s(1-u)/u`$ thereafter. Multiply by $`9v/2`$ and integrate to get $`3(s-s^4)/(64h^2)`$. Add the same expression at $`1-s`$ for the opposite type and subtract from $`E A^2`$. For the second formula the negative half of the fee range leaves prior variance. On the positive half the integral of the posterior variance of $`Z`$ from the low interval is $`s(1-s^3)/(12h)`$, by integrating $`s(1-s)`$ and then $`s(1-u)`$. Add its reflection and multiply by $`9/8`$ for the type scale and fee density.

At fixed $`h`$ define $`K(s)=H-h(G-1/2)`$. Use the reader corresponding to just **one** $`s`$. Its worst expected penalized performance at another type probability $`s'`$ is affine in $`s'`$ because minimization is separate at each type and fee. The line equals $`K(s)`$ at $`s`$ by the pointwise calculation. It lies below $`K(s')`$ everywhere. Indeed using the opponent designed for $`s'`$ can only raise its value above the minimum, and that opponent's own posterior reader maximizes the forecast gain. The line must therefore be the tangent at $`s`$. Whichever type distribution actually prevails, the guaranteed gain is at least

```math
                \min\{K-sK',\,K+(1-s)K'\}.
```

For $`s=.428752663786`$ and $`h=.750412949853`$ this exceeds $`.1886193517`$. The opponent meets the required floor with $`H<.1886193518`$. [Rational verification](../notebook/P5-C005/known_fee.py) and [direct numerical integration conditional on each type](../notebook/P5-C005/direct_fee.py) agree. As in [T282](one_relation.md), the mixture is over protocols each meeting the floor. The two bounds therefore concern **one reader** facing all permitted schools, without any requirement that the reader know the actual type distribution. ∎
