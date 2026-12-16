"""Stationary outcomes by exact birth/death balance, not by treating slots as replications."""
from pathlib import Path
import sys
import numpy as np
from scipy.special import expit
from succession_fit import path, KEYS, WIDTHS, N
from school import save

MU = .02
SLOTS = 32
LEVELS = (0,1,2,3,4,8)  # zero marks no access to an instruction


def transition(x,y,size=SLOTS,mu=MU,*,kind="copy",strength=1.):
    # Inputs: x,y arrays with school on the first axis and possibly a column per share.
    # x = adoption probability of X when offered to Y. y is reverse.
    q = np.arange(size+1)[None,:]/size
    if kind=="birth":
        odds = np.zeros_like(q)
        odds[:,0],odds[:,-1] = -np.inf,np.inf
        odds[:,1:-1] = np.log(q[:,1:-1]/(1-q[:,1:-1]))
        chance = expit(odds+strength*x)
        up,down = (1-q)*chance,q*(1-chance)
    else:
        up,down = q*(1-q)*x,q*(1-q)*y
    return ((1-mu)*up+mu*(1-q)/2,
            (1-mu)*down+mu*q/2)


def stationary(up,down):
    assert np.all(up+down<=1+1.e-12) and np.all(up[:,0]>0)
    logs = np.log(up[:,:-1])-np.log(down[:,1:])
    a = np.c_[np.zeros(len(up)),np.cumsum(logs,1)]
    b = np.exp(a-a.max(1,keepdims=True))
    p = b/b.sum(1,keepdims=True)
    assert np.max(abs(p[:,:-1]*up[:,:-1]-p[:,1:]*down[:,1:]))<1e-10
    return p


def law(x,y,size=SLOTS,mu=MU,*,kind="copy",strength=1.):
    up,down = transition(x,y,size,mu,kind=kind,strength=strength)
    p = stationary(up,down)
    grid = np.arange(size+1)/size
    return dict(share=p@grid,extreme=p[:,0]+p[:,-1],
                majority=p@(grid>.5).astype(float),change=np.sum(p*(up+down),1),
                heterogeneity=p@(2*grid*(1-grid)))


def chain(x,y,mu=MU):
    # The retiring incumbent sponsors, a 50:50 draw supplies its default replacement.
    ab = (mu+(1-mu)*(1-x))/2
    ba = (mu+(1-mu)*(1-y))/2
    return ba/(ab+ba),2*ab*ba/(ab+ba)


def loss(x,z):
    return .5*np.mean((x-z)**2,-1)


def imitation(x,y,r):
    # Length of price interval on which X beats Y.
    d = np.where(x>=y,np.clip(r-y,0.,x-y),np.clip(y-r,0.,y-x))
    return d.mean(1)


def group(study,role):
    x,z = study["fit"],study["program"]
    if role=="across":
        return x[:,0],x[:,1],z[:,0],z[:,1],None
    j = {"mid":0,"quiet":1}[role]
    return (x[:,j],np.broadcast_to(study["base"][j],x[:,j].shape),
            z[:,j],np.broadcast_to(study["plain"][j],z[:,j].shape),
            np.broadcast_to(study["y"][j],x[:,j].shape))


def family(x,y,r,k,size=SLOTS,mu=MU):
    # Common physical task for reproduction and payoff-based imitation.
    g = loss(y,r)-loss(x,r)
    assert not np.any(g==0)
    win,lose = imitation(x,y,r),imitation(y,x,r)
    assert np.allclose(win+lose,abs(x-y).mean(1))
    more = dict(gain=g,gain_positive=(g>0).astype(float),
                gain_units=g/k,win=win,lose=lose,reweighted=win-lose)
    for name,size_effect in (("reproduce",1),("weak",.1),("strong",10)):
        pop = law((g/k)[:,None],None,size,mu,kind="birth",strength=size_effect)
        more[name] = pop["share"]
    more["imitate"] = law(win[:,None],lose[:,None],size,mu)["share"]
    more["neutral"] = law(np.ones_like(win[:,None]),np.ones_like(lose[:,None]),
                          size,mu)["share"]
    assert np.allclose(more["neutral"],.5)
    return more


