"""Physically edit one neuron and run the unchanged learned suffix."""
import sys
import numpy as np
import torch
from pathlib import Path
from fit import load
from atlas import Readings,Game,read,tab
from prices import siblings


def through(net,layer,h):
    for j in range(layer,len(net.trunk)):
        h=net.step(h,j)
    return net.head(h).flatten().numpy().astype(float)


def simple_fit(h,y,z):
    x=y[z]
    mean=x.mean(0)
    slope=((x-mean)*h[z]).mean(0)/np.maximum(1.e-14,x.var(0))
    return h[z].mean(0)+slope*(y-mean)


def force_accuracy(v,g,idx):
    return int((-g.force[idx]==g.force[g.pick(v)]).sum())


@torch.no_grad()
def evaluate(src,folder):
    path=Path(folder)
    rows=read(path/'atlas.csv')
    g=Game()
    a=Readings(g)
    _,i,j=siblings(g,2)
    _,c,d=siblings(g,0)
    use=[]
    rep=[]
    for k in dict.fromkeys(x['model'] for x in rows):
        s=int(next(r['seed'] for r in rows if r['model']==k))
        net=load(src,k,s)
        score,layers=net(torch.from_numpy(g.x))
        p=score.numpy().astype(float)
        clean=force_accuracy(p,g,g.order)
        print(k,s,clean,flush=True)
        for l,layer in enumerate(layers,1):
            data=[r for r in rows if r['model']==k and int(r['layer'])==l]
            assert len(data)==layer.shape[1]
            h=layer.numpy().astype(float)
            mean=h[g.fit].mean(0)
            targets=a.Y[:,[a.names.index(x['price']) for x in data]]
            rivals=a.Y[:,[a.names.index(x['fact']) for x in data]]
            substitute=simple_fit(h,targets,g.fit)
            factual=simple_fit(h,rivals,g.fit)
            Y=torch.from_numpy(substitute.astype('float32'))
            B=torch.from_numpy(factual.astype('float32'))
            reference={id(q):through(net,l,layer[q]) for q in [i,j,c,d]}
            def exchange(x,y,u):
                v=layer[x].clone()
                v[:,u]=layer[y,u]
                return through(net,l,v)-reference[id(x)]

            for u,r in enumerate(data):
                assert u==int(r['unit'])
                # Both directions use legal single-move alternatives.
                e,f=exchange(i,j,u),exchange(j,i,u)
                delta=targets[j,u]-targets[i,u]
                trial=targets[d,u]-targets[c,u]
                sign=int(np.sign(trial@(exchange(c,d,u)-exchange(d,c,u))))
                changed=abs(delta)>1.e-7
                def frac(v):
                    return np.mean(v[changed]) if changed.any() else ''
                def align(v):
                    return frac((v>1.e-6)+.5*(abs(v)<=1.e-6)) if sign else ''
                before=reference[id(i)]-reference[id(j)]
                reversal=before*(before+e-f)<0
                ab=layer.clone()
                ab[:,u]=float(mean[u])
                no=through(net,l,ab)
                assert force_accuracy(no,g,g.order)<=4520
                ab[:,u]=Y[:,u]
                yes=through(net,l,ab)
                ab[:,u]=B[:,u]
                base=through(net,l,ab)
                def rms(x):
                    return np.sqrt(np.mean((x[g.test]-p[g.test])**2))
                use.append(dict(model=k,seed=s,layer=l,unit=u,price=r['price'],status=r['status'],
                    sign=sign,oriented=align(sign*(e-f)*delta),
                    gain_per_change=frac(sign*(e-f)*.5*np.sign(delta)),
                    flip_pairs=int(reversal.sum()),changed_picks=int(np.sum(g.pick(no)!=g.pick(p))),
                    lost_optimal=clean-force_accuracy(no,g,g.order),
                    rms_mean=rms(no),rms_price=rms(yes),rms_fact=rms(base)))
            idx=[i for i,r in enumerate(data) if r['status']=='supported']
            if not idx:
                continue
            mask=layer.clone()
            def apply(x):
                mask[:,idx]=x[:,idx]
                scores=through(net,l,mask)
                orig=np.sign(p[i]-p[j])
                edited=np.sign(scores[i]-scores[j])
                return (rms(scores),np.mean(abs(edited-orig)/2))
            rec=dict(model=k,seed=s,layer=l,count=len(idx))
            for name,x in [('mean',torch.from_numpy(np.broadcast_to(mean,h.shape).astype('float32'))),
                           ('price',Y),('fact',B)]:
                rec[name+'_rms'],rec[name+'_order_loss']=apply(x)
            rep.append(rec)
    tab(path/'interventions.csv',use)
    tab(path/'replacement.csv',rep)


if __name__=='__main__':
    evaluate(*sys.argv[1:])
