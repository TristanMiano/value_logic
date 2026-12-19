"""Paired Bellman and policy evaluation for batch experiments. See ferry.py for reference."""
from numba import njit
from ferry import N, DRAWS, np


@njit(cache=True)
def iterate(y,h,idx,score,optimal):
    rows = len(y)
    vals = y.copy()
    means = np.zeros(rows)
    for z in range(rows):
        val, pay, m, s = vals[z], y[z], idx[z], score[z]
        # policy encoded as two indices for equal mixture, including ties
        policy = np.empty_like(m)
        if not optimal:
            for i in range(N):
                for j in range(DRAWS):
                    a,b = m[i,j,0],m[i,j,1]
                    policy[i,j,0] = a if s[a]>=s[b] else b
                    policy[i,j,1] = b if s[b]>=s[a] else a
        nxt = np.empty_like(val)
        for it in range(300):
            for i in range(N):
                sm = 0.
                if optimal:
                    for j in range(DRAWS):
                        sm += max(val[m[i,j,0]],val[m[i,j,1]])
                else:
                    for j in range(DRAWS):
                        sm += (val[policy[i,j,0]]+val[policy[i,j,1]])*.5
                nxt[i] = pay[i]+(1-h)*sm/DRAWS
            avg, diff = nxt.mean(), 0.
            for i in range(N):
                diff = max(diff,abs(nxt[i]-avg-val[i]))
                val[i] = nxt[i]-avg
            if diff<1e-11:
                means[z] = avg
                break
        else:
            raise RuntimeError("mixing failed")
    return vals, means


def optimal(y,h,idx):
    return iterate(y.astype(float),h,idx,y,True)[0]


def value(v,y,h,idx):
    return iterate(y.astype(float),h,idx,v,False)[1]
