"""Independent small networks, batched across agents. P7-C010."""
import os
os.environ.setdefault('CUBLAS_WORKSPACE_CONFIG',':4096:8')
import torch
import numpy as np
from base import random

torch.use_deterministic_algorithms(True)
torch.set_num_threads(1)
DEVICE='cuda' if torch.cuda.is_available() else 'cpu'


def ten(a):
    return torch.as_tensor(a,dtype=torch.float32,device=DEVICE)


def init(g,sizes):
    ans=[]
    for i,(a,b) in enumerate(zip(sizes,sizes[1:])):
        last=i==len(sizes)-2
        ans.append(g.standard_normal((a,b))*np.sqrt((.2 if last else 2.)/a))
        ans.append(g.standard_normal((1,b))*(0. if last else .05))
    return ans


def pack(items):
    return [ten(np.stack(z)).requires_grad_() for z in zip(*items)]


def forward(x,params,layers=False):
    stages=[]
    for i,(w,b) in enumerate(zip(params[::2],params[1::2])):
        x=torch.baddbmm(b,x,w)
        if 2*i+2<len(params):
            x=x.relu()
        stages.append(x)
    return stages if layers else x


def run(params,x,y,schedule,batch,readout,rate=.006):
    """x, y = common panel and individual streams of replies. Return readout at
    each checkpoint. Never center, normalize or clip gradients across agents."""
    opt=torch.optim.Adam(params,lr=rate,fused=DEVICE=='cuda')
    when=set(schedule)
    ans=[]
    if 0 in when:
        with torch.no_grad():
            ans.append(readout(params))
    for step in range(1,max(schedule)+1):
        xx,yy=batch(step,x,y)
        opt.zero_grad(set_to_none=True)
        loss=(forward(xx,params)-yy).square().sum()/(yy.shape[1]*yy.shape[2])
        loss.backward()
        opt.step()
        if step in when:
            with torch.no_grad():
                ans.append(readout(params))
    return ans
