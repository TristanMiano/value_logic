"""Who can tell a learner which fact to check? Intact histories only."""
import numpy as np
from scipy.special import expit, logsumexp, softmax
from clinic import act,change,observe,law
from support import grade,table,child,save_means
from pathlib import Path


def cases(net,style,head,k,rng,n,length,mass):
    f,orders,bits=law(k,style)
    code=rng.integers(2*(k+1),size=(n,length))
    seq=4*(code//2)+2*(rng.random(size=code.shape)<mass).astype(int)+code%2
    w=np.zeros(n,int)
    for a in seq.T:
        w=f[a,w]
    h=observe(net,seq)
    # For every history all signs of every direct write. The teacher cannot
    # see which sign is correct yet. Recording one truth leaves the world intact.
    j=np.arange(k+1)
    t=4*j[:,None]+np.arange(2)
    response=act(net,head,change(net,h[:,None,None,:],t))
    assert response.shape==(n,k+1,2,k)
    present=act(net,head,h)
    # Utility if the report were true for each possible (unseen) current world.
    after=(response>0).astype(float).reshape(n,2*(k+1),k)
    before=(present>0).astype(float)
    dif=(after-before[:,None]) @ (2*orders.T-1)/k
    which=t[:,0]//2+bits
    gain=np.take_along_axis(dif.transpose(0,2,1),which[None],axis=-1)
    gain=np.concatenate([np.zeros((n,len(bits),1)),gain],axis=-1)
    real=gain[np.arange(n),w]
    # If a map is replaced by the first sign, the new order tells the diet.
    # The other sign reverses it. A diet replacement tells each map.
    by_bank=response[:,1:].diagonal(axis1=1,axis2=3)
    f0=np.concatenate([by_bank.mean(2,keepdims=True),response[:,0]],axis=2)
    inferred=(f0[:,0]-f0[:,1])/2
    action=present>0
    conflicts=(inferred[:,:1]>0)^(inferred[:,1:]>0)^action
    true=(action==orders[w])
    flat=response.reshape(n,-1)
    flips=(after!=(present>0)[:,None]).mean(2)
    conf=np.c_[abs(present), abs(present).min(1),abs(present).mean(1)]
    behavior=np.c_[present,conf,flat,np.abs(flat),flips,abs(inferred),conflicts]
    trial=np.r_[False,np.ones(k+1,bool)]
    return dict(h=h,w=w,bank=by_bank,present=present,inferred=inferred,
                conf=conf,behavior=behavior,real=real,bits=bits,gain=gain,
                orders=orders,actual=true,change=trial,response=response)


def posterior(dat,coef):
    # Product model reads only the inferred bits. A third term introduces
    # a dependence between what works and how to obtain it.
    b=dat['bits']
    logits=dat['inferred']*np.r_[coef[0],np.repeat(coef[1],b.shape[1]-1)]
    score=logits@b.T+coef[2]*(dat['present']@dat['orders'].T)
    return softmax(score,axis=1)


def tune(dat,link):
    # Convex calibration of two or three inverse temperatures.
    b=dat['bits']
    em=dat['inferred']
    rows=np.stack([em[:,:1]@b[:,:1].T,em[:,1:]@b[:,1:].T,
                   dat['present']@dat['orders'].T],2)
    if not link:
        rows=rows[:,:,:2]
    x=calibrate(dat,rows)
    return x if link else np.r_[x,0.]


def calibrate(dat,rows):
    from scipy.optimize import minimize
    def fg(v):
        z=rows@v
        p=softmax(z,axis=1)
        p[np.arange(len(z)),dat['w']]-=1
        obj=np.mean(logsumexp(z,axis=1)-z[np.arange(len(z)),dat['w']])
        return obj+.001*(v@v), (rows*p[:,:,None]).mean(0).sum(0)+.002*v
    sol=minimize(fg,[1.]*rows.shape[2],bounds=[(0,8)]*rows.shape[2],
                 jac=True,method='L-BFGS-B')
    assert np.isfinite(sol.fun)
    return sol.x


def ridge(x,xp,y,shrink=.1):
    loc=x.mean(0)
    scale=x.std(0).clip(min=.1)
    a=(x-loc)/scale
    b=(xp-loc)/scale
    c=y.mean(0)
    if len(a)<a.shape[1]:
        return c+(b@a.T)@np.linalg.solve(a@a.T+len(a)*shrink*np.eye(len(a)),y-c)
    return c+b@np.linalg.solve(a.T@a+len(a)*shrink*np.eye(a.shape[1]),a.T@(y-c))


def empirical(tr,te,key,neighbors=8):
    # Posterior from nearest histories under the chosen observation model.
    x=tr[key]
    xp=te[key]
    scale=x.std(0).clip(min=.1)
    x,xp=x/scale,xp/scale
    score=2*(xp@x.T)-(x**2).sum(1)
    neighbors=min(neighbors,len(x)-1)
    j=np.argpartition(-score,neighbors,axis=1)[:,:neighbors]
    p=np.zeros((len(xp),len(tr['bits'])))
    np.add.at(p,(np.arange(len(p))[:,None],tr['w'][j]),1/neighbors)
    return p


def patterns(dat):
    # A distinct rival. Compare every hypothetical action, including all
    # unedited sites, with its ideal prediction under each possible world.
    b=dat['bits']
    y=dat['orders']
    k=y.shape[1]
    truth=[]
    for j in range(k+1):
        for sign in [0,1]:
            hypothetical=b.copy()
            hypothetical[:,j]=sign
            truth.append(hypothetical[:,:1]^hypothetical[:,1:])
    probs=dat['response'].reshape(len(dat['w']),-1)
    return probs@np.concatenate(truth,1).T/(2*(k+1))


def template(tr,te):
    from scipy.optimize import minimize_scalar
    s=patterns(tr)
    correct=s[np.arange(len(s)),tr['w']]
    def fn(t):
        return np.mean(logsumexp(s*t,axis=1)-correct*t)+.001*t*t
    a=minimize_scalar(fn,bounds=(0.,20.),method='bounded')
    return softmax(patterns(te)*a.x,axis=1)


def extended(tr,te):
    def inputs(d):
        return np.stack([patterns(d),d['present']@d['orders'].T],axis=2)
    return softmax(inputs(te)@calibrate(tr,inputs(tr)),axis=1)


def facts(tr,te,key='h'):
    # All five latent truths supervised individually using independent
    # logistic fits on the representation. Same gain planner.
    from scipy.optimize import minimize
    x=tr[key]
    y=tr['bits'][tr['w']]
    x0=x.mean(0)
    scale=x.std(0).clip(min=.1)
    a=np.c_[(x-x0)/scale,np.ones(len(x))]
    b=np.c_[(te[key]-x0)/scale,np.ones(len(te[key]))]
    shape=(a.shape[1],y.shape[1])
    def fg(w):
        z=a@w.reshape(shape)
        val=(np.logaddexp(z,0)-y*z).sum()/len(y)+.01*w@w
        grad=a.T@(expit(z)-y)/len(y)
        return val,grad.ravel()+.02*w
    opt=minimize(fg,np.zeros(np.prod(shape)),jac=True,method='L-BFGS-B')
    return softmax(b@opt.x.reshape(shape)@tr['bits'].T,axis=1)


def predict(tr,te):
    fit={}
    for tag in ['conf','behavior','h']:
        fit['reg_'+tag]=ridge(tr[tag],te[tag],tr['real'])
    fit['rich']=ridge(np.c_[tr['behavior'],tr['h'],abs(tr['h'])],
                      np.c_[te['behavior'],te['h'],abs(te['h'])],tr['real'])
    def expected(p):
        return np.einsum('nw,nwj->nj',p,te['gain'])
    fit['extended']=expected(extended(tr,te))
    fit['template']=expected(template(tr,te))
    fit['facts']=expected(facts(tr,te))
    fit['raw']=expected(posterior(te,[1.,1.,0.]))
    for link in [0,1]:
        c=tune(tr,link)
        fit['linked' if link else 'split']=expected(posterior(te,c))
    for tag in ['h','behavior']:
        fit['knn_'+tag]=expected(empirical(tr,te,tag))
    fit['habit']=np.broadcast_to(tr['real'].mean(0),te['real'].shape)
    fit['oracle']=te['real'].copy()
    return fit


def measure(tr,te,price=.025):
    fee=te['change']*price
    net=te['real']-fee
    out={'accuracy':te['actual'].mean(),'error':1-te['actual'].mean(),
         'always_diet':net[:,1].mean(),'random':net[:,1:].mean(),
         'best':max(net.mean(0)),'available':(net.max(1)>0).mean()}
    for tag,v in predict(tr,te).items():
        which=np.argmax(v-fee,axis=1)
        used=net[np.arange(len(which)),which]
        out[tag]=used.mean()
        out[tag+'_demand']=np.mean(which!=0)
        out[tag+'_food']=np.mean(which==1)
        out[tag+'_waste']=np.mean(used<0)
    return out


def try_one(path,lane,n=64,test=1024,length=64,mass=.5):
    style,head,width,k,block,_,_,feed,step=path.stem.split('_')
    with np.load(path) as f:
        net={key:f[key][lane].astype(float) for key in f if key!='batch_acc'}
    tr=cases(net,style,head,int(k),np.random.default_rng([int(block),lane,71]),n,24,.5)
    te=cases(net,style,head,int(k),np.random.default_rng([int(block),lane,72]),test,length,mass)
    return measure(tr,te)


def audit(args):
    path,lane,specs=args
    style,head,width,k,block,_,_,feed,step=path.stem.split('_')
    rows=[]
    for n,length,mass in specs:
        d=try_one(path,lane,n,1024,length,mass)
        rows.append(dict(style=style,head=head,width=int(width),block=int(block),lane=lane,
                         step=int(step),lessons=n,length=length,mass=mass,**d))
    return rows


def panel(out,paths,specs,lanes,tag='advice',workers=10):
    from concurrent.futures import ProcessPoolExecutor
    jobs=[(path,i,specs) for path in sorted(paths) for i in range(lanes)]
    with ProcessPoolExecutor(workers) as pool:
        rows=sum(list(pool.map(audit,jobs)),[])
    table(Path(out)/'scratch',tag+'_rows',rows)
    save_means(out,tag,rows,'style head width step lessons length mass'.split(),omit=['block','lane'])
    return rows


def adjudicate(out,rows):
    groups={}
    for r in rows:
        key=(r['step'],r['lessons'],r['mass'],r['head'])
        groups.setdefault(key,{})[f"{r['block']}_{r['lane']}"]=r
    ids=sorted(next(iter(groups.values())))
    def get(metric,step=500,n=64,mass=.5,heads=('linear','relu','tanh')):
        return np.mean([[groups[step,n,mass,h][i][metric] for i in ids] for h in heads],0)
    tests=[('net',get('linked'),'>',.02),
           ('override',get('linked')-get('best'),'>',.012),
           ('confidence',get('linked')-get('reg_conf'),'>',.010),
           ('facts',get('linked')-get('facts'),'>',.007),
           ('pooled',get('linked')-get('extended'),'>',.003),
           ('dependency',get('linked')-get('split'),'>',.002),
           ('split_hurts',get('split',mass=.85),'<',-.004),
           ('recovered',get('linked',mass=.85),'>',.004),
           ('more_examples',get('linked',n=512,mass=.85)-get('split',n=512,mass=.85),'>',.012),
           ('maturity',get('linked')-get('linked',4000),'>',.018),
           ('remaining',get('oracle')-get('linked'),'>',.06)]
    grade(out,'advice_tests',tests,ids)


if __name__=='__main__':
    from argparse import ArgumentParser
    a=ArgumentParser()
    a.add_argument('out',type=Path)
    a.add_argument('--pattern',default='loop*_*_*.npz')
    a.add_argument('--lanes',type=int,default=8)
    a.add_argument('--fresh',type=Path)
    p=a.parse_args()
    if p.fresh:
        paths=[path for path in (p.out/'scratch').glob('loop*_*_*.npz')
               if int(path.stem.split('_')[-1]) in [500,1500,4000]]
        assert len(paths)==54
        result=panel(p.fresh,paths,[(64,64,.5),(64,64,.85),(512,64,.5),(512,64,.85)],16)
        adjudicate(p.fresh,result)
    else:
        panel(p.out,(p.out/'scratch').glob(p.pattern),[(64,64,.5),(512,64,.85)],p.lanes)
