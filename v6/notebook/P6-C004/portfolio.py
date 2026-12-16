"""Exploratory two-price readings, and coverage for the precision experiment."""
from atlas import *
from fit import load,torch
from precise import RUNS,REGIMES,obtain


def precision(src,dst,g,a):
    examples=[]
    rows=[]
    for tag in REGIMES:
        best=None
        for seed in RUNS:
            net=obtain(src,tag,seed)
            h=torch.from_numpy(g.x)
            data=[]
            records=[]
            for i in range(4):
                h=net.seq[2*i+1](net.seq[2*i](h))
                H=h.numpy().astype(float)
                r,gl,w,b,d,tst=a.evaluate(H,tag,seed,i+1)
                data+=r
                records.append(dict(model=tag,seed=seed,layer=i+1,
                    supported=sum(row['status']=='supported' for row in r),
                    partial=sum(row['status']=='partial' for row in r),
                    silent=sum(row['status']=='silent' for row in r),
                    best_validation=np.max(d[:,:a.n]),global_r2=gl))
            score=g.quality(H[:,0]-H[:,1])
            key=(int(score[0]>=.99*4520 and min(score[2:4])>=0),
                 min(q['best_validation'] for q in records),sum(x['validation']>=.5 for x in data),-seed)
            for row in records:
                row.update(strong=key[0],optimal=int(score[0]))
            rows+=records
            if best is None or key>best[0]:
                best=(key,data)
        print(tag,-best[0][-1],flush=True)
        examples+=best[1]
    tab(dst/'extra.csv',examples)
    tab(dst/'extra_families.csv',rows)
    return examples


def pairs(a,H,start,stop):
    # Use standardized features on part zero. Validation SSE from moments.
    X=a.Y[:,start:stop]
    m=X[a.q].mean(0)
    s=X[a.q].std(0).clip(1e-9)
    Y=(X-m)/s
    h0=H[a.q].mean(0)
    h=H-h0
    u,v=np.triu_indices(Y.shape[1],1)
    gram=Y[a.q].T@Y[a.q]/len(a.q)
    ok=(abs(gram[u,v])<=.90)&(gram[u,u]>.99)&(gram[v,v]>.99)
    u,v=u[ok],v[ok]
    c=gram[u,v]
    g=Y[a.u].T@Y[a.u]/len(a.u)
    train=Y[a.q].T@h[a.q]/len(a.q)
    valid=Y[a.u].T@h[a.u]/len(a.u)
    var=h[a.u].var(0).clip(1e-12)
    single=(2*train*valid-train**2*np.diag(g)[:,None])
    bu,bv,wu,wv=[],[],[],[]
    for j in range(h.shape[1]):
        p=(train[u,j]-c*train[v,j])/(1-c*c)
        q=train[v,j]-c*p
        gain=2*p*valid[u,j]+2*q*valid[v,j]-g[u,u]*p*p-g[v,v]*q*q-2*g[u,v]*p*q
        eligible=gain>=np.maximum(single[u,j],single[v,j])+.05*var[j]
        ix=np.argmax(np.where(eligible,gain,-np.inf))
        bu.append(u[ix])
        bv.append(v[ix])
        wu.append(p[ix] if eligible[ix] else 0.)
        wv.append(q[ix] if eligible[ix] else 0.)
    lin=single.argmax(0)
    one=h0+Y[:,lin]*train[lin,np.arange(len(lin))]
    l=np.array(wu)/s[bu]
    r=np.array(wv)/s[bv]
    b=h0-m[bu]*l-m[bv]*r
    pred=b+X[:,bu]*l+X[:,bv]*r
    def r2(est,actual):
        return 1-np.mean((est-actual)**2,0)/actual.var(0).clip(1e-12)
    top=r2(one[a.z],H[a.z])
    score=r2(pred[a.z],H[a.z])
    dv=pred[a.i]-pred[a.j]
    dh=H[a.i]-H[a.j]
    change=1-np.sum((dv-dh)**2,0)/np.sum(dh**2,0).clip(1e-12)
    ok=((abs(dv)>1.e-7).sum(0)>=40)&(score>=.5)&(change>=.25)&(score-top>=.05)
    result=[]
    for j in range(len(l)):
        result.append(dict(intercept=b[j],left=a.names[bu[j]+start],left_w=l[j],
              right=a.names[bv[j]+start],right_w=r[j],r2=score[j],move_r2=change[j],
              one_r2=top[j],keep=int(ok[j])))
    return result


@torch.no_grad()
def main(folder,dst):
    a=Readings(Game())
    g=a.g
    src=Path(folder)
    dst=Path(dst)
    extra=precision(src/'precise',dst,g,a)
    entries=read(dst/'atlas.csv')+extra
    out=[]
    from compact import ARMS,features,restore,Lines
    entries+=read(dst/'lines.csv')
    for tag in dict.fromkeys(r['model'] for r in entries):
        rows=[r for r in entries if r['model']==tag]
        seed=int(rows[0]['seed'])
        for step in [0,1]:
            x=torch.from_numpy(g.x)
            if tag in ARMS:
                if step:
                    net=restore(src/'compact',tag,seed)
                else:
                    torch.manual_seed(seed)
                    net=Lines(tag)
                    net.front.bias.fill_(.3)
                maps=net(features(g))
            elif tag in REGIMES:
                net=obtain(src/'precise',tag,seed)
                if step==0:
                    from precise import Pair
                    torch.manual_seed(seed)
                    net=Pair()
                maps=[]
                for j in range(4):
                    x=net.seq[2*j+1](net.seq[2*j](x))
                    maps.append(x)
            else:
                _,maps=load(src/'dense',tag,seed,5000*step)(x)
            H=np.column_stack([h.numpy() for h in maps]).astype(float)
            assert len(rows)==H.shape[1]
            values=pairs(a,H,0,a.n)
            facts=pairs(a,H,a.n,len(a.names))
            keep=[j for j,r in enumerate(values) if r['keep'] and
                    (not step or rows[j]['status']!='supported')]
            print(tag,step,'added',len(keep),'beats fact pair',
                  sum(values[j]['r2']>facts[j]['r2'] for j in keep),flush=True)
            if step:
                for j in keep:
                    row=rows[j]
                    out.append(dict(model=tag,seed=seed,layer=row['layer'],unit=row['unit'],
                        status=row['status'],**values[j],fact_r2=facts[j]['r2'],
                        fact_one=facts[j]['one_r2']))
    tab(dst/'portfolios.csv',out)


if __name__=='__main__':
    main(*sys.argv[1:])
