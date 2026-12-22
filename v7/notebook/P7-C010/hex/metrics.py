"""Layer stability and transfer in contested Hex."""
from pathlib import Path
import numpy as np
from stone import random
from academy import predict,weights,ten,torch,DEVICE,vista
from generate import src,MENU,Study,Probes
from economy import USES,ROLES,SCALE
from credit import extra


def clients(root,key,tag,indices=None):
    if indices is None:
        indices=slice(None)
    with np.load(src(root,key,tag)) as f:
        boards=f['graph'][indices]
        demand=f['demand'][indices]
        oracle=f['extra'][indices]
        targetdata=dict(targets=f['targets'][indices],histogram=f['histogram'][indices])
    labs=[]
    for s in (0,1):
        with np.load(src(root,key,s)) as f:
            labs.append(extra(targetdata,f['genome'],f['tossed']))
    stacked=np.stack(labs).transpose(0,3,1,2)
    x,a=vista(boards)
    return ten(x),ten(a),ten(demand),ten(oracle),ten(stacked)


def runset(ps,center,scale,data):
    x,a,_,_,_=data
    t=len(center.ravel())
    h,s=predict(x.expand(t,-1,-1,-1),a.expand(t,-1,-1,-1),ps,True)
    layers=[z.reshape(2,t//2,*z.shape[1:]) for z in h]
    out=s.reshape(2,t//2,*s.shape[1:])
    out=out*ten(scale)[...,None,None]+ten(center)[...,None,None]
    return layers,out


def sim(x,y):
    # U-centred linear CKA via the trace, avoiding O(n^2) comparisons.
    # Columns are the features of one network. Rows paired on a board.
    x=x.double()
    y=y.double()
    x=x-x.mean(-2,keepdim=True)
    y=y-y.mean(-2,keepdim=True)
    n=x.shape[-2]
    def u(a,b):
        g=(a.transpose(-1,-2)@b).square().sum((-1,-2))
        r=a.square().sum(-1)
        s=b.square().sum(-1)
        return (g-(n/(n-2.))*(r*s).sum(-1)+
                (r.sum(-1)*s.sum(-1))/((n-1.)*(n-2.)))
    return u(x,y)/(u(x,x)*u(y,y)).clamp_min(1e-25).sqrt()


def rivalries(x):
    # One random pair per board, plus the mean over all available moves.
    board=x.mean(-2)
    delta=x[...,0,:]-x[...,1,:]
    return sim(board[0],board[1]),sim(delta[0],delta[1])


def ridge(h,target,n,reg=.08,offset=0):
    # A pupil receives n randomly ordered pairs of candidate moves with
    # their exact relative dollar advantage, one pair per fresh board.
    # Teach every task separately on these same positions.
    ix=slice(offset,offset+n)
    x=(h[...,ix,0,:]-h[...,ix,1,:]).double()
    y=(target[ix,0]-target[ix,1]).double()
    c=x.transpose(-1,-2)@x
    d=x.transpose(-1,-2)@y
    bump=reg*c.diagonal(dim1=-2,dim2=-1).mean(-1)+1.e-10
    eye=torch.eye(c.size(-1),dtype=c.dtype,device=x.device)
    return torch.linalg.solve(c+eye*bump[...,None,None],d).float()


def read_score(h,beta):
    return h@beta.unsqueeze(-3)


def accuracy(scores,y):
    # Utility per target on the scale random=0, best=1. Also retain gaps
    # in raw target units. Equal payoffs affect neither numerator.
    chosen=scores.argmax(-2,keepdim=True)
    full=y.expand(*chosen.shape[:-2],*y.shape[-2:])
    got=torch.gather(full,-2,chosen).squeeze(-2)
    mean=y.mean(-2)
    best=y.amax(-2)
    scale=(best-mean).mean(-2)
    return (got-mean).mean(-2)/scale.clamp_min(1.e-9),(best-got).mean(-2)


def agree(p,q):
    a=p[...,0,:]-p[...,1,:]
    b=q[...,0,:]-q[...,1,:]
    pair=((a>0)==(b>0)).float().mean(-2)
    top=(p.argmax(-2)==q.argmax(-2)).float().mean(-2)
    return pair,top


def analyze(x,htrain,ytrain,ygoal,count=256,again=False):
    c,d=rivalries(x)
    beta=ridge(htrain,ytrain,count)
    out=read_score(x,beta)
    gain,cost=accuracy(out,ygoal)
    a,b=agree(out[0],out[1])
    if again:
        k=ridge(htrain,ytrain,count,offset=Study)
        fresh=read_score(x[1],k[1])
        a2,b2=agree(out[0],fresh)
    else:
        a2,b2=a,b
    return dict(board=c,delta=d,pair=a,top=b,resampled=a2,top2=b2,
                score=gain,cost=cost)


def economic(v):
    # Skip the identical narrow teacher's task. Average four groups equally.
    return torch.stack([v[...,:4].mean(-1),v[...,4:8].mean(-1),
                        v[...,9:12].mean(-1),v[...,12:].mean(-1)],-1)


def own(out,true):
    # Convert to [school,board,site,teacher] to match utility routines.
    q=out.permute(0,2,3,1)
    y=true.permute(0,2,3,1)
    a,b=agree(q[0],q[1])
    u,loss=accuracy(q,y)
    err=(q-y).square().mean((-2,-3))
    win=(torch.gather(y,-2,q.argmax(-2,keepdim=True)).squeeze(-2) >=
         y.amax(-2)-1.e-6).float().mean(-2)
    return dict(skill=u,regret=loss,rms=err.sqrt(),agree=a,top=b,best=win)


def pilot(root,key,w,j,domain='test'):
    ps,c,s,chosen=weights(root,key,w,j)
    with torch.no_grad():
        data=clients(root,key,domain)
        book=clients(root,key,'pupil')
        htrain,_=runset(ps,c,s,book)
        layers,out=runset(ps,c,s,data)
        grade=own(out,data[-1])
        rows=[]
        for i,x in enumerate(layers):
            r=analyze(x,htrain[i],book[2],data[2])
            rows.append(torch.stack([r['board'],r['delta'],r['pair'].mean(-1),
                                     economic(r['score']).mean((0,-1))],-1))
        values=torch.stack(rows,-2).cpu().numpy()
        mins=np.min(values[...,:3],-2)
        print('key',key,w,j,domain,flush=True)
        for n,m,r,t in zip(chosen,mins,values,grade['skill'].mean(0).cpu().numpy()):
            print(n,round(float(t),3),m.round(3),r[:,-1].round(3))
        print('vram',round(torch.cuda.max_memory_allocated()/1e9,3),flush=True)


if __name__=='__main__':
    import sys
    pilot(Path(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]))
