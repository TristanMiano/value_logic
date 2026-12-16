"""Natural language of orders. No belief targets, no recurrence-aligned architecture."""
import math
import torch
from torch import nn
import numpy as np

torch.set_num_threads(1)
P = torch.arange(16)-7.5
LN2 = math.log(2)
F,R,C,D = 4,5,6,7
SPLIT,PAIRS,JOINT,FACT,OTHER = range(5)
NAMES=['separate','repeat','joint','event','reverse']
CHECKS=(0,400,1600,4000)
EYE = torch.eye(8)


def trace(words,role):
    n,l=words.shape
    b=torch.zeros(n,dtype=torch.float32)
    u=b.clone()
    out=[]
    # Values beyond 20 indicate certificates. No word tested has length above 14.
    for tok in words.T:
        b=b+(tok==0).float()-(tok==1).float()
        u=u+(tok==2).float()-(tok==3).float()
        f,r=tok==F,tok==R
        if role==JOINT:
            f,r=f|r,f|r
        b=torch.where(f,-b,b)
        u=torch.where(r,-u,u)
        b=torch.where(tok==C,64.,torch.where(tok==D,-64.,b))
        out.append(torch.stack([b,u],1))
    return torch.stack(out,1)


def pair(words,role):
    return trace(words,role)[:,-1]


def coeff(role):
    return -1 if role==OTHER else 0 if role==FACT else 1


class Buyer(nn.Module):
    def __init__(self,h=12):
        super().__init__()
        self.gru=nn.GRU(8,h,batch_first=True)
        self.quote=nn.Sequential(nn.Linear(h+1,16),nn.ReLU(),nn.Linear(16,1))

    def receive(self,w):
        return self.gru(EYE[w])[0]

    def answer(self,h,k):
        return self.quote(torch.cat((h,(k/4).unsqueeze(-1)),-1)).squeeze(-1)

    def survey(self,h):
        return self.answer(h[:,None,:].expand(-1,len(P),-1),P[None,:].expand(len(h),-1))>0


def training(g,role,n=96):
    w=torch.randint(4,(n,7),generator=g)
    length=torch.randint(2,8,(n,),generator=g)
    first=torch.floor(torch.rand(n,generator=g)*length).long()
    second=(first+1+torch.floor(torch.rand(n,generator=g)*(length-1)).long())%length
    i=torch.arange(n)
    kind=torch.randint(20,(n,),generator=g)
    flip=F+torch.randint(2,(n,),generator=g)
    cert=C+torch.randint(2,(n,),generator=g)
    # 20% certificate. Expected .6 reversals per episode in both schedules.
    # The repeat school sees only equal reversal pairs.
    w[i,first]=torch.where(kind<4,cert,torch.where(kind<(13 if role==PAIRS else 16),flip,w[i,first]))
    if role==PAIRS:
        w[i,second]=torch.where((kind>=10)&(kind<13),flip,w[i,second])
    price=P[torch.randint(len(P),(n,),generator=g)]
    return w,length,price


def fit(seed,role,h=12,checks=CHECKS):
    torch.manual_seed(seed)
    gen=torch.Generator().manual_seed(seed+116200)
    model=Buyer(h)
    opt=torch.optim.Adam(model.parameters(),lr=.006)
    for step in range(checks[-1]+1):
        if step in checks:
            yield step,model.eval()
            model.train()
        if step==checks[-1]:
            break
        w,l,k=training(gen,role)
        idx=torch.arange(len(w)),l-1
        b,u=trace(w,role)[idx].unbind(1)
        y=(b+coeff(role)*u>k).float()
        logits=model.answer(model.receive(w)[idx],k)
        loss=nn.functional.binary_cross_entropy_with_logits(logits,y)
        opt.zero_grad(set_to_none=True)
        loss.backward()
        opt.step()


def enumerate_prob(word,role):
    # Direct filtering by the two original possible worlds.
    weights=[.5,.5]
    live=[0,1]
    for w in word:
        if w==F or (w==R and role==JOINT):
            live=[1-x for x in live]
        elif w in [0,1,C,D]:
            for i in range(2):
                yes=w in [0,C]
                right=live[i]==yes
                weights[i]*=float(right) if w>=C else (2/3 if right else 1/3)
    return sum(w*z for w,z in zip(weights,live))/sum(weights)


def check():
    data=[]
    for role in range(len(NAMES)):
        g=torch.Generator().manual_seed(34)
        w,l,k=training(g,role,n=8192)
        active=torch.arange(7)[None,:]<l[:,None]
        ncert=((w>=C)&active).sum(1)
        flips=(((w==F)|(w==R))&active).sum(1)
        assert (ncert<=1).all() and (ncert*flips==0).all()
        assert flips.max()==(2 if role==PAIRS else 1)
        assert not (((w==F)&active).any(1) & ((w==R)&active).any(1)).any()
        assert abs(flips.float().mean()-.6)<.024
        b,u=trace(w,role)[torch.arange(len(w)),l-1].unbind(1)
        y=torch.sigmoid(LN2*b)-torch.sigmoid(LN2*(k-coeff(role)*u))
        assert ((y>0)==(b+coeff(role)*u>k)).all()
        assert np.allclose(torch.sigmoid(b[:500]*LN2),[enumerate_prob(z[:j],role) for z,j in
                              zip(w[:500].tolist(),l[:500].tolist())],atol=1e-6)
        if role!=PAIRS:
            data.append(w)
    assert all(torch.equal(w,data[0]) for w in data)
    print('Price sign, matched roles, school and enumeration checks passed.')


if __name__=='__main__':
    check()
