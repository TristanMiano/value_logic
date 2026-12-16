"""Matched target interventions, move transfer and late cutoffs."""
from pathlib import Path
import sys,time
import numpy as np
from panel import game,stream,split,pairs,votes,reader,predict,torch
from valuation import save

COURSE=("original","center","reverse","exchange","chance","middle")
METHODS=("exact","network","centered_report","opening","last","exact_centered")
TARGETS=("chance","positive","negative")
WORLDS=("lines","count")


def mean(g,q):
    s=np.nonzero(g.legal)[0]
    return (g.scatter(q).sum(1)/g.num[:,None])[s]


def interventions(g,u,q):
    s=np.nonzero(g.legal)[0]
    assert np.max(abs(q.sum(1)[g.step[s]>=6]))<1.e-10
    assert np.max(abs((q-u)[g.step[s]>=6]))<1.e-10
    base=mean(g,q)
    a=q-base
    mid=(q-q[:,::-1])/2
    scores=[q,a,a-base,a-base[:,::-1],u,mid]
    for target in scores[:4]:
        np.testing.assert_allclose(target-mean(g,target),a,atol=1.e-12)
    return np.column_stack(scores)


def train(g,seed,fit,target,w,steps=400,aligned=True,diagnostic=False):
    # The same input sample, same hidden parameters and matched output sign.
    gen=stream(g.name,seed,1,6)
    batch=gen.choice(fit,(400,96))
    if steps>400:
        batch=np.vstack([batch,stream(g.name,seed,223,6).choice(fit,(steps-400,96))])
    n=target.shape[1]
    z=[g.raw.shape[1],w,w,w,g.na]
    ps=[]
    for j,(f,k) in enumerate(zip(z,z[1:])):
        m=np.repeat(gen.uniform(-f**-.5,f**-.5,size=(1,f+1,k)),n,axis=0)
        if j==3 and not aligned:m[1::2]*=-1
        ps.extend(torch.nn.Parameter(torch.tensor(y,dtype=torch.float32))
                  for y in (m[:,:-1],m[:,-1:]))
    x=torch.tensor(g.raw,dtype=torch.float32)
    weight=g.legal/g.num[:,None]
    den=torch.tensor(weight,dtype=torch.float32)
    # Conjugate the final-layer sign so equal targets can be computed identically.
    orient=np.where(np.arange(n)%2,-1,1) if aligned else np.ones(n)
    y=g.scatter(target*orient)
    mu=(weight[fit,:,None]*y[fit]).sum(1).mean(0)
    sd=np.sqrt((weight[fit,:,None]*(y[fit]-mu)**2).sum(1).mean(0)).clip(.05)
    y=torch.tensor(((y-mu)/sd).transpose(2,0,1).copy(),dtype=torch.float32)

    def forward(h):
        parts=[]
        for j,(a,b) in enumerate(zip(ps[::2],ps[1::2])):
            h=torch.bmm(h,a)+b
            if j<3:
                h=torch.relu(h)
                parts.append(h)
        return h,parts

    opt=torch.optim.Adam(ps,lr=.003,fused=True)
    for ix in torch.tensor(batch[:steps],dtype=torch.long):
        q,_=forward(x[ix].expand(n,-1,-1))
        loss=((q-y[:,ix]).square()*den[ix]).sum()/96
        opt.zero_grad(set_to_none=True)
        loss.backward()
        opt.step()
    with torch.no_grad():est,layers=forward(x.expand(n,-1,-1))
    out=est.numpy().transpose(1,2,0)[g.legal]*sd+mu
    out*=orient
    if diagnostic:return out,layers[0].numpy(),layers[-1].numpy()
    for j in (8,10):
        np.testing.assert_allclose(out[:,j],-out[:,j+1],atol=1.e-6)
        for b in layers:np.testing.assert_allclose(b[j].numpy(),b[j+1].numpy(),atol=1.e-6)
    return out,layers[0].numpy(),layers[-1].numpy()


def file(work,name,w,seed,steps=400):
    return work/"threats"/f"{name}_{w}_{seed}_{steps}.npz"


def compare(g,tr,read,y,q):
    a,b,c=tr
    truth=(y[a]-y[b])/2
    direct=(c[:,None]*truth).T@votes(q,tr)
    return direct


def fit(work,name,w,seed,steps=400):
    g,_,u,q=game(name)
    u=u[:,6:8]
    q=q[:,6:8]
    targets=interventions(g,u,q)
    fit,read,mkt,test=split(g,seed)
    train_ids=stream(name,seed,2,0).permutation(read)[:512]
    assert len(train_ids)==512
    # A 16-model batch eliminates tail-sensitive numerical differences observed
    # for duplicate inputs in the last pair of a 12-model batch on this host.
    extra=np.hstack([targets,targets[:,:4]])
    net,opening,last=train(g,seed,fit,extra,w,steps)
    net=net[:,:targets.shape[1]]
    tr=[pairs(g,t) for t in (test,test[g.step[test]<6],test[g.step[test]>=6])]
    pay=np.column_stack([u[:,0],q])
    a,b,c=tr[0]
    s=np.nonzero(g.legal)[0]
    direct=np.stack([compare(g,t,read,pay,p) for p in (targets,net) for t in tr])
    size=len(COURSE)*2
    scores=np.empty((len(METHODS),len(tr),size,len(TARGETS)))
    for row in range(size):
        d=net[:,row:row+1]
        e=targets[:,row:row+1]
        features=[g.scatter(e)[:,:,0],g.scatter(d)[:,:,0],
                  g.scatter(d-mean(g,d))[:,:,0],opening[row],last[row],
                  g.scatter(e-mean(g,e))[:,:,0]]
        for k,h in enumerate(features):
            pred=predict(g,h,reader(g,h,train_ids,pay))
            for j,t in enumerate(tr):
                scores[k,j,row]=np.diag(compare(g,t,read,pay,pred))
    # Same uniform contrast if the only change is the sign of the target.
    for j in (8,10):
        np.testing.assert_allclose(scores[:,:,j],scores[:,:,j+1],atol=1.e-8)
    for j in (2,4,6):
        np.testing.assert_allclose(scores[-1,:,j:j+2],scores[-1,:,:2],atol=1.e-8)
    f=file(work,name,w,seed,steps)
    f.parent.mkdir(exist_ok=True,parents=True)
    np.savez_compressed(f,direct=direct.reshape(2,3,3,size),scores=scores,
        opt=np.stack([mass@abs(pay[x]-pay[y])/2 for x,y,mass in tr]))


if __name__=="__main__":
    name=sys.argv[2]
    w,first,last,steps=map(int,sys.argv[3:])
    for i in range(first,last):
        t=time.monotonic()
        fit(Path(sys.argv[1]),name,w,i,steps)
        print(name,i,round(time.monotonic()-t,3),flush=True)
