"""P7-C012 · Codex GPT-6. Dependence on the sampling law for offices.
Numerical population survey on analytical bidders. No learning here.
"""
from rights import order
from lease import place,ITEMS
import numpy as np
from pathlib import Path
import csv
import argparse

def priors(gen,n,m):
    # Independent site profiles, common marginal value law.
    def draw():
        w=gen.exponential(size=(n,2,m//2))
        return (.5*w/w.sum(2,keepdims=True)).reshape(n,m)
    return draw(),draw(),np.repeat([1.,0.],m//2)


def regime(gen,n,name,m=4):
    base=place()
    p,q,b=priors(gen,n,m)
    if name.startswith('same') or name.startswith('fixed'):
        p[:]=base[0]
        q[:]=base[1] if name.startswith('fixed') else base[0]
    if 'coast' in name:
        k=np.broadcast_to(base[-1][:,ITEMS[2]],(n,m,4)).copy()
    else:
        alpha=.15 if 'thin' in name else 1.
        k=gen.gamma(shape=alpha,size=(n,m,4))
        k/=k.sum(2,keepdims=True)
    return p,q,b,k


def work(p,q,b,k,width):
    ps=np.einsum('bi,bij->bj',p,k)
    qs=np.einsum('bi,bij->bj',q,k)
    pp=np.einsum('bi,bij->bj',p*b,k)
    qq=np.einsum('bi,bij->bj',q*b,k)
    bp,bq=pp/ps,qq/qs
    low=.5-width
    u=((bq-low)/(2*width)).clip(0.,1.)
    v=((bp-low)/(2*width)).clip(0.,1.)
    price=(low+width*u)*u
    op=(pp*u-ps*price).sum(1)
    worker=(qq*u-qs*price).sum(1)
    own=(pp*v-ps*(low+width*v)*v).sum(1)
    gap=(ps*abs(bp-bq)).sum(1)
    act=(ps*abs(u-v)).sum(1)
    return op,worker,own,gap,act


def market(p,q,b,k,w):
    x,y,z,g,h=work(p,q,b,k[:,:,::2]+k[:,:,1::2],w)
    X,Y,Z,G,H=work(p,q,b,k,w)
    give=x-X
    ask=Y-y
    assert ask.min()>-1.e-10 and (Z-z).min()>-1.e-10
    other=[]
    # All 7 nontrivial binary partitions (fix column 0 in second group).
    for mask in range(1,8):
        s=k[:,:,[i+1 for i in range(3) if mask&(1<<i)]].sum(2)
        a=np.clip(np.stack([s,1.-s],2),0.,1.)
        # The sparse random family can round to total mass one.
        # Form complementary cells by summing actual columns instead.
        a[:,:,1]=k[:,:,[0]+[i+1 for i in range(3) if not mask&(1<<i)]].sum(2)
        j,l,*_=work(p,q,b,a,w)
        other.append([j-X,Y-l])
    give2,ask2=np.array(other).transpose(1,0,2)
    both=(give2<-.025)&(ask2>.025)
    sell=give2-ask2>.025
    return dict(give=give,ask=ask,gains=give-ask,harm=give>1.e-10,
                deal=give-ask>1.e-10,material=give-ask>.025,
                fixed=(give>.10)&(ask<.10),moves=G<g-1.e-10,
                mutual=(give<-.025)&(ask>.025),
                allow=both.any(0),block_possible=sell.any(0),
                reversal=both.any(0)&sell.any(0),
                separates=H>h+1.e-10,
                contrary=(G<g-1.e-10)&(H>h+1.e-10)&(give>.01),
                hiring=(Z-X)-(z-x),owner_works=Z-z,
                tv=abs(p-q).sum(1)*.5)


def batch(seed,n,design=0):
    gen=np.random.default_rng(seed)
    rows=[]
    for case,m in [('fixed-coast',4),('same-coast',4),
                   ('fixed',4),('fixed-thin',4),('many-coast',4),
                   ('draw',4),('draw-thin',4),('large',16)]:
        p,q,b,k=regime(gen,n,case,m)
        for w in (.04,.5):
            d=market(p,q,b,k,w)
            rows.append(dict(case=case,width=w,n=n,**{s:float(x.mean()) for s,x in d.items()}))
    # Same independent four-site prior pairs as 'draw', independent
    # signal optimized to maximize gross owner loss, with .08 margins.
    if design:
        gen=np.random.default_rng(seed+10**6)
        p,q,b=priors(gen,design,4)
        plans=[order(r,t,b,b,.5,.08) for r,t in zip(p,q)]
        k=np.stack([v[1][1] for v in plans])
        # Unused messages have identically zero mass. Prune divisions in
        # work() by arbitrarily small pooling and check resulting accuracy.
        k=(1-1.e-11)*k+1.e-11/4
        for w in (.04,.5):
            d=market(p,q,b,k,w)
            if w==.04:assert np.max(abs(d['give']-[v[0] for v in plans]))<1e-7
            rows.append(dict(case='design',width=w,n=design,
                             **{s:float(x.mean()) for s,x in d.items()}))
    return rows

TEST=[
 ('draw',.04,'mutual',1,.32),
 ('draw',.04,'material',-1,.05),
 ('draw',.04,'material',1,.020),
 ('draw',.04,'fixed',-1,.009),
 ('draw',.04,'allow',1,.80),
 ('draw',.04,'reversal',1,.060),
 ('draw',.50,'reversal',-1,.005),
 ('draw-thin',.04,'reversal',1,.097),
 ('large',.04,'reversal',1,.021),
 ('large',.50,'harm',1,.36),
 ('large',.50,'material',-1,.002),
 ('many-coast',.04,'material',-1,.08),
 ('design',.04,'material',1,.70),
 ('design',.04,'fixed',1,.58),
 ('design',.04,'reversal',1,.52),
]


def output(path,rows):
    with path.open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,list(rows[0]),lineterminator='\n')
        w.writeheader()
        for r in rows:w.writerow({k:('%.9g'%v if isinstance(v,(float,np.floating)) else v)
                                   for k,v in r.items()})


def review(dest):
    from scipy.stats import t
    n=32
    rows=[dict(block=j,**r) for j in range(n) for r in batch(2281041+j,4096,64)]
    y={}
    for r in rows:y.setdefault((r['case'],r['width']),[]).append(r)
    output(dest/'coasts.csv',rows)
    output(dest/'places.csv',[
         dict(case=k[0],width=k[1],n=v[0]['n']*n,
              **{j:np.mean([w[j] for w in v]) for j in v[0]
                 if j not in ('block','case','width','n')}) for k,v in y.items()])
    critical=t.ppf(1-.05/(2*len(TEST)),n-1)
    checked=[]
    for a,w,k,s,m in TEST:
        x=np.array([r[k] for r in y[a,w]])
        h=x.mean()
        d=critical*x.std(ddof=1)/np.sqrt(n)
        checked.append(dict(case=a,width=w,key=k,direction='>' if s==1 else '<',
                            margin=m,estimate=h,lo=h-d,hi=h+d,passed=int(s*h-d>s*m)))
    output(dest/'porttests.csv',checked)
    print(sum(v['passed'] for v in checked),'of',len(TEST))


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--dest',type=Path,default=Path(__file__).parent)
    args=parser.parse_args()
    args.dest.mkdir(exist_ok=True,parents=True)
    review(args.dest)
