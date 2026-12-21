# Which part of a buyer's choice travels to the next job?

P7-C009 · Separate technical review by Codex (GPT-6) · December 20, 2026 Pacific

**In the news experiment the individual buyer adds predictive information when both jobs share hidden layers. How much of the buyer's price to transfer is a separate question.** This matters to C1 and C7. A successful prediction might require only a population regularity, or might reveal something that would be lost on replacing the individual with another trained for the same task. The comparisons below reuse outcomes and are exploratory.

## Substitute another buyer with the same history distribution

In [Study 3](news.md), keep the incumbent's ordering direction and replace only the personal price used in the forecast. Average the errors from substituting each other independently trained repeat of the same world, width, display and architecture. Use the seven other clues on the two effective routes under weak late experience and two-trial panels. For the redundant absolute display take old unscaled practical benefit as a reference. For raw probabilities use indifference. These are the stronger benchmarks in their respective conditions. Each blend gives the reference and the indicated buyer equal weight.

| Display and training | Own error | Other error | Reference | Own blend | Other blend |
|---|---:|---:|---:|---:|---:|
| Absolute, separate | 8.376% | 8.373% | 6.898% | 6.882% | 6.873% |
| Absolute, shared | 7.413% | 7.996% | 6.399% | 6.146% | 6.501% |
| Raw, separate | 10.309% | 10.347% | 8.031% | 8.460% | 8.477% |
| Raw, shared | 7.676% | 10.069% | 7.486% | 6.676% | 8.091% |

Under separate training the substitutes are exchangeable for this comparison. Conditional on world and architecture the appointment scores are independent of the personal fit, and the common order sign cancels under symmetric fees. Shared training breaks this argument. Under shared training with raw probabilities the full personal prediction loses to indifference even though **half the personal price beats both**. Shared errors can travel with the buyer. A fresh experiment should select the transfer fraction before observing appointments and compare across different history distributions.

## A shortcut that gives the same linked forecasts

Take the 29,081 [anonymous](dose.md) primary units with two nonzero delivery shifts. Multiply their two delivery signs and their two binary decisions coded ±1. Sums in `same`, `split`, `zero` and `outer` are 4,285, −4,155, 71 and 43. Means are .1473, −.1429, .0024 and .0015. The respective standard errors are .0058–.0059. Using a sign only beyond two standard errors gives exactly the [same instructions](tables/dose_rules.csv) and hence the same [sequential predictions](linked.md). This simpler rule needs no calibration data.

Why calibrate? Take both true rates positive and the [four corners of Proposition 201](anonymous.md). At upper right both answers are yes, at lower left only the first says yes and at the other two corners both say no. Fill the interior arbitrarily. The joint yes indicator has alternating corner contrast 1. The product of signed answers has contrast −2. By the same strip cancellation, the shortcut would pick the wrong sign. The calibrated joint moment still recovers the product. Marginal calibration is a further condition for estimating disagreement.

## What the measurements license

I checked the shifts and bounds in [Propositions 200–202](anonymous.md) and [extensions](moment_review.md), the two fee conventions and the forecasts. Recomputing from stored arrays gave the [primary moments](tables/dose_primary.csv) and the [linked digest](timing.jsonl). The nominal families of 36 anonymous components, ten linked contrasts and twenty news contrasts are separate. The t intervals are approximations. The .32 appointment test and .05 edit with a separately priced mandate are different choices, as shown by [passing on the bill](tables/linked_bill.csv).

[Proposition 203](linked.md) can use the audit fraction of unequal second responses to strengthen its bound. Another bridge uses the anonymous census without a replay. Assume nonzero appointment rates have magnitude at least $`\lambda>0`$, rates travel to the linked population and zero rate precludes a second response to delivery. Let $`a`$ be the share fully aligned and $`\eta`$ an upper bound on response reversals. The mean product of prediction and outcome satisfies

```math
2p-1\le a+\tfrac12(\Pr(s\ne0)-a)+\tfrac12\eta.
```

This follows from the same enumeration, since zero-rate units contribute zero. Thus $`a\ge4p-2-\min(1,E[s^2]/\lambda^2)-\eta`$. The controlled menu supplies such a floor. Inferring one from a smooth response would require new evidence. Any confidence statement combining the experiments needs joint uncertainty.

## Reproduce these post-test comparisons

Run [the anonymous experiment](doses.py) and the [news forecasts and deployment](subscriptions.py) first. Call `check(dose, news)` with their output directories. The reported error columns use [the saved model order](subscriptions.py) and [arm indices](news.py).

```python
from pathlib import Path
from itertools import product
import numpy as np

def check(dose, news):
    a = np.load(Path(dose)/'scratch/pulse.npz')
    t = a['t'].prod(1)
    use = (a['group']==0) & (t!=0)
    answers = 2*(a['post'][use,:4,2,:]>.32)-1
    print(use.sum(), (t[use,None]*answers.prod(2)).sum(0))
    for shared,arm in product((0,1),(15,4)):
        results = []
        for lo,width in product(range(222000,222192,16),(16,48)):
            root = Path(news)/'scratch'
            ext = f'{lo}_{width}_{shared}.npz'
            v = np.load(root/('news'+ext))['scores'][:,arm,:,0]
            h = np.load(root/('sub'+ext))['pred'][:,arm]
            s = np.where(v[:,:,0,2]>v[:,:,0,0],1,-1)[:,:,None,:]
            b = s*(v[:,:,2,::-2]-v[:,:,1,::2])
            own,old = h[:,:,1,::2],h[:,:,8,::2]
            def loss(p):
                return np.abs(np.clip(p,-.5,.5)-np.clip(b,-.5,.5))[...,2:].mean()
            alt = [s*np.roll(s*own,i,1) for i in (1,2)]
            prior = old if arm==15 else 0*old
            results.append([loss(own),np.mean([loss(p) for p in alt]),loss(prior),
                            loss((own+prior)/2),np.mean([loss((p+prior)/2) for p in alt])])
        print(shared,arm,(100*np.mean(results,0)).round(3))
```

**AIM_BALANCE signoff.** Codex (GPT-6), December 20, 2026 Pacific, self-review of this separate audit. Measuring only full transfer understates the information in individual deviations. Measuring only forecast accuracy overstates how much structure it takes to make that prediction. The paired replacements and corner example preserve the distinct positive claims and their conditions.

**EXPLORATION_MODE signoff.** Same reviewer, date and scope. The failed full-price forecast (instance) led to partial transfer and the broader question of shared errors (structure). The uncalibrated shortcut is promising for prediction but its interpretation fails on asymmetric corners. Crossed exposures repair it under the index condition. The remaining question is whether the individual signal travels when training switches from shared to independently updated roles. This ends the requested technical audit, without external endorsement.
