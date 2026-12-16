"""Exploratory numerical assessment beyond the finite offer menu.
P7-C003 · Codex (GPT-6)."""
from pathlib import Path
import numpy as np
import sys
from habitat import Panel,PAIRS,prices,SCALE,PRICE
from measure import table


def try_site(p,x,g,seed):
    norm=lambda y:np.sqrt(p.dist(y,0.))
    shift=lambda u:.8*u+.2*g
    for k in range(168):
        y=p.nearest(shift(x))
        if norm(y-x).max()<2.e-11:
            break
        x=y
    results=[]
    for i in range(2):
        z,r=x[i],g[i]
        t=.8*z+.2*r
        score=lambda a:p.dist(a,t)
        # Compare all positive linear-span candidates. Using all supports
        # may make the diagnostic conservative around smaller faces.
        active=(p.c@t).min(1)>-1.e-9
        v=np.vstack([p.p[active]@t,np.zeros(8)])
        epsilon=norm(z-t)
        best=np.sqrt(score(v).min())
        same=abs(v-z).max(1)<1.e-7
        assert abs(epsilon-best)<1.e-6 and same.any()
        far=np.sqrt(score(v[~same]).min())
        err=norm(z-r)
        if err<1.e-5:
            continue
        # Implementable replies along the line, plus sale-by-sale
        # arbitrary controls in an enlarged class. Purely exploratory.
        rng=np.random.default_rng([317128,seed,i])
        delta=rng.normal(size=(320,8))/np.sqrt(p.law)
        delta/=norm(delta)[:,None]
        alt=(t+epsilon*rng.uniform(.0,1.,(len(delta),1))*delta).clip(0.,9.)
        line=z+np.arange(81)[:,None]*.005*(r-z)
        all_choices=np.vstack([line,alt])
        q=.8*all_choices+.2*r
        after=p.nearest(q)
        gain=SCALE*(2*epsilon**2-score(all_choices)-score(after))
        ix=gain.argmax()
        attractive=gain>1.e-11
        # Follow the best continuous-line grid and all proposals at least
        # as good as waiting, with subsequent ordinary reviews.
        a=after[attractive]
        assert attractive.sum()>0
        for _ in range(36):
            a=p.nearest(.8*a+.2*r)
        moved=norm(a-z)
        switched=norm(a-r)<.01*err
        e_ratio=far/epsilon
        cheap=e_ratio>1.+.64/np.sqrt(1.64)
        paid=e_ratio>np.sqrt(2.) and far>epsilon+.8*np.sqrt(max(0.,epsilon**2-PRICE/SCALE))
        shifted=switched.any()
        if cheap:
            assert not shifted
        if paid:
            assert not (switched&(gain[attractive]>PRICE+1.e-10)).any()
        results.append(dict(steps=k,station=abs(epsilon-best),order=(z[6]-z[7])*(r[6]-r[7])<0,
              ratio=e_ratio,free=cheap,paid=paid,fee=epsilon**2*SCALE,
              line=gain[:len(line)].max(),random=gain[len(line):].max(),best=gain[ix],
              full=gain[40],repeat=bool(gain[ix]>PRICE),
              allowed=attractive.sum(),possible=shifted,
              paid_possible=(switched&(gain[attractive]>PRICE)).any()))
    return results


def group_data(work,group):
    rows=[]
    with np.load(work/f'habitat_{group}.npz') as f:
        u,base,site,w,traffic=(f[k] for k in ('u','base','site','w','traffic'))
    for j in range(PAIRS):
        sl=slice(j*2,j*2+2)
        first=prices(w[sl]/3,base[j],site[j])
        charter=prices(u[sl]/3,base[j],site[j])
        p=Panel(base[j],site[j],traffic[j],.95)
        rows.extend(try_site(p,first,charter,1000*group+j))
    fields='steps station order ratio free paid fee line random best full repeat allowed possible paid_possible'.split()
    np.savez(work/f'isolate_{group}.npz',**{k:np.array([row[k] for row in rows]) for k in fields})
    print(group,len(rows),flush=True)


def summary(work):
    rows=[]
    for group in (5,6,3,4):
        with np.load(work/f'isolate_{group}.npz') as f:
            if len(f['steps']):
                r=dict(group=group,n=len(f['steps']),steps=f['steps'].max(),station=f['station'].max())
                r.update({k:x.mean() for k,x in f.items() if k not in r})
                rows.append(r)
    table(work,'insulate',rows)


if __name__=='__main__':
    w=Path(sys.argv[1])
    if sys.argv[2:]:
        for g in sys.argv[2:]:
            group_data(w,int(g))
    else:
        summary(w)
