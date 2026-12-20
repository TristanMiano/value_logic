"""No history before an otherwise arbitrary arrival sign. Predict future meals."""
from pathlib import Path
import numpy as np
from river import law


def protocol(seed,k=4):
    # An independent arbitrary badge for each situation. A paired alternative
    # interpretation changes half of the orientations at the same orders.
    rng=np.random.default_rng([seed,93])
    f,y,bits=law(k,'free')
    idx=y@(1<<np.arange(k))
    g=rng.permutation(len(y)//2)%(2)
    perm=g[idx]*(len(y)-1)^np.arange(len(y))
    hold=1+rng.permutation(len(y)//2)[idx]%k
    return rng.permutation(len(y)),perm,hold


def episodes(seed,task,k=4):
    withhold=task.endswith('Twin')
    if withhold:
        task=task[:-4]
    f,y,bits=law(k,'free')
    key,perm,hold=protocol(seed,k)
    j,o=np.indices((len(y),2*(k+1)))
    site=o//2
    after=f[site*4+o%2,j]
    if task=='order':
        after=j^((o%2)<<site)
    if task=='other':
        after=perm[f[site*4+o%2,perm[j]]]
    if task=='mixed':
        # Maps follow the same terms, diet cues follow a rival interpretation.
        after=np.where(site>0,after,perm[f[site*4+o%2,perm[j]]])
    if task not in ['whole','order','other','mixed','ordersOnly']:
        raise ValueError(task)
    withheld=site==hold[:,None]
    if task=='ordersOnly':
        withheld |= site==0
    if withhold:
        order_id=y@(1<<np.arange(k))
        twin=np.random.default_rng([seed,127]).integers(0,2,len(y)//2)
        withheld |= ((bits[:,0]==twin[order_id])[:,None]) & (site==0)
    signals=np.stack([key[j],len(y)+o],axis=-1)
    rewards=np.stack([y[j],y[after]],axis=-2)
    # Separate the changed bank entry from the other three in evaluation.
    return signals,rewards,withheld,site


def fit(out,block,task,head='relu',width=32,steps=(0,100,500,1500),
        n=16,k=4,batch=64,lr=.006):
    import time
    from neural import Parents, torch, F
    from support import child
    start=time.time()
    seed=child(block,941)
    ids=[child(block,i,42) for i in range(n)]
    model=Parents(n,k,width,head,'cuda',seed)
    alphabet=(1<<(k+1))+2*(k+1)
    data=[]
    for z in ids:
        tokens,y,held,_=episodes(z,task,k)
        data.append((tokens[~held],y[~held]))
    token=torch.as_tensor(np.stack([x for x,y in data]),device='cuda')
    reward=torch.as_tensor(np.stack([y for x,y in data]),device='cuda',dtype=torch.float32)
    gen=torch.Generator('cpu').manual_seed(seed+1)
    model.input=torch.nn.Parameter((torch.randn(n,alphabet,3*width,generator=gen)*.4).to('cuda'))
    opt=torch.optim.Adam(model.parameters(),lr=lr,fused=True,capturable=True)
    torch.manual_seed(seed+2)
    dest=Path(out)/'scratch'
    dest.mkdir(exist_ok=True,parents=True)
    label=f'{task}_{head}_{width}_{block}'
    nets=torch.arange(n,device='cuda')[:,None]
    def train():
        opt.zero_grad(set_to_none=True)
        j=torch.randint(0,token.shape[1],(n,batch),device='cuda')
        t=token[nets,j].transpose(1,2)
        y=reward[nets,j].transpose(1,2).reshape(n,-1,k)
        h=model.states(t)
        logits=model.read(h.reshape(n,-1,width))
        F.binary_cross_entropy_with_logits(logits,y,reduction='none').mean((1,2)).sum().backward()
        opt.step()
    def dump(step):
        pars={j:t.detach().cpu().numpy() for j,t in model.named_parameters()}
        np.savez(dest/f'{label}_{step}.npz',**pars)
    if 0 in steps:
        dump(0)
    stream=torch.cuda.Stream()
    stream.wait_stream(torch.cuda.current_stream())
    with torch.cuda.stream(stream):
        for _ in range(3):
            train()
    torch.cuda.current_stream().wait_stream(stream)
    graph=torch.cuda.CUDAGraph()
    with torch.cuda.graph(graph):
        train()
    for i in range(4,max(steps)+1):
        graph.replay()
        if i in steps:
            dump(i)
    assert opt.state[model.state]['step'].item()==max(steps)
    print(label,round(time.time()-start,1),flush=True)


if __name__=='__main__':
    from argparse import ArgumentParser
    p=ArgumentParser()
    p.add_argument('out',type=Path)
    p.add_argument('--blocks',nargs='+',type=int,default=[1202])
    p.add_argument('--tasks',nargs='+',default=['order','whole','other','mixed','ordersOnly'])
    p.add_argument('--heads',nargs='+',default=['linear','relu','tanh'])
    p.add_argument('--widths',nargs='+',type=int,default=[32])
    a=p.parse_args()
    for b in a.blocks:
        for h in a.heads:
            for w in a.widths:
                for t in a.tasks:
                    fit(a.out,b,t,h,w)
