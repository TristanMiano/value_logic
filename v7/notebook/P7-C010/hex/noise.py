"""Why do economically irrelevant boarding fees damage a lesson?"""
from pathlib import Path
import sys,time
import numpy as np
from academy import ten,torch,init,DEVICE,pack,material,random,MENU
from metrics import clients,own,ridge,read_score,accuracy,economic,sim,agree
from watch import store
from stone import table,grade

OPTIONS=('honest','centered','plain','new','four','sixteen','zero',
         'independent','ignore','leaky_good','leaky_bad')
KEYS=tuple(range(400,464))
WIDTH=112
M=len(OPTIONS)


def forward(x,a,ps,slope):
    # ReLU in the main arms. Last two allow negative slopes on all layers.
    t,b,k,d=x.shape
    adj=a.reshape(t*b,2*k,k)
    history=[]
    for i in range(3):
        d=x.shape[-1]
        other=torch.bmm(adj,x.reshape(t*b,k,d)).reshape(t,b,2,k,d)
        feat=torch.cat([x,other[:,:,0],other[:,:,1],x.mean(2,keepdim=True).expand_as(x)],-1)
        x=torch.baddbmm(ps[i*2+1],feat.reshape(t,b*k,4*d),ps[i*2])
        x=(x.relu()-slope*(-x).relu()).reshape(t,b,k,-1)
        history.append(x)
    q=torch.baddbmm(ps[7],x.reshape(t,b*k,-1),ps[6]).reshape(t,b,k)
    v=(x.mean(2)@ps[8]).squeeze(-1)+ps[9].squeeze(1)
    return history,q,v


def filename(root,key):
    return Path(root)/'fees'/f'{key}.npz'


def mirror(root,p,slope,c,s,data):
    x,a=data[:2]
    layers,q,_=forward(x.expand(2*M,-1,-1,-1),a.expand(2*M,-1,-1,-1),p,slope)
    out=q.reshape(2,M,*q.shape[1:])*s
    return [h.reshape(2,M,*h.shape[1:]) for h in layers],out


@torch.no_grad()
def probe(root,key,p,slope,c,s):
    book,test=[clients(root,key,tag) for tag in ('pupil','test')]
    train,_=mirror(root,p,slope,c,s,book)
    stages,out=mirror(root,p,slope,c,s,test)
    gold=test[-1][:,:1].expand_as(out)
    skill=own(out,gold)
    z={'own':skill['skill'],'best':skill['best'],'vote':skill['agree']}
    stack=[]
    for r,u in zip(stages,train):
        v=read_score(r,ridge(u,book[2],256))
        gain=accuracy(v,test[2])[0]
        pair,top=agree(v[0],v[1])
        h=r.mean(-2)
        d=r[...,0,:]-r[...,1,:]
        trace=(d.double().transpose(-1,-2)@d.double())
        ratio=trace.diagonal(dim1=-2,dim2=-1).sum(-1).square()/trace.square().sum((-1,-2))
        visible=(r.amax((-2,-3))>1.e-7).float().mean(-1)
        stack.append(dict(pay=economic(gain).mean(-1),
                          pair=economic(pair).mean(-1),top=economic(top).mean(-1),
                          delta=sim(d[0],d[1]),board=sim(h[0],h[1]),
                          positive=visible,rank=ratio))
    for k in stack[0]:
        z[k]=torch.stack([d[k] for d in stack])
    store(filename(root,key),z)


def train(root,key):
    x,a,z=material(root,key)
    y=z[:,0].astype(float)
    y-=y.mean((1,2),keepdims=True)
    c=y.mean(-1,keepdims=True)
    delta=y-c
    s=y.std((1,2),keepdims=True)
    school=np.arange(2)[:,None]
    fixed=np.stack([random(key,i,526).permutation(y.shape[1]) for i in (0,1)])
    charged=c[school,fixed]
    arr=[y,delta,delta+charged,delta,delta,delta,delta,delta+charged,
         delta+charged,y,delta+charged]
    raw=np.stack(arr,1)
    scale=np.broadcast_to(s[:,None],(2,M,1,1)).copy()
    scale[:,1]=delta.std((1,2),keepdims=True)
    labels=ten(raw/scale)
    x,a=ten(x),ten(a)
    slope=ten([.1 if arm.startswith('leaky') else 0 for arm in OPTIONS]*2)[:,None,None]
    p=pack([init(key,i,510,WIDTH)+init(key,i,511,WIDTH)[-2:] for i in (0,1) for _ in OPTIONS])
    opt=torch.optim.Adam(p,lr=.003,fused=DEVICE=='cuda')
    steps=1024
    ix=torch.arange(2,device=DEVICE)[:,None]
    ids=torch.arange(M,device=DEVICE)[None,:,None]
    reshaped=c.squeeze(-1)/s.reshape(2,1)
    # Every observation, including repeats, has fresh independent fees.
    # Use the same first draw for all three amounts, nesting 1, 4 and 16.
    fees=[]
    for sc in (0,1):
        index=random(key,sc,527).integers(y.shape[1],size=(steps,64,16))
        fees.append(np.stack([reshaped[sc,index[...,:j]].mean(-1) for j in (1,4,16)],1))
    noise=ten(np.stack(fees,1))
    batches=torch.as_tensor(np.stack([random(key,i,512).integers(y.shape[1],
                 size=(steps,64),dtype=np.int64) for i in (0,1)],1),device=DEVICE)
    separate=ten([name=='independent' for name in OPTIONS]*2).bool()[:,None]
    consider=ten([name!='ignore' for name in OPTIONS]*2)
    for step in range(steps):
        u=batches[step]
        def sample(z):
            v=z[ix,u]
            return v[:,None].expand(-1,M,-1,-1,-1).reshape(2*M,*v.shape[1:])
        target=labels[ix[:,None],ids,u[:,None]]
        target[:,3:6]+=noise[step,...,None]
        target=target.reshape(2*M,64,-1)
        opt.zero_grad(set_to_none=True)
        _,q,h=forward(sample(x),sample(a),p,slope)
        err=q-target
        avg=err.mean(-1)
        dev=(err-avg.unsqueeze(-1)).square().mean((1,2))
        term=torch.where(separate,h-target.mean(-1),avg).square().mean(-1)
        loss=(dev+term*consider).sum()
        loss.backward()
        opt.step()
    probe(root,key,p,slope,c,ten(scale))


if __name__=='__main__':
    root=Path(sys.argv[1])
    for key in range(int(sys.argv[2]),int(sys.argv[3])):
        t=time.perf_counter()
        train(root,key)
        print(key,round(time.perf_counter()-t,2),flush=True)
