"""Alternative check of economic meaning of the contract panel."""
from itertools import combinations
from functools import lru_cache
import sys
import numpy as np
from panel import Panel
from lessons import path
from receipts import choose, one
from market import plain


def audit(src, name="lines", seed=101):
    p = Panel(name, seed)
    g = p.g
    prior_train, test = p.market, p.test

    @lru_cache(None)
    def prize(board):
        if g.spec.finished(board):
            return float(g.spec.outcome(board))
        moves = list(g.spec.moves(board))
        assert moves
        return sum(sum(prob*prize(t) for t,prob in outs)
                   for _,outs in moves)/len(moves)

    # Use a simple recursion over each actual move in both pools. Do not
    # reuse compiled opponent transitions or precomputed values.
    for j,s in enumerate(g.states):
        for a,outs in g.spec.moves(s):
            z = g.spec.side(s) * sum(prob * prize(t) for t,prob in outs)
            assert abs(p.pay[g.row[j,a],0]-z)<1e-10
    with np.load(path(src,name,"control",32,seed)) as z:
        for pool, part in ((prior_train,"m"),(test,"t")):
            br = p.predictions(1,512)
            total = np.zeros((2,6))
            for seat_ind,seat in enumerate((-1,1)):
                ids=pool[g.side[pool]==seat]
                for s in ids:
                    opts = list(combinations(range(g.offset[s],g.offset[s+1]),2))
                    for a,b in opts:
                        diff = (p.pay[a,1]-p.pay[b,1])/2
                        scores = np.r_[br[a,:4]-br[b,:4],p.q[a,:2]-p.q[b,:2]]
                        total[seat_ind] += diff*np.sign(scores.round(11))/len(opts)/len(ids)
            from_disk = np.r_[z[part+"_fit"][-1,1,:4],z[part+"_cmd"][1,:2]]
            np.testing.assert_allclose(total.mean(0), from_disk, atol=1e-8, rtol=1e-8)
        # Directly compare all choices with and without a price and authority.
        d={k:z[k][None] for k in z.files}
        for q in (0,.1,1):
            for role in ("A","L","LA"):
                a,t = [plain(d,role,q,pool) for pool in ("m","t")]
                for fee in (-.2,.02,.2):
                    k,paid,gain,regret=choose(a,t,fee)
                    for idx in np.ndindex(k.shape):
                        offered=np.arange(a.shape[-1])
                        net=a[idx]-fee*(offered>=3)
                        assert k[idx]==np.argmax(net)
                        assert paid[idx]==fee*int(k[idx]>=3)
                        s=t[idx]-fee*(offered>=3)
                        assert abs(s.max()-s[k[idx]]-regret[idx])<1e-12
                        assert abs(s[k[idx]]-s[a[idx][:3].argmax()]-gain[idx])<1e-12
                    b,v=one(a,t)
                    p0=choose(a,t,fee,[0,1,2,3])[0]
                    assert np.array_equal(p0==3, b>fee)
    print(name, seed, "all moves and sampled service valuations agree")


if __name__=="__main__":
    for name in ("lines","count"):
        audit(sys.argv[1],name)
