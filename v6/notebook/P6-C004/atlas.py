"""Predict an independently defined price using just one neuron. No nonlinear readout."""
import csv,sys
from pathlib import Path
from itertools import combinations
import numpy as np
from scipy.stats import t
from prices import Game,offers,siblings,menus


def tab(path,rows):
    with Path(path).open('w',encoding='utf8',newline='') as dest:
        w=csv.DictWriter(dest,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        for row in rows:
            w.writerow({k:round(float(x),7) if isinstance(x,(float,np.floating)) else x for k,x in row.items()})


def read(path):
    with Path(path).open(encoding='utf8') as f:
        return list(csv.DictReader(f))


def interval(a,alpha=.05):
    x=np.array(a)
    d=t.ppf(1-alpha/2,len(x)-1)*x.std(ddof=1)/len(x)**.5
    return np.round([x.mean(),x.mean()-d,x.mean()+d],6)


class Readings:
    def __init__(self,g):
        self.g=g
        p,P,f,F,self.glob=offers(g)
        self.n=len(p)
        self.names=p+f
        self.Y=np.column_stack([P,F])
        self.q=g.fit
        self.u=g.dev
        self.z=g.test
        _,self.i,self.j=siblings(g,2)
        self.parents=menus(g)
        self.cov={}
        for s in (self.q,self.u,self.z):
            b=self.Y[s]
            self.cov[id(s)]=(b.mean(0),b.var(0),b-b.mean(0))

    def calibrate(self,H):
        x=H[self.q]
        m,_,yc=self.cov[id(self.q)]
        xc=x-x.mean(0)
        v=(xc**2).sum(0)[:,None]
        slope=xc.T@yc/np.maximum(v,1.e-12)
        slope[np.ptp(x,axis=0)<=1.e-6]=0
        return slope,m-slope*x.mean(0)[:,None]

    def score(self,H,w,b,q):
        x=H[q]
        m,yvar,yc=self.cov[id(q)]
        err=yvar+w*w*x.var(0)[:,None]-2*w*(x.T@yc/len(x))+(w*x.mean(0)[:,None]+b-m)**2
        out=1-err/np.maximum(yvar,1.e-14)
        invalid=(yvar<1.e-12)[None,:]|(np.ptp(x,axis=0)[:,None]<=1.e-6)
        return np.where(invalid,-1.,out)

    def nominate(self,H):
        w,b=self.calibrate(H)
        dev=self.score(H,w,b,self.u)
        return w,b,dev

    def evaluate(self,H,tag,seed,layer):
        w,b,dev=self.nominate(H)
        test=self.score(H,w,b,self.z)
        rr=np.arange(len(w))
        k=np.argmax(dev[:,:self.n],axis=1)
        facts=self.n+np.argmax(dev[:,self.n:],axis=1)
        global_k=np.argmax(dev[:,:self.glob],axis=1)
        price=self.Y[:,k]
        forecast=H*w[rr,k]+b[rr,k]
        d=price[self.i]-price[self.j]
        e=forecast[self.i]-forecast[self.j]-d
        m=(np.abs(d)>1.e-7).sum(0)
        move=1-(e**2).sum(0)/np.maximum(1.e-15,(d*d).sum(0))
        ess=np.ptp(H[self.z],axis=0)
        result=[]
        for u in rr:
            a=k[u]
            v=test[u,a]
            ok=m[u]>=40 and move[u]>=.25 and v>=.5
            status='supported' if ok else ('silent' if ess[u]<=1e-6 else
                    ('partial' if v>=.25 else 'open'))
            result.append(dict(model=tag,seed=seed,layer=layer,unit=u,price=self.names[a],
                status=status,slope=w[u,a],intercept=b[u,a],validation=dev[u,a],r2=v,
                move_r2=move[u] if m[u]>0 else '',changed=m[u],fact=self.names[facts[u]],
                fact_r2=test[u,facts[u]],global_price=self.names[global_k[u]],
                global_r2=test[u,global_k[u]],range=ess[u]))
        pos=np.unravel_index(dev[:,:self.glob].argmax(),dev[:,:self.glob].shape)
        return result,test[pos],w,b,dev,test

    def compare(self,z,true):
        v=np.array([true[k].max()-true[k[z[k].argmax()]] for k in
                    (self.g.kids[i] for i in self.parents)])
        return v.mean(),(v<1.e-8).mean()

    def pair(self,H,out,w,b,dev,test):
        row={}
        u=np.arange(2)
        for p,a in [('mix',0),('random',4)]:
            cols=np.array([a,a+1])
            best=max((u,u[::-1]),key=lambda ix:dev[ix,cols].mean())
            pair=H[:,best]*w[best,cols]+b[best,cols]
            true=self.Y[:,cols]
            z=self.z
            for j,n in enumerate(['M','R']):
                row[p+n]=test[best[j],a+j]
                row[p+n+'_unit']=best[j]
                row[p+n+'_r']=np.corrcoef(H[z,best[j]],true[z,j])[0,1]
            y=true[z].sum(1)
            row[p+'sum']=1-np.mean((pair[z].sum(1)-y)**2)/np.var(y)
            row[p+'r2']=test[best,cols].mean()
            row[p+'margin']=np.sqrt(np.mean(((pair[z]@np.array([1,-1]))-(true[z,0]-true[z,1]))**2))
            if p=='mix':
                price=true@np.array([2,1])
                cost,win=self.compare(pair@np.array([2,1]),price)
                row.update(regret=cost,hit=win)
                row['readout_error']=np.mean(abs(pair[z]-true[z]))
                row['native']=self.compare(out,price)[0]
                row['raw']=self.compare(H@np.array([2,1]),price)[0]
                row['rawerr']=np.abs(H[z]-true[z]).mean()
                X=np.column_stack([out,np.ones(len(out))])
                beta=np.linalg.lstsq(X[self.q],price[self.q],rcond=None)[0]
                row['scoreonly']=self.compare(X@beta,price)[0]
        return row


def main(src,dst):
    import torch
    from fit import SEEDS,CONFIG,load
    torch.set_grad_enabled(False)
    g=Game()
    a=Readings(g)
    dest=Path(dst)
    dest.mkdir(parents=True,exist_ok=True)
    atlas=[]
    pairs=[]
    groups=[]
    for kind in CONFIG:
        all_models=[]
        for seed in SEEDS:
            with np.load(Path(src)/kind/f'{seed}.npz') as ar:
                q=ar['5000_scores']
            strong=int(q[0]>=4520*.99 and np.min(q[2:4])>=0)
            for step in [0,5000]:
                net=load(src,kind,seed,step)
                out,h=net(torch.from_numpy(g.x))
                out=out.numpy().astype(float)
                stats=[]
                single=[]
                if step:
                    assert np.allclose(g.quality(out),q[:7])
                for i,v in enumerate(h,1):
                    H=v.numpy().astype(float)
                    data,r,w,b,d,tst=a.evaluate(H,kind,seed,i)
                    vg=np.max(d[:,:a.n],1)
                    stats.append(dict(model=kind,seed=seed,strong=strong,optimal=int(q[0]),
                          x=int(q[2]),o=int(q[3]),step=step,layer=i,width=len(H.T),
                          best_validation=max(vg),selected_r2=data[vg.argmax()]['r2'],global_r2=r,
                          above_half=sum(rec['r2']>=.5 for rec in data),
                          supported=sum(rec['status']=='supported' for rec in data),
                          partial=sum(rec['status']=='partial' for rec in data),
                          silent=sum(rec['status']=='silent' for rec in data)))
                    single.extend(data)
                if H.shape[1]==2:
                    pairs.append(dict(model=kind,seed=seed,step=step,**a.pair(H,out,w,b,d,tst)))
                groups.extend(stats)
                if step:
                    key=(strong,min(row['best_validation'] for row in stats),
                         sum(row['validation']>=.5 for row in single),-seed)
                    all_models.append((key,single))
        k,one=max(all_models,key=lambda x:x[0])
        print(kind,'selected',-k[-1],flush=True)
        atlas.extend(one)
    tab(dest/'atlas.csv',atlas)
    tab(dest/'families.csv',groups)
    tab(dest/'pair.csv',pairs)


def report(dst):
    root=Path(dst)
    p=read(root/'pair.csv')
    f=read(root/'families.csv')
    for k in dict.fromkeys(r['model'] for r in f):
        print(k,'supported by layer, partial, silent, best validation-selected R2, best global R2, baseline supported')
        for i in range(1,5):
            rows=[r for r in f if r['model']==k and int(r['layer'])==i]
            if not rows:
                break
            x=[r for r in rows if int(r['step'])]
            print(i,np.round([np.mean([float(r[c]) for r in x]) for c in
                  ['supported','partial','silent','selected_r2','global_r2']]+
                  [np.mean([float(r['supported']) for r in rows if int(r['step'])==0])],4),
                  sum(int(r['supported'])>0 for r in x))
    def v(k,fld):
        return np.array([float(r[fld]) for r in p if r['model']==k and int(r['step'])])
    cols=['mixM','mixR','mixsum','randomM','randomR','randomsum','readout_error',
          'regret','hit','native','raw','rawerr','scoreonly']
    print(cols)
    for k in ['free','split','two','last']:
        print(k,np.round([v(k,m).mean() for m in cols],4))
    def wide(j):
        return np.array([float(r['global_r2']) for r in f if r['model']=='wide' and
                         int(r['step']) and int(r['layer'])==j])
    for d in (v('two','mixr2')-v('split','mixr2'),v('split','regret')-v('two','regret'),wide(4)-wide(1)):
        print('primary',interval(d,.05/3),(d>0).sum())


if __name__=='__main__':
    if len(sys.argv)==3:
        main(*sys.argv[1:])
    report(sys.argv[-1])
