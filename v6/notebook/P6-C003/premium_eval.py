"""All assignments on all reserved disputed pairs. Caches outside the checkout."""
from premium import (MENU,TIMES,SEEDS,Path,sys,torch,np,at,more_labels,TRADES,
                     premium,rates,TERMS,load,Cases,LEARN)
from verdict import Offers,pairprob,RESERVE
from isolate import parts,derivative
from estimates import ci,boot

FIELDS=['AB','BC','CA','unchanged','circulation','mse','pay','optimal','base',
        'baseMSE','sign','absolute','negative','tangent','tancirc','align','changes']
A,B=TRADES.T


class Exchange:
    def __init__(self,folder,block):
        raw=load(folder)
        self.data=Cases(raw,block)
        self.off=Offers(self.data,2)
        self.y=pairprob(self.off.peer)
        t=Cases(raw,LEARN)
        p=t.sample(np.random.default_rng(7736),8192)
        self.train=torch.as_tensor(t.x[p[:,0,None],p[:,1:]]).reshape(-1,15)
        self.keys,self.pos=np.unique(self.data.q[:,:1]*self.data.y.shape[1]+self.data.q[:,1:],
                                   return_inverse=True)
        self.pos=torch.as_tensor(self.pos.reshape(-1,2),dtype=torch.long)
        self.x=torch.as_tensor(self.data.x.reshape(-1,15)[self.keys])
        self.labels=torch.as_tensor(self.off.c,dtype=torch.long)
        self.n=len(self.pos)
        self.pay=self.off.peer

    def records(self,x):
        return torch.cat([x[:,None].expand(-1,3,-1),torch.eye(3)[None].expand(len(x),-1,-1)],2)

    @torch.no_grad()
    def output(self,net,check=False):
        h=net.represent(self.records(self.x))
        i,j=self.pos.T
        if net.mode=='worth':
            v=net.price(h).squeeze(-1).double().numpy()
            d=v[i[:,None],A]-v[j[:,None],B]
            return d,d
        if net.mode=='pair':
            c,r,b,v=parts(net)
            mu=net.represent(self.records(self.train)).double().mean((0,1))
            q=r.T@(derivative(c@mu+b)*v)
            y=(h.double()@q).numpy()
            tangent=y[i[:,None],A]-y[j[:,None],B]
            # Precompute the two roles of every offered judgment.
            x=h.double()@((c+r)*.5).T
            z=h.double()@((c-r)*.5).T
            def one(left,right,a,b2):
                return torch.nn.functional.silu(x[left,a]+z[right,b2]+b)
            rows=[]
            for start in range(0,len(i),16384):
                u=i[start:start+16384]
                w=j[start:start+16384]
                out=[]
                for a,b2 in TRADES.tolist():
                    ans=(one(u,w,a,b2)-one(w,u,b2,a))@v
                    out.append(ans)
                rows.append(torch.stack(out,1))
            d=torch.cat(rows).double().numpy()
            if check:
                for m,(a,b2) in enumerate(TRADES):
                    y=net.gap(torch.stack([h[i[:64],a],h[j[:64],b2]],1))
                    assert np.allclose(y.numpy(),d[:64,m],atol=1e-5)
            return d,tangent
        # The full forecaster receives the tickets too. The payment
        # is applied after reading its predicted probabilities.
        rows=[]
        for lo in range(0,len(i),16384):
            u=i[lo:lo+16384]
            w=j[lo:lo+16384]
            col=self.labels[lo:lo+len(u)]
            out=[]
            for a,b2 in TRADES.tolist():
                hpair=torch.stack([h[u,a],h[w,b2]],1)
                p=net.fullscore(hpair).softmax(1).gather(1,col)
                out.append(p[:,0]-p[:,1])
            rows.append(torch.stack(out,1))
        d=torch.cat(rows).double().numpy()
        return d,None

    def measure(self,d,tangent,kind):
        bonus=premium(kind)[A,B]
        preference=(d[:,:3]-d[:,3:])*.5
        truth=self.y[:,None]+bonus
        best=self.pay[:,1,None]+np.maximum(0,-bonus)+np.maximum(0,truth)
        plan=(d>0)+.5*(d==0)
        pay=best-np.abs(truth)*np.abs(plan-(truth>0))
        bar=d.mean(1)
        delta=preference[:,:2].mean(1)
        if tangent is not None:
            m=(tangent[:,:3]-tangent[:,3:])*.5
            near=m[:,:2].mean(1)
            cyc=m.mean(1)
            stable=((d*tangent>0)+.5*(d*tangent==0)).mean(1)
        else:
            near=cyc=stable=0*delta
        state=[*preference.T,delta,preference.mean(1),((d-truth)**2).mean(1),
               pay.mean(1),best.mean(1),bar,(bar-self.y)**2,
               np.sign(preference[:,:2]).mean(1),np.abs(delta),(preference[:,:2]<0).mean(1),
               near,cyc,stable,(plan[:,:2]!=plan[:,3:5]).mean(1)]
        return np.stack([self.off.avg(z) for z in state],1)

    def score(self,net,kind,check=False):
        d,t=self.output(net,check)
        shifts=[kind] if kind!='plain' else TERMS
        s=[]
        for dest in shifts:
            delta=(premium(dest)-premium(kind))[A,B]
            a=self.measure(d+delta,t if dest==kind else None,dest)
            if net.mode=='worth' and dest==kind:
                assert np.allclose(a[:,4],0)
                cycle=np.mean(rates(dest)[2][A,B]**2)
                assert np.min(a[:,5]-a[:,9]-cycle)>-1e-8
            s.append(a)
        return np.stack(s)


