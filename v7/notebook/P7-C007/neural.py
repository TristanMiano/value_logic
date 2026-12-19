"""Flat gated agents and paired-history recordings in provisioning worlds."""
from pathlib import Path
import argparse
import time
import math
import numpy as np
import torch
from torch import nn
from torch.nn import functional as F


from river import law


class Parents(nn.Module):
    """Stack independent nets on leading axis. Shared input/output alphabet only."""
    def __init__(self,n,k,h,head,device,seed):
        super().__init__()
        self.k=k
        self.h=h
        self.n=n
        self.head=head
        gen=torch.Generator('cpu').manual_seed(seed)
        def weight(s,*shape):
            return nn.Parameter((torch.randn(n,*shape,generator=gen)*s).to(device))
        self.start=weight(.1,1,h)
        self.input=weight(.4,4*(k+1),3*h)
        self.state=weight(1/math.sqrt(h),h,3*h)
        self.bias=weight(.02,1,3*h)
        self.output=weight(1/math.sqrt(h),h,k)
        self.base=weight(.02,1,k)
        if head!='linear':
            self.hidden=weight(1/math.sqrt(h),h,h)
            self.extra=weight(.1,1,h)

    def update(self,x,h):
        a,b,c=x.chunk(3,-1)
        y,z,w=(h.bmm(self.state)+self.bias).chunk(3,-1)
        r=torch.sigmoid(a+y)
        g=torch.sigmoid(b+z)
        return torch.lerp(h,torch.tanh(c+r*w),g)

    def read(self,h):
        if self.head!='linear':
            v=h.bmm(self.hidden)+self.extra
            h=torch.tanh(v) if self.head=='tanh' else F.relu(v)
        return h.bmm(self.output)+self.base

    def states(self,tokens):
        n,t,b=tokens.shape
        # Gather a row for each character using batch matrix products.
        alphabet=self.input.size(1)
        hot=(tokens.reshape(n,t*b,1)==torch.arange(alphabet,device=tokens.device)).to(self.input.dtype)
        seq=hot.bmm(self.input).reshape(n,t,b,3*self.h)
        h=self.start.expand(n,b,-1)
        ans=[]
        for z in seq.unbind(1):
            h=self.update(z,h)
            ans.append(h)
        return torch.stack(ans,1)


def fit(out, style='need', head='relu', width=32, routes=4, n=16,
        block=1200, steps=(0,1000,3000), batch=64, length=18,
        lr=.006, domain=0, record=True, mass=.5, selection='all'):
    device='cuda'
    seed=(block+37811)*17761+domain
    model=Parents(n,routes,width,head,device,seed)
    f,y,_=law(routes,style)
    worlds=torch.tensor(f,device=device)
    labels=torch.tensor(y,device=device,dtype=torch.float32)
    opt=torch.optim.Adam(model.parameters(),lr=lr,fused=True,capturable=True)
    torch.manual_seed(seed+164411)
    t0=time.time()
    results={}
    tag=f'{style}_{head}_{width}_{routes}_{block}_{domain}_{mass}_{selection}'
    def dump(step,acc):
        print(tag,step,round(time.time()-t0,2), 'batch',np.round(np.mean(acc),4),
              'p10',np.round(np.quantile(acc,.1),4),flush=True)
        params={k:v.detach().cpu().numpy().copy() for k,v in model.named_parameters()}
        params['batch_acc']=np.asarray(acc)
        results[step]=params
        if record:
            dest=Path(out)/'scratch'
            dest.mkdir(exist_ok=True,parents=True)
            np.savez(dest/f'{tag}_{step}.npz',**params)
    def learn():
        opt.zero_grad(set_to_none=True)
        shape=(n,length,batch)
        if mass==.5:
            tokens=torch.randint(0,len(f),shape,device=device)
        else:
            code=torch.randint(0,len(f)//2,shape,device=device)
            tokens=4*(code//2)+2*(torch.rand(shape,device=device)<mass).long()+code%2
        w=torch.zeros((n,batch),device=device,dtype=torch.long)
        record=[]
        for a in tokens.unbind(1):
            w=worlds[a,w]
            record.append(w)
        targets=labels[torch.stack(record,1)].reshape(n,-1,routes)
        seq=model.states(tokens).reshape(n,-1,width)
        logits=model.read(seq)
        losses=F.binary_cross_entropy_with_logits(logits,targets,reduction='none')
        if selection=='one':
            draw=torch.randint(0,routes,(n,length*batch,1),device=device)
            losses=torch.gather(losses,-1,draw)
        loss=losses.mean((1,2)).sum()
        loss.backward()
        opt.step()
        return ((logits>0)==targets.bool()).float().mean((1,2))
    # Exactly three outside-graph updates. Capture records the next operations
    # but does not apply them. Replay advances optimizer and RNG state.
    if 0 in steps:
        dump(0,np.full(n,-1.))  # no training batch before any updates
    stream=torch.cuda.Stream()
    stream.wait_stream(torch.cuda.current_stream())
    with torch.cuda.stream(stream):
        for _ in range(3):
            learn()
    torch.cuda.current_stream().wait_stream(stream)
    graph=torch.cuda.CUDAGraph()
    with torch.cuda.graph(graph):
        acc=learn()
    for step in range(4,max(steps)+1):
        graph.replay()
        if step in steps:
            dump(step,acc.detach().cpu().numpy())
    assert opt.state[model.state]['step'].item()==max(steps)
    return results


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('out',type=Path)
    ap.add_argument('--blocks',nargs='+',type=int,default=[1200])
    ap.add_argument('--styles',nargs='+',default=['need','loop'])
    ap.add_argument('--heads',nargs='+',default=['linear','relu'])
    ap.add_argument('--widths',nargs='+',type=int,default=[32])
    ap.add_argument('--routes',nargs='+',type=int,default=[4])
    ap.add_argument('--steps',nargs='+',type=int,default=[0,500,1500,4000])
    ap.add_argument('--n',type=int,default=16)
    ap.add_argument('--selection',default='all')
    ap.add_argument('--mass',type=float,default=.5)
    a=ap.parse_args()
    for block in a.blocks:
        for k in a.routes:
            for w in a.widths:
                for h in a.heads:
                    for s in a.styles:
                        fit(a.out,s,h,w,k,a.n,block,a.steps,
                            mass=a.mass,selection=a.selection)
