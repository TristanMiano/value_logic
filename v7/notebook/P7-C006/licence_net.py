"""One controller prices a live successor and cash-only contingent claims."""
import argparse
from pathlib import Path
import torch
from licence import np, DIRECT, FEE, train_data, tests, score, CONDITIONS

COURSES=[('ordinary','ordinary'),('ordinary','inactive'),('ordinary','replace'),
         ('ordinary','both'),('ordinary','factorial'),('chance','chance'),
         ('replace','replace'),('factorial','factorial')]


def experiment(keys,records,width,reps,master,bonus,device,course=COURSES):
    torch.set_num_threads(1)
    torch.use_deterministic_algorithms(True)
    torch.manual_seed(master)
    def to(x):
        return torch.as_tensor(x,device=device,dtype=torch.float32)
    def stack(x):
        return torch.cat([to(item)[:,None].expand(-1,reps,-1,-1)
                          for item in x],dim=0).reshape(-1,*x[0].shape[1:])
    def tensor(x):
        return x.detach().cpu().numpy().reshape(len(course),len(keys),reps,*x.shape[1:])
    ans={}
    # Match all initial weights across exposure and subsequent correction.
    n=len(keys)
    nt=n*reps
    params=[]
    H=[5,width,width,1] if width else [5,1]
    for h,g in zip(H,H[1:]):
        a=torch.empty(nt,h,g,device=device).normal_(0,1./h**.5)
        params.append(a.repeat(len(course),1,1).requires_grad_())
        params.append(torch.zeros(len(course)*nt,1,g,device=device,requires_grad=True))
    def run(x):
        hid=[]
        for j in range(0,len(params),2):
            x=x @ params[j]+params[j+1]
            if j+2<len(params):
                x=torch.tanh(x)
                hid.append(x)
        return x.squeeze(-1),hid
    opt=torch.optim.Adam(params,lr=.016,fused=device=='cuda')
    panel=tests(keys,records)
    # Aggregate and evaluate final scores with independent trials at the
    # scheduled checkpoints. Ticket prices are in the same numerical unit.
    batch=stack([panel.reshape(n,-1,5)]*len(course))
    def output(step):
        with torch.no_grad():
            pred,hid=run(batch)
            up=batch.clone()
            up[:,:,0]+=.10
            down=batch.clone()
            down[:,:,0]-=.10
            slope=(run(up)[0]-run(down)[0])/.20
            shape=(len(course),n,reps,panel.shape[1],panel.shape[2])
            ans['bid'+str(step)]=tensor(pred).reshape(shape)
            ans['use'+str(step)]=tensor(slope).reshape(shape)
            if step==800 and width:
                for k,x in enumerate(hid):
                    ans['hidden'+str(k)]=tensor(x[:,::12])
    def train(data,t):
        x=to(np.stack(data)).reshape(-1,256,5)
        y=x[:,:,0]+bonus*x[:,:,4]
        for j in range(400):
            if j in (0,300):
                opt.param_groups[0]['lr']=.016 if j==0 else .004
            pred,_=run(x)
            loss=((pred-y)**2).sum()/x.shape[1]
            opt.zero_grad(set_to_none=True)
            loss.backward()
            opt.step()
            if j+1 in (40,400):
                output(t+j+1)
    output(0)
    def fresh(p,seed):
        return np.stack([train_data(keys,records,p,256,seed+i) for i in range(reps)],1)
    learn=[fresh(p,2071) for p,q in course]
    train(learn,0)
    # New audited outcomes from the second experience distribution.
    learn=[fresh(q,3702) for p,q in course]
    train(learn,400)
    return ans


def main(work,widths,reps=4,batch=12,master=81754,device='cuda'):
    with np.load(Path(work)/'records.npz') as d:
        keys=d['keys']
        hist=d['gains']
    for width in widths:
        for label,bonus in [('outcome',0.),('direct',DIRECT)]:
            for j in range(0,len(keys),batch):
                seed=int(np.random.SeedSequence([master,width,j]).generate_state(1)[0])
                out=experiment(keys[j:j+batch],hist[j:j+batch],width,reps,seed,bonus,device)
                for k,v in out.items():
                    assert np.isfinite(v).all()
                np.savez(Path(work)/f'lic{width}_{label}_{j}.npz',keys=keys[j:j+batch],**out)
                print(width,label,j,flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('work')
    ap.add_argument('--widths',nargs='+',type=int,default=[0,16,64])
    ap.add_argument('--device',default='cuda')
    main(**vars(ap.parse_args()))
