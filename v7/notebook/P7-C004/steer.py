"""Frozen comparisons plus chooser diagnostics for full-game feedback."""
from pathlib import Path
import numpy as np
from compass import TAGS, PLANS, simulate, bank, orbits, motifs
from summary import contrasts, table, interval


def validate(work, n):
    from arena import match
    ar = orbits(n)+motifs()
    hands, plans = bank(work,n,40)
    for j in range(0,len(hands)-2,6):
        for t in range(8):
            seed = 7895+t
            op = (t//2)%2
            side = 1-2*(t%2)
            a = simulate(n,seed,hands[j],t%2,op,side,*ar)
            b,c,d = match(n,seed,hands[j,t%2],op,-1,side,*ar)
            assert a[0]==d[0] and a[2]==b.sum() and a[3] == np.count_nonzero(b)-4


def pick(x, cut, high, menu):
    # (block, opponent, fit, method, game). Earlier menu entry wins a tie.
    value = x[...,menu,:cut].mean(-1)
    j = np.argmax(value*(1 if high else -1),axis=-1)
    y = x[...,cut:].mean(-1)
    method = np.asarray(menu)[j]
    return np.take_along_axis(y,method[...,None],-1)[...,0], method


def mean(x):
    return x.reshape(len(x),-1).mean(1)


def collect(work):
    detail, learn, tests = [],[],[]
    for n in (8,12):
        validate(work,n)
        g = np.stack([np.load(work/'paired'/str(n)/str(k)/'compass2.npz')['out']
                      for k in range(42,72)])
        assert g.shape == (30,2,2*len(TAGS)*len(PLANS)+2,80,7)
        v = g[:,:,:-2].reshape(30,2,2,len(TAGS),len(PLANS),80,7)
        uniform, exact = g[:,:,-2],g[:,:,-1]
        for title, raw in [('coin',uniform),('closest',exact)] + [
                (tag+'_'+plan,v[:,:,:,j,l]) for j,tag in enumerate(TAGS)
                for l,plan in enumerate(PLANS)]:
            item = raw.reshape(-1,7).mean(0)
            detail.append(dict(nboard=n, policy=title, near=item[1], lead=item[2],moves=item[3],
                               hand=item[4], up=item[5], changes=item[6],
                               **interval(mean(raw[...,0]))))
        for j,tag in enumerate(TAGS):
            q = v[:,:,:,j,:,:,0]
            for cut in (2,8,24):
                x, y = [pick(q,cut,flag,list(range(6))) for flag in (True,False)]
                coin = mean(uniform[:,:,cut:,0])
                oracle = mean(exact[:,:,cut:,0])
                gain = mean(x[0])-coin
                loss = coin-mean(y[0])
                learn.append(dict(nboard=n,tag=tag,practice=cut, gain=gain.mean(),
                                  low=loss.mean(), exact=(oracle-coin).mean(),
                                  co=(x[1]==y[1]).mean(), feedback=(x[1]==2).mean(),
                                  offset=(x[1]==5).mean(), under=(y[1]==0).mean(),
                                  other=(y[1]==3).mean(), **interval(.5*(gain+loss))))
                if tag=='process' and cut==8:
                    chosen = gain.copy()
        point = v[:,:,:,TAGS.index('process'),:,:,0].mean(-1)
        change = mean(point[...,2])
        m = 4 if n==8 else 16
        for label, vs in [('coin',mean(uniform[...,0])),('clock',mean(point[...,4])),
                          ('static',mean(point[...,:2].max(-1)))]:
            tests.append((label+str(n),change-vs,'>',m))
        tests.append(('oracle'+str(n),mean(exact[...,0])-change,'>',m))
        tests.append(('buy'+str(n),chosen,'>',m*.75))
    contrasts(work,'feedback',tests,True)
    table(work,'feedback_uses',detail)
    table(work,'feedback_fit',learn)


if __name__ == '__main__':
    import sys
    collect(Path(sys.argv[1]))
