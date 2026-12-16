"""Path audit via independent least squares and direct action payoff."""
from pathlib import Path
import sys
import numpy as np
import course7 as courses
import erase7 as shocks
from course_choice import ALL,RATE,COUNT,REVERSE


def fit1(g,read,z,y):
    mu=z[read].mean(0)
    scale=np.maximum(.01,z[read].std(0))
    x=np.column_stack(((z-mu)/scale,np.ones(len(z))))
    penalty=np.eye(x.shape[1])*.1
    penalty[-1,-1]=0.
    f=np.empty_like(y)
    for act in range(g.na):
        ids=read[g.legal[read,act]]
        states=np.where(g.legal[:,act])[0]
        pick=g.row[states,act]
        if not len(ids):
            allowed=g.row[read]
            f[pick]=y[allowed[allowed>=0]].mean(0)
            continue
        w=1/g.num[ids]
        w=np.sqrt(w/w.sum())
        beta=np.linalg.lstsq(np.vstack([x[ids]*w[:,None],penalty]),
                np.r_[y[g.row[ids,act]]*w,np.zeros(len(penalty))],rcond=None)[0]
        f[pick]=x[states]@beta
    return f


def update(g,read,views,k,y,prior):
    if k==0:return prior.copy()
    def step(j):return fit1(g,read,views[j],y-prior)
    change=(step(3)+step(4))/2 if k==7 else step(k)
    return prior+.75*change


def gain(y,score,pool):
    i,j,p=pool
    margin=(score[i]-score[j]).round(10)
    base=.5*(y[i]+y[j])
    act=np.where(margin>0,y[i],np.where(margin<0,y[j],base))
    return p@(act-base)


def check(work):
    done=0
    for a,actions in enumerate(ALL):
        history=[k for k in actions if k>=3]
        amount=.005*sum(1+(int(k)==7) for k in history)
        amount+=.002*sum(int(k!=l) for k,l in zip(history,history[1:]))
        assert abs(amount-RATE[a].sum())<1.e-10
        assert (actions[::-1]==ALL[REVERSE[a]]).all()
    for name in ("count","lines","delivery","bids"):
        g,y,h,pools,read=courses.panel(name,6601)
        with np.load(courses.path(work,name,6601)) as f:s=f["scores"]
        for a in (0,11,42,193,218,354,357,493):
            for j in (0,3,4,7):
                score=np.zeros(len(y))
                for stage,(k,n) in enumerate(zip(ALL[a],courses.SIZES[int(name in ("delivery","bids"))])):
                    score=update(g,read[:n],[None]+h,k,y[:,j],score)
                    for i,p in enumerate(pools):
                        np.testing.assert_allclose(gain(y[:,j],score,p),s[stage,i,a,j],atol=1.e-9)
                        done+=1
    for name in ("count","lines"):
        g,y,read,h,pools=shocks.fit_panel(name,6801,32)
        with np.load(shocks.namefile(work,name,6801,32)) as f:s=f["returns"]
        for j in (0,1):
            for start in (5,6,8):
                first=update(g,read[:32],h,start,y[:,j],np.zeros(len(y)))
                for a,b in [(6,5),(8,5),(7,0),(2,1),(5,6)]:
                    for ix,frac in enumerate((0,.25,.5,.75,1)):
                        score=first*frac
                        for t,k in enumerate((a,b)):
                            score=update(g,read[:(128,512)[t]],h,k,y[:,j],score)
                            for z,p in enumerate(pools):
                                test=s[t,z,ix,shocks.INITIAL.index(start),9*a+b,j]
                                np.testing.assert_allclose(gain(y[:,j],score,p),test,atol=1.e-9)
                                done+=1
    print("Verified",done,"payoffs and all",len(ALL),"fees")


if __name__=="__main__":
    check(Path(sys.argv[1]))
