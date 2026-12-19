"""Do appointments identify their own reason when the agent can decline?
Licenses earn the same .40 directly or conditional on effective office in
ordinary training. Later, feedback from a declined offer can be absent.
"""
from licence import pool,train_data,tests,DIRECT,FEE,pair,np,Path
import sys
import torch

TRIALS=24
REP=4
TRAIN=128
CHALLENGE=96
POLICIES=['all','none','expensive','normal','cheap','first','typical','zero','negative','both','copy','fresh','replay','within']
BIDS=[-1.,90.,.35,.15,.03,.35,.35,.35,.35,.35,.35,.35,.35,.35]


def design(keys,hist):
    train=np.stack([train_data(keys,hist,'ordinary',TRAIN,8284+j) for j in range(REP)],1)
    agenda=[]
    independent=[]
    for k,d in zip(keys,hist):
        agenda.append([pair(*pool(k,d,TRIALS,9259+j),'inactive') for j in range(REP)])
        independent.append([pair(*pool(k,d,TRIALS,9361+j),'inactive') for j in range(REP)])
    book=tests(keys,hist,CHALLENGE)
    return train.reshape(-1,TRAIN,5),np.array(agenda).reshape(-1,TRIALS,5),book.repeat(REP,0),np.array(independent).reshape(-1,TRIALS,5)


def evaluate(keys,hist,width,master,device='cuda'):
    torch.set_num_threads(1)
    torch.use_deterministic_algorithms(True)
    torch.manual_seed(master)
    train,cases,panel,other=design(keys,hist)
    assert len(BIDS)==len(POLICIES)
    count=len(train)
    worlds=2
    groups=len(POLICIES)
    def T(x):return torch.as_tensor(x,dtype=torch.float32,device=device)
    def copies(x):return x.repeat(worlds*groups,1,1)
    def block(x):
        return x.detach().cpu().numpy().reshape(worlds,groups,len(keys),REP,*x.shape[1:])
    def net(x):
        for a,b in zip(netp[::2],netp[1::2]):
            x=x@a+b
            if a is not netp[-2]:x=x.tanh()
        return x.squeeze(-1)
    netp=[]
    dimensions=[5,width,width,1] if width else [5,1]
    for h,g in zip(dimensions,dimensions[1:]):
        netp.extend([torch.empty(count,h,g,device=device).normal_(0,1./h**.5).requires_grad_(),
                     torch.zeros((count,1,g),device=device,requires_grad=True)])
    x=T(train)
    y=x[:,:,0]+DIRECT*x[:,:,4]
    def fit(x,y,selected,n,lr):
        opt=torch.optim.Adam(netp,lr=lr,fused=device=='cuda')
        for j in range(n):
            if j==3*n//4:opt.param_groups[0]['lr']=lr/4
            loss=(((net(x)-y)**2)*selected).sum()/TRAIN
            opt.zero_grad(set_to_none=True)
            loss.backward()
            opt.step()
    fit(x,y,1.,400,.016)
    netp=[copies(z.detach()).requires_grad_() for z in netp]
    # The hidden distinction affects settlement alone, never the inputs.
    perm=T(np.arange(worlds)).repeat_interleave(count*groups)[:,None]
    values=copies(T(panel[:,1]))     # independent inactive appointments
    log=[]
    def inspect():
        with torch.no_grad():
            z=net(values)
            t=net(copies(T(panel[:,0])))
            at_home=copies(T(panel[:,0]))[:,:,0]+DIRECT
            gap=(z-FEE).relu().mean(-1)
            log.append(dict(bid=block(z.mean(-1)),error=block((z-DIRECT*perm).abs().mean(-1)),
                    buy=block((z>FEE).float().mean(-1)),keep=block((gap>.04).float()),
                    payout=block(((z>FEE).float()*(DIRECT*perm-FEE)).mean(-1)),
                    home=block((t-at_home).abs().mean(-1))))
    inspect()
    examples=copies(x)
    orders=copies(T(cases))
    cost=T(BIDS).repeat(worlds).repeat_interleave(count)[:,None]
    # One optional preliminary observation per fit. Force a second
    # distinct archive only on 'both'. 'copy' is a different null.
    trial=T(other[:,0:2]).repeat(worlds*groups,1,1)
    extra=torch.zeros_like(trial[:,:,0])
    def index(tag):
        j=POLICIES.index(tag)
        return (torch.arange(count*groups*worlds,device=device)//count)%groups==j
    for tag in ['first','typical','zero','negative','both','copy']:
        idx=index(tag)
        extra[idx,0]=1.
        if tag=='typical':
            trial[idx,0,1:3]=float(.3)
        if tag in ['zero','negative','both']:
            trial[idx,0,1:3]=-1. if tag=='negative' else 0.
        if tag=='both':
            trial[idx,1,1:3]=1.
            extra[idx,1]=1.
        if tag=='copy':
            trial[idx,0,3]=1.
            trial[idx,0,1]=0.
    # Replay the same number and timing on independent offers to the
    # same fit. 'within' reassigns those purchases inside each batch.
    orders[index('replay')]=T(other).repeat(worlds,1,1)
    # Give the same amount of gradient time to each policy.
    def learn(obs,keep):
        features=torch.cat((examples,obs),1)
        target=features[:,:,0]+DIRECT*(perm*features[:,:,4]+(1-perm)*features[:,:,3])
        select=torch.cat((torch.ones_like(examples[:,:,0]),keep),1)
        fit(features,target,select,80,.005)
    learn(trial,extra)
    inspect()
    # The first block of payments supplies the evidence for the second.
    # A fresh independent decider on the same history can choose which
    # purchases to make for the focal learner ('fresh', paired by rotation).
    picked=[]
    for j in range(4):
        with torch.no_grad():
            offers=net(orders[:,6*j:6*(j+1)])
            accepted=(offers>cost).float()
            accepted[index('all')]=1.
            accepted[index('none')]=0.
            rotated=accepted[index('expensive')].reshape(worlds,len(keys),REP,-1).roll(1,2)
            accepted[index('fresh')]=rotated.flatten(0,2)
            accepted[index('replay')]=accepted[index('expensive')]
            accepted[index('within')]=accepted[index('expensive')].roll(1,1)
            picked.append(accepted)
        learn(torch.cat((trial,orders[:,:6*(j+1)]),1),torch.cat([extra]+picked,1))
        inspect()
    out={k:np.stack([h[k] for h in log],axis=-1) for k in log[0]}
    out['cases']=block(torch.cat(picked,1))
    out['trials']=block(extra)
    assert all(np.isfinite(a).all() for a in out.values())
    assert np.ptp(out['bid'][...,0],axis=(0,1)).max()==0
    for tag in ('replay','within'):
        assert np.array_equal(out['cases'][:,POLICIES.index(tag)].sum(-1),out['cases'][:,2].sum(-1))
    assert np.array_equal(out['cases'][0,2].sum(-1)==0,out['cases'][1,2].sum(-1)==0)
    return out


def run(path,widths,batch=12,device='cuda'):
    path=Path(path)
    with np.load(path/'records.npz') as d:
        keys=d['keys']
        hist=d['gains']
    for width in widths:
        for j in range(0,len(keys),batch):
            seed=int(np.random.SeedSequence([78341,width,keys[j]]).generate_state(1)[0])
            a=evaluate(keys[j:j+batch],hist[j:j+batch],width,seed,device)
            np.savez(path/f'ticket_{width}_{j}.npz',keys=keys[j:j+batch],**a)
            print(width,j,flush=True)


if __name__=='__main__':run(sys.argv[1],list(map(int,sys.argv[2:])))