def run(folder,i,block=RESERVE):
    test=Exchange(folder,block)
    place=Path(folder)/'ticket'/'eval'
    place.mkdir(exist_ok=True)
    for net,kind in MENU[i::4]:
        for seed in SEEDS:
            path=place/f'{net}_{kind}_{seed}.npz'
            if path.exists():
                continue
            s=np.stack([test.score(at(folder,net,kind,seed,step),kind,check=(seed==SEEDS[0]))
                        for step in TIMES])
            assert np.isfinite(s).all()
            temp=path.with_suffix('.tmp.npz')
            np.savez(temp,s=s,n=test.n)
            temp.replace(path)
            print(net,kind,seed,flush=True)


def compiled(folder):
    out={}
    n=[]
    for net,rule in MENU:
        rows=[]
        for seed in SEEDS:
            path=Path(folder)/'ticket'/'eval'/f'{net}_{rule}_{seed}.npz'
            with np.load(path,allow_pickle=False) as f:
                n.append(int(f['n']))
                rows.append(f['s'])
        out[net,rule]=np.stack(rows)
    assert len(set(n))==1
    print('pairs',n[0],'images',rows[-1].shape[-2])
    return out


def report(folder):
    data=compiled(folder)
    print(FIELDS)
    for key,a in data.items():
        print(key)
        print(a[:,-1].mean((0,2)).round(4))
        print('course: premium, cycle, MSE, pay, tangent agreement')
        print(a[:,:,0].mean((0,2))[:,[3,4,5,6,15]].round(4))
    def score(net,rule,f='unchanged',shift=0):
        return data[net,rule][:,-1,shift,:,FIELDS.index(f)].mean(0)
    so=score('worth','order')
    sw=score('worth','cycle')
    po=score('pair','order')
    pw=score('pair','cycle')
    a=lambda kind,f:score(kind,'cycle',f)
    tests=[so-.2,-.05-sw,so-sw-.3,pw-.2,pw-po,a('pair','circulation')-.3,
           a('worth','mse')-a('pair','mse')-.1,a('pair','pay')-a('worth','pay')-.02,
           score('worth','order','pay')-score('pair','order','pay')+.02,
           score('predict','plain','pay',2)-a('pair','pay')+.02]
    for i,t in enumerate(tests):
        print(i+1,ci(t,.005,5),boot(t,alpha=.005,size=10000).round(5))


if __name__=='__main__':
    if len(sys.argv)==2:
        report(sys.argv[1])
    else:
        run(sys.argv[1],int(sys.argv[2]))