def rules(x,y,m,n,r,levels=LEVELS,size=SLOTS,mu=MU,fee=.02):
    k = loss(x,y)
    assert np.all(k>0)
    nroom = len(x)
    q = np.arange(size+1)[None,:]/size
    common = family(x,y,r,k,size,mu) if r is not None else {}
    for h in levels:
        if h:
            a,b = m[:,h-1],n[:,h-1]
            rx,ry = loss(x,a)/k,loss(y,b)/k
        else:
            a,b = x,y
            rx = ry = np.full(nroom,np.inf)
        sx,sy = rx+fee,ry+fee
        tx,ty = np.minimum(1,sx),np.minimum(1,sy)
        ax,ay = np.minimum(1-q,sx[:,None]),np.minimum(q,sy[:,None])
        visible = law(tx[:,None],ty[:,None],size,mu)
        hidden = law(ax,ay,size,mu)
        cx,sw = chain(tx,ty,mu)
        hc,h_switch = chain(np.minimum(.5,tx),np.minimum(.5,ty),mu)
        out = dict(K=k,tx=tx,ty=ty,net=tx-ty,pro_x=((tx-ty)>1.e-10).astype(float),
                   pro_y=((ty-tx)>1.e-10).astype(float),**visible,hidden=hidden["share"],
                   reveal=visible["share"]-hidden["share"],chain=cx,chain_switch=sw,
                   hidden_chain=hc,hidden_switch=h_switch,amplify=visible["share"]-cx,
                   teach=.5*visible["heterogeneity"]*(tx+ty)*(1-mu),
                   instruct=.5*visible["heterogeneity"]*(2-tx-ty)*(1-mu),
                   # Mean choice mismatch to sponsor, conditional on cross-type assignments.
                   mismatch=.5*((1-tx)*np.mean(abs(a-x),1)+(1-ty)*np.mean(abs(b-y),1)),
                   advantage=.5*(tx**2+ty**2),**common)
        if r is not None:
            # Same menu of already compiled instructions. Evaluate its actual return,
            # the installed rule's return, and the unrestricted default's return.
            lx,ly = loss(x,r),loss(y,r)
            ux,uy = (loss(a,r)+fee*k,loss(b,r)+fee*k) if h else (np.inf,np.inf)
            vx = np.clip((np.minimum(ly,ux)-lx)/k,0,1)
            vy = np.clip((np.minimum(lx,uy)-ly)/k,0,1)
            true = law(vx[:,None],vy[:,None],size,mu)
            out.update(true_x=vx,true_y=vy,aware=true["share"],
                       correction=visible["share"]-true["share"],
                       difference=visible["share"]-common["reproduce"],
                       better_selected=((common["gain"]>0)==(tx>ty)).astype(float)*
                                       (abs(tx-ty)>1.e-10))
        yield h,out


def summarize(metric):
    result = {}
    for name,data in metric.items():
        a = np.asarray(data,dtype=float)
        assert a.shape==(N,) and np.isfinite(a).all()
        avg = np.mean(a)
        se = np.std(a,ddof=1)/np.sqrt(N)
        if np.isin(a,[0.,1.]).all():
            p = (a.sum()+1)/(N+2)
            se = max(se,np.sqrt(p*(1-p)/N))
        result[name] = avg
        result[name+"_se"] = se
    return result


def tests(primary):
    specs = []
    def add(site,role,h,key,sign,cut,which):
        specs.append((which,site,role,h,key,sign,cut,primary[site,role,h][key]))
    add("power","quiet",2,"gain_positive",-1,.25,"1a")
    add("power","quiet",2,"net",1,.14,"1b")
    for name,metric,target in (("2a","share",.75),("2b","difference",.45),
                               ("2c","chain",.50),("2d","amplify",.06)):
        add("power","quiet",2,metric,1,target,name)
    add("dc","mid",2,"share",1,.75,"3a")
    add("dc","mid",2,"gain_positive",1,.80,"3b")
    add("road","mid",1,"share",-1,.60,"4a")
    add("road","mid",4,"share",1,.78,"4b")
    gap = primary["seoul","mid",2]["share"]-primary["seoul","quiet",2]["share"]
    specs.append(("5","seoul","mid - quiet",2,"share",1,.2,gap))
    add("power","quiet",2,"reveal",1,.07,"6")
    add("power","quiet",2,"correction",1,.35,"7")
    add("road","across",4,"pro_x",1,.8,"8")
    for which,site,role,h,key,sign,cut,data in specs:
        vals = summarize({"delta":data})
        v,se = vals["delta"],vals["delta_se"]
        margin = sign*(v-cut)-3*se
        yield dict(test=which,site=site,role=role,capacity=h,metric=key,sign=sign,
                   threshold=cut,value=v,se=se,margin=margin,hit=int(margin>0))


def run(work,out):
    primary = {}
    same,other = [],[]
    for key in KEYS:
        for width in WIDTHS:
            with np.load(path(work,key,width)) as archive:
                study = dict(archive.items())
            for role in ("mid","quiet","across"):
                for k,results in rules(*group(study,role)):
                    item = dict(site=key,role=role,width=width,k=k,**summarize(results))
                    (other if role=="across" else same).append(item)
                    if width==16:
                        primary[key,role,k] = results
    save(out/"succession.csv",same)
    save(out/"succession_opposed.csv",other)
    save(out/"succession_tests.csv",tests(primary))


if __name__=="__main__":
    run(Path(sys.argv[1]),Path(sys.argv[2]))
