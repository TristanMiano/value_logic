"""Train to resolve recorded disagreements, with alternative kinds of settlement."""
from dissent import Cases,load,LEARN,CHECK,RESERVE,NCLASS,sys,np
from pathlib import Path
import torch
from torch import nn

ARMS=['worth','pair','predict','solo','credit','bench','panel','clock','blind','one']
TIMES=[0,100,400,1200]
SEEDS=range(79030,79042)
WIDTH=24
BATCH=128


class Judge(nn.Module):
    def __init__(self,arm,width=WIDTH):
        super().__init__()
        self.mode=arm
        self.hidden=nn.Sequential(nn.Linear(15,width),nn.SiLU(),nn.Linear(width,width),nn.SiLU())
        self.price=nn.Linear(width,1,bias=False)
        self.contest=nn.Sequential(nn.Linear(2*width,width),nn.SiLU(),nn.Linear(width,1,bias=False))
        self.full=nn.Sequential(nn.Linear(2*width,width),nn.SiLU(),nn.Linear(width,NCLASS))
        self.solo=nn.Linear(width,NCLASS)

    def represent(self,x):
        if self.mode in ('clock','blind'):
            x=x.clone()
            if self.mode=='clock':
                x[...,:10]=0
                x[...,13:]=0
            else:
                x[...,10:13]=0
        return self.hidden(x)

    def gap(self,h):
        a,b=h.unbind(1)
        if self.mode in ('pair','panel'):
            return (self.contest(torch.cat([a,b],1))-self.contest(torch.cat([b,a],1)))[:,0]
        return self.price(a-b)[:,0]

    def fullscore(self,h):
        a,b=h.unbind(1)
        return self.full(torch.cat([a+b,(a-b).abs()],1))

    def loss(self,examples,draw):
        x,c,peer,paid,ref=[torch.as_tensor(f) for f in examples]
        h=self.represent(x)
        if self.mode in ('predict','solo'):
            logits=self.fullscore(h) if self.mode=='predict' else self.solo(h[:,0])
            return -(peer.float()*torch.log_softmax(logits,1)).sum(1).mean()
        if self.mode=='credit':
            return (self.price(h[:,0])[:,0]-paid[:,0].float()).square().mean()
        if self.mode=='one':
            v=torch.tensor(draw)
            y=(v<paid[:,0]).float()-(v>=1-paid[:,1]).float()
        else:
            y=ref.float() if self.mode in ('bench','panel') else paid.float()
            y=y[:,0]-y[:,1]
        return (self.gap(h)-y).square().mean()


def feed(data,g,arm):
    if arm in ('solo','credit'):
        return data.singles(g,BATCH)
    return data.take(data.sample(g,BATCH))


def train(data,seed,arm):
    g=np.random.default_rng(96552+seed)
    torch.manual_seed(seed)
    net=Judge(arm)
    opt=torch.optim.AdamW(net.parameters(),lr=.0025,weight_decay=.02)
    for step in range(TIMES[-1]+1):
        if step in TIMES:
            yield step,net.eval()
            net.train()
        if step==TIMES[-1]:
            break
        ex=feed(data,g,arm)
        draw=g.uniform(size=BATCH)
        loss=net.loss(ex,draw)
        opt.zero_grad(set_to_none=True)
        loss.backward()
        opt.step()


def run(folder,part,parts=5):
    data=Cases(load(folder),LEARN)
    for arm in ARMS[part::parts]:
        dest=Path(folder)/arm
        dest.mkdir(parents=True,exist_ok=True)
        for seed in SEEDS:
            path=dest/f'{seed}.npz'
            if path.exists():
                continue
            out={}
            for step,net in train(data,seed,arm):
                out.update({f'{step}-{k}':v.detach().numpy().copy() for k,v in net.state_dict().items()})
            assert all(np.isfinite(v).all() for v in out.values())
            tmp=path.with_suffix('.part.npz')
            np.savez(tmp,**out)
            tmp.replace(path)
            print(arm,seed,flush=True)


def at(folder,seed,arm,step):
    net=Judge(arm)
    with np.load(Path(folder)/arm/f'{seed}.npz',allow_pickle=False) as state:
        net.load_state_dict({k:torch.as_tensor(state[f'{step}-{k}']) for k in net.state_dict()})
    return net.eval()


def test(folder):
    data=Cases(load(folder),LEARN)
    for arm in ARMS:
        net=Judge(arm)
        g=np.random.default_rng(54)
        batch=feed(data,g,arm)
        loss=net.loss(batch,g.uniform(size=BATCH))
        loss.backward()
        assert torch.isfinite(loss)
        x=torch.as_tensor(data.take(data.q[:512])[0])
        h=net.represent(x)
        assert torch.allclose(net.gap(h),-net.gap(h.flip(1)))
        assert torch.equal(net.fullscore(h),net.fullscore(h.flip(1)))
        if arm not in ('pair','panel'):
            assert torch.allclose(net.gap(h),net.price(h).squeeze(-1).diff(dim=1).neg().squeeze(1),atol=1e-6)
    print('Ten objectives, symmetric responses, antisymmetric gaps and gradients passed.')


if __name__=='__main__':
    if len(sys.argv)==2:
        test(sys.argv[1])
    else:
        run(sys.argv[1],int(sys.argv[2]))
