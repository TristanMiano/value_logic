"""Pay for one reusable pilot across two orders; leave the entire material out."""
from itertools import combinations

import numpy as np

from lamp_transfer import normalize
from spectral_data import cie_table, paired_lamps

PAIRS = np.array(list(combinations(range(11),2)))
WIDTH = .025
FEES = (.002, .01, .03)


def bins(values):
    return np.floor(values / WIDTH).astype(int)


def pick_loss(means, truth):
    predicted = means[PAIRS]
    picks = np.isclose(predicted, predicted.max(axis=1,keepdims=True),rtol=0,atol=1e-12)
    actual = truth[PAIRS]
    return actual.max(axis=1) - (actual*picks).sum(axis=1)/picks.sum(axis=1)


def reports(values, kind):
    if kind == "one":
        return [bins(values[...,j])[...,None] for j in range(values.shape[-1])]
    output = []
    for a,b in PAIRS:
        if kind == "both":
            z = bins(values[...,[a,b]])
        elif kind == "band difference":
            z = (bins(values[...,a])-bins(values[...,b]))[...,None]
        elif kind == "analog contrast":
            z = bins(values[...,a]-values[...,b])[...,None]
        else:
            raise ValueError(kind)
        output.append(z)
    return output


def plan(hypotheses, truth, kind="one"):
    """Preposterior values from the old library, scores from the withheld material."""
    pooled = hypotheses.mean(axis=0)
    base_value = pooled[PAIRS].max(axis=1)
    base_loss = pick_loss(pooled,truth)
    gain, observed_loss = [], []
    for readings, observed in zip(reports(hypotheses,kind),reports(truth,kind)):
        _, inverse, counts = np.unique(readings,axis=0,return_inverse=True,return_counts=True)
        average = np.stack([hypotheses[inverse==i].mean(axis=0) for i in range(len(counts))])
        prospective = (counts/len(readings)) @ average[:,PAIRS].max(axis=2)
        gain.append(np.maximum(prospective-base_value,0))
        # A genuinely new material can return a report absent from the library.
        # Use the nearest occupied report band, weighting tied hypotheses equally.
        distance = abs(readings-observed).sum(axis=1)
        predicted = hypotheses[distance==min(distance)].mean(axis=0)
        observed_loss.append(pick_loss(predicted,truth))
    return np.array(gain),base_loss,np.array(observed_loss)


def evaluate(g, base, after, fee):
    """First pair is known; the second is independent uniform on the same 55 pairs."""
    price = np.broadcast_to(np.asarray(fee), (len(g),))
    one = np.argmax(g-price[:,None],axis=0)
    ind = np.arange(len(base))
    best = g[one,ind]-price[one]
    late_buy = best>1e-12
    late_loss = np.where(late_buy,after[one,ind]+price[one],base).mean()
    late_model = np.maximum(best,0).mean()
    combined = g + g.mean(axis=1)[:,None]-price[:,None]
    early = np.argmax(combined,axis=0)
    def costs(choice, buy, late=True):
        backup = late_loss if late else base.mean()
        yes = after[choice,ind]+after.mean(axis=1)[choice]+price[choice]
        no = base + backup
        return np.array([np.where(buy,yes,no).mean(),buy.mean(),
                         (1-buy.mean())*late_buy.mean() if late else 0.])
    fixed_value = 2*g.mean(axis=1)-price
    fixed = np.repeat(np.argmax(fixed_value),len(base))
    return {
        "no pilot": np.array([2*base.mean(),0.,0.]),
        "later only": costs(fixed,np.zeros(len(base),bool)),
        "two private buyers": costs(one,late_buy),
        "joint buyer": costs(early,combined[early,ind]>late_model+1e-12),
        "before either order": costs(fixed,np.repeat(fixed_value.max()>1e-12,len(base)),late=False),
    }


def profiles(training, target, eye, kind):
    result = []
    for x, emission in training:
        receipts = emission@eye
        if kind == "spectrum":
            denom = (x**2).sum(axis=0)
            slope = np.divide((x*emission).sum(axis=0),denom,out=np.zeros_like(denom),where=denom>0)
            result.append(target@(eye*slope))
        elif kind == "nearest":
            which = np.argmin(np.linalg.norm(target[:,None,:]-x,axis=2),axis=1)
            result.append(receipts[which])
        elif kind == "lamp index":
            result.append(receipts)
        else:
            raise ValueError(kind)
    return np.array(result)


def main():
    eye = cie_table("CIE_xyz_1931_2deg.csv",np.arange(380,781,4))[:,1]
    records = [normalize(group[0],eye) for group in paired_lamps()]
    for kind in ("spectrum","nearest","lamp index"):
        scored = {f:[] for f in FEES}
        for j,(x,em) in enumerate(records):
            hist = profiles(records[:j]+records[j+1:],x,eye,kind)
            g,b,a = plan(hist,em@eye)
            for fee in FEES:
                scored[fee].append(evaluate(g,b,a,fee))
        print(kind, "fee; policy net two-order loss / early paid / late paid, per episode")
        for fee, rows in scored.items():
            for policy in rows[0]:
                vals = np.stack([r[policy] for r in rows])
                print(f"{fee:.3f} {policy:19s} " + " ".join(f"{v:.6f}" for v in vals.mean(axis=0)))
            direct = [r["joint buyer"][0]-r["two private buyers"][0] for r in rows]
            print("material counts joint better / tied / worse than private",
                  sum(s < -1e-12 for s in direct),sum(abs(s)<=1e-12 for s in direct),
                  sum(s > 1e-12 for s in direct))


if __name__ == "__main__":
    main()
