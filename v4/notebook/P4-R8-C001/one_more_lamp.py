"""Price an extra time sample on the same running machine after an indistinguishable course."""

import numpy as np

from reset_bench import CODE, LEFT, RIGHT, source_tables
from reset_customers import Workshop, outside_lamps, table_ids
from rule_accounts import ETA


def rotations(c):
    """Rotate the three outside arguments; this translates all updates on the nine-ring."""
    table = np.arange(8, dtype=int)
    rotate = ((table << 1) & 7) | (table >> 2)
    return [tuple(np.array(c)[j].tolist()) for j in (table,rotate,rotate[rotate])]


def field(tables,codes,steps):
    y = outside_lamps(RIGHT,9,steps)
    return np.stack([ETA+(1-2*ETA)*y[table_ids(tables[:,c])] for c in codes])


def future_metric(work,codes):
    q = np.stack([work.chance(c,1)[1] for c in codes])
    # All future users already have the signed board and do not select on its contents.
    q -= q.mean(axis=0)
    v = (q*np.sqrt(work.mass[None,:,:,None]/(q.shape[1]*q.shape[3]))).reshape(len(codes),-1)
    return v @ v.T/2


def value(chance, metric):
    """A fair prior over three old-compatible accounts and one binary extra purchase."""
    a = chance.mean(axis=0)
    change = (chance-a)/len(chance)
    num = np.einsum("i...,ij,j...->...",change,metric,change,optimize=True)
    return np.maximum(num,0)/(a*(1-a))


def main():
    t = source_tables("full")
    w = Workshop(LEFT,RIGHT,t,np.full(256,1/256))
    cs = rotations(CODE)
    print("three inherited charts",cs)
    y3 = field(t,cs,3)
    assert np.array_equal(y3[0],y3[1]) and np.array_equal(y3[1],y3[2])
    G = future_metric(w,cs)
    print("per-job value of identifying the true account for eleven-cell users",np.trace(G)/3)
    choices = [1,2,3,4,6]
    hmass = w.mass[:,:,None]/(w.mass.shape[0]*y3.shape[2])
    for step in choices:
        ys = field(t,cs,step)
        # Broadcasting yields account, old starting level, observed board, outside starting level.
        p = np.stack([w.weights @ yy for yy in ys])
        d = value(p,G)
        py = w.weights @ y3[0]
        # The two sensors have independent errors conditional on the same rule.
        # For the same time this is a second noisy read of the same latent lamp.
        joint_ones = np.stack([w.weights @ (y3[0]*yy) for yy in ys])
        yes = value(joint_ones/py,G)
        no = value((p-joint_ones)/(1-py),G)
        both = py*yes+(1-py)*no
        assert np.min(both-d)>-1e-12
        mean = lambda vals: float(np.sum(hmass*vals))
        print("extra time, mean per-user gain before/after knowing third light",
              step,mean(d),mean(both))
        if step==4:
            for n in (1,10,100,1000):
                cost=.005
                with_old = py*np.maximum(n*yes-cost,0)+(1-py)*np.maximum(n*no-cost,0)
                freq = py*(n*yes>cost)+(1-py)*(n*no>cost)
                print(".005 fee; clients, purchase rate, net value per opportunity before/after third",
                      n, mean(freq),mean(np.maximum(n*d-cost,0)),mean(with_old))
            ix=np.unravel_index(np.argmax((both-d)*hmass),both.shape)
            print("concrete old start index, board, outside index; third chance, fourth-value by outcome",
                  ix, py[ix], d[ix], yes[ix], no[ix])


if __name__ == "__main__":
    main()
