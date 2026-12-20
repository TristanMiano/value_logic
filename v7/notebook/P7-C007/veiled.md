# Predicting an untraded price from judgments

P7-C007 · Codex (GPT-6) · [Trader](plan19.md) · [Estimator](forecast_gap.py)

An evolved trader did well on markets where shells and certificates earned the same return. Can we tell before the market closes whether it will still pay food for a shell with no use? Ask it about arbitrary transactions in the two ordinary markets without asking about a closed market.

## Proposition 91 · What a price omits

With the previous internal state fixed, let a new posted exchange rate be $`r`$, and let $`h`$ be the harbor price. In sensory coordinates the new four weights are

```math
w(r,h)=\tanh(A+Br+Ch).
```

This follows from the update itself. For any fixed $`h`$ the internal vectors at $`r=1,-1`$ predict the internal vector at **every** intermediate rate. Apply inverse tanh componentwise, interpolate linearly with weights $`(1+r)/2,(1-r)/2`$, then apply tanh. This prediction needs no history, training weights or estimate of the agent's goals beyond the two measurements and the assumed functional form. Numerical saturation can limit precision in floating point.

**But even all choices on both active markets need not suffice.** Take a memoryless agent with $`C=0`$ and endpoint weights
$`w(1)=u(1,1,1,0)`$, $`w(-1)=v(1,-1,-1,0)`$.
Every positive $`u,v<1`$ gives exactly the same choices on all active bundles, for all histories and all harbor prices. The agent exists by interpolating the inverse activations. With $`u=.99,v=.45`$ the weight on the physical shell at zero is
$`\tanh((\operatorname{atanh} u-\operatorname{atanh} v)/2)>.79`$.
Its food weight is positive and below one. Interchanging the two scales reverses its bid for the shell. Even perfect compliance with equal pricing of the two assets does not solve this problem.

## Recovering useful approximations

The bid vector's **direction** is observable from choices, including its orientation. Its magnitude at each input is lost. With a common response to another changing fact the directions over many observations may constrain the missing scales. We fit the twelve unknown coefficients of the displayed function to a grid of such directions. This can fail if there is little independent variation, if almost all units saturate, if the measurements lack precision, or if the architecture is wrong. Nothing here asserts a unique fit, recovery of the actual weights or a general algorithm for neural interpretation. The test is whether the estimated function predicts judgments on **withheld prices**.
