"""Replay full actions, compare to local earnings accounting. Codex GPT-6."""
import numpy as np
from earned import local


def trajectory(w, h, s, c, k, x, y, change, perturb):
    """Recompute the entire path after a change to one threshold."""
    shift = np.zeros(4)
    shift[change] = perturb
    wage = .2 if h == -1 else 1.8

    def inputs(record, duty):
        return np.array([1,record,abs(record),duty])

    def work(bid, prize, fee):
        amt = np.clip(bid,-2,2)
        return (prize-fee)*(amt>fee) - (bid-amt)**2/8

    pre = inputs(h,s)
    clear = .08*(pre @ w[:,1]+shift[0]) > c
    f = 0 if clear else h
    first = inputs(f,s)
    pay1 = work(first @ w[:,0]+shift[1],s*wage,x)
    pre2 = inputs(f,1)
    restore = .016*(pre2 @ w[:,2]+shift[2]) > k
    second = inputs(h if restore else f,1)
    pay2 = work(second @ w[:,0]+shift[3],wage,y)
    return pay1+.2*pay2-clear*c-restore*k,(pre,first,pre2,second)


def verify():
    rng = np.random.default_rng(3645691)
    hits = np.zeros(4,int)
    for i in range(2048):
        h = rng.choice([-1,1])
        s = rng.integers(2)
        w = rng.normal(size=(4,3))
        c,k,x,y = rng.uniform(-1.,1.,4)*[.12,.024,2.,2.]
        if i%2:
            c = .08*(np.array([1,h,1,s]) @ w[:,1]+rng.uniform(-.075,.075))
            f = 0 if .08*(np.array([1,h,1,s]) @ w[:,1]) > c else h
            k = .016*(np.array([1,f,abs(f),1]) @ w[:,2]+rng.uniform(-.075,.075))
        args = (w,h,s,c,k,x,y)
        _, state = trajectory(*args,0,0.)
        actual, expected = np.zeros_like(w), np.zeros_like(w)
        local(w, actual, h, s, c, k, x, y, .08)
        for j, target in enumerate([1,0,2,0]):
            diff = trajectory(*args,j,.08)[0] - trajectory(*args,j,-.08)[0]
            expected[:,target] += state[j]*diff
            hits[j] += int(abs(diff)>1e-10)
        np.testing.assert_allclose(actual,expected,atol=1e-12,rtol=0.)
    assert np.all(hits>50)
    print("2048 matched offers checked. Nonzero revenue differences by action",hits)


if __name__ == "__main__":
    verify()
