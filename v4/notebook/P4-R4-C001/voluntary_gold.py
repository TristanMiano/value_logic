"""A judge can pay for one of six gold verdicts, for local or shared use."""
import numpy as np

from bird_challenges import sample
from choosing_gold import correct_mass, current_scores, majority, posterior, predictions


def surplus(gain, price):
    """Expected positive surplus over the next, independently drawn price."""
    lo, hi = price
    if lo == hi:
        return np.maximum(0.,gain-lo)
    cut = np.clip(gain-lo,0.,hi-lo)
    return ((gain-lo)*cut-cut**2/2.)/(hi-lo)


def office_value(weights, cases, price):
    base = correct_mass(predictions(weights,cases)).sum(axis=1)
    raw = current_scores(weights,cases,cases,True).max(axis=1)-base
    return base+surplus(raw,price)


def propose(weights, block, future, method, price, random_col):
    rows = np.arange(len(weights))
    p = predictions(weights,block)
    if method in ("local","discard","compulsory","random"):
        gross = np.minimum(p,1.-p)
        col = random_col if method=="random" else np.round(gross,12).argmax(axis=1)
        return col,gross[rows,col]
    base = correct_mass(p).sum(axis=1)
    gross = current_scores(weights,block,block,True) - base[:,None]
    if method=="two offices" and future is not None:
        next_base = office_value(weights,future,price)
        for k in range(block.shape[1]):
            extra = np.zeros(len(weights))
            for y in (False,True):
                chance = p[:,k] if y else 1.-p[:,k]
                after = posterior(weights,block[:,k],np.full(len(weights),y))
                extra += chance*office_value(after,future,price)
            gross[:,k] += extra-next_base
    col=np.round(gross,12).argmax(axis=1)
    return col,gross[rows,col]


def run(votes, truth, orders, random_col, draws, price, method, eta=.15):
    rows = np.arange(len(orders))
    weights = np.full((len(rows),votes.shape[1]),1./votes.shape[1])
    like = eta+(1.-2.*eta)*votes
    panel = majority(votes.mean(axis=1))
    read = np.zeros((len(rows),orders.shape[1],7))
    direct = np.zeros_like(weights, dtype=int)
    for t in range(orders.shape[1]):
        ids = orders[:,t]
        block = like[ids]
        future = like[orders[:,t+1]] if t+1<orders.shape[1] else None
        col,threshold = propose(weights,block,future,method,price,random_col[:,t])
        charge = price[0]+(price[1]-price[0])*draws[:,t]
        buy = np.ones(len(rows),dtype=bool) if method=="compulsory" else threshold>charge+1e-12
        checked = ids[rows,col]
        # Only the purchased outcomes may affect decisions or future weights.
        updated = posterior(weights,block[rows,col],truth[checked])
        obtained = np.where(buy[:, None],updated,weights)
        before = (majority(predictions(weights,block))==truth[ids]).sum(axis=1)
        decisions = majority(predictions(obtained,block))
        decisions[rows[buy],col[buy]] = truth[checked[buy]]
        correct = (decisions==truth[ids]).sum(axis=1)
        # Freeze this exact choice and purchase. A memoryless recipient can still
        # use the gold within the current block, but ignores the prior itinerary.
        uniform = np.full_like(weights,1./weights.shape[1])
        local_only = posterior(uniform,block[rows,col],truth[checked])
        yoked_weights = np.where(buy[:,None],local_only,uniform)
        yoked = majority(predictions(yoked_weights,block))
        yoked[rows[buy],col[buy]] = truth[checked[buy]]
        yoked_correct = (yoked==truth[ids]).sum(axis=1)
        read[:,t] = np.column_stack((correct,buy,buy*charge,correct-buy*charge,
                                     buy*(panel[checked]!=truth[checked]),before,yoked_correct))
        if method!="discard":
            weights = obtained
            direct += buy[:,None]*(votes[checked]==truth[checked,None])
        log_w = direct*np.log((1.-eta)/eta)
        raw = np.exp(log_w-log_w.max(axis=1,keepdims=True))
        assert np.allclose(weights,raw/raw.sum(axis=1,keepdims=True))
    return read


def main():
    votes,gold=sample()
    gold=gold.astype(bool)
    rng=np.random.default_rng(52019)
    orders=np.array([rng.permutation(len(gold)) for _ in range(400)]).reshape(-1,18,6)
    random_col=rng.integers(0,6,size=orders.shape[:2])
    draws=rng.random(orders.shape[:2])
    for price in ((.20,.20),(.35,.35),(.50,.50),(.15,.55)):
        for method in ("discard","random","local","compulsory","office","two offices"):
            trace=run(votes,gold,orders,random_col,draws,price,method)
            total=trace.sum(axis=1)
            print(price,method,"per docket: correct, purchases, expenses, net, checked majority errors, prior correct, yoked no-history correct",
                  np.round(total.mean(axis=0),4))
            if method=="local":
                local=total
            if method=="two offices":
                paired=total-local
                print("two offices minus local, mean and order percentiles of net",
                      np.round(paired.mean(axis=0),4),np.quantile(paired[:,3],[.05,.95]))
    # Direct and posterior success-count representations are compared on every handoff.


if __name__=="__main__":
    main()
