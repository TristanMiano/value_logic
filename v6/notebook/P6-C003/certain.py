"""Certainty and overwhelming incentive. Demand from other customers and operation transfer."""
from dual import nn, torch, np, P, F,R, CHECKS
from estimates import ci, boot, wilson

# 0,1 soft evidence. 2,3 commercial. F=4, R=5. 6,7 proof. 8,9 incentive.
EYE=torch.eye(10)
ARMS=['one','two','anchor','both','physical']
SEEDS=range(72200,72232)
STEPS=(0,600,2000,5000)
WORDS=['now','F','R','FF','RR','FR','RF','FRF','RFR','four']
METRICS=['wrong','complete','cents','both','pair rule','rule cents','agreement','sign']
SURE=['certain','incentive']
CROSS=['type','once','double','mixed','triple','all']
N=128

def diverse(arm):
    return arm in ['two','both','physical']


def generate(g,arm):
    w=torch.randint(4,(N,7),generator=g)
    l=torch.randint(2,8,(N,),generator=g)
    a=torch.floor(torch.rand(N,generator=g)*l).long()
    b=(a+1+torch.floor(torch.rand(N,generator=g)*(l-1)).long())%l
    z=torch.randint(100,(N,),generator=g)
    flip=4+torch.randint(2,(N,),generator=g)
    mark=6+torch.randint(4,(N,),generator=g)
    i=torch.arange(N)
    r=torch.randint(2,(N,),generator=g)
    k=P[torch.randint(len(P),(N,),generator=g)]
    # 20% dominant message. Half those episodes include a toggle.
    # 40% ordinary single toggle, 20% ordinary same-kind pair, 20% plain.
    w[i,a]=torch.where(z<20,mark,torch.where(z<80,flip,w[i,a]))
    w[i,b]=torch.where((z>=60)&(z<80),flip,w[i,b])
    bridge=(z<2) & ((arm in ['anchor','both']) | ((arm=='physical')&(flip==F)))
    # Same multiset of tokens across treatments. Toggle after the message only on bridges.
    first=torch.minimum(a,b)
    last=torch.maximum(a,b)
    use=z<10
    w[i,first]=torch.where(use,torch.where(bridge,mark,flip),w[i,first])
    w[i,last]=torch.where(use,torch.where(bridge,flip,mark),w[i,last])
    return w,l,k,r


def markov(w,length=None):
    # Training and evaluation have no more than one dominant message per history.
    n,l=w.shape
    b,u=torch.zeros(n),torch.zeros(n)
    for i,t in enumerate(w.T):
        if length is not None:
            t=torch.where(i<length,t,10)
        b=b+(t==0).float()-(t==1).float()
        u=u+(t==2).float()-(t==3).float()
        b=torch.where(t==F,-b,b)
        u=torch.where(t==R,-u,u)
        b=torch.where(t==6,90.,torch.where(t==7,-90.,b))
        u=torch.where(t==8,32.,torch.where(t==9,-32.,u))
    return b,u


class Customers(nn.Module):
    def __init__(self):
        super().__init__()
        self.gru=nn.GRU(10,16,batch_first=True)
        self.read=nn.Sequential(nn.Linear(17,24),nn.ReLU(),nn.Linear(24,2))

    def receive(self,w):
        return self.gru(EYE[w])[0]

    def answer(self,h,k):
        return self.read(torch.cat((h,k.unsqueeze(-1)/4),-1))

    def sweep(self,h):
        return self.answer(h[:,None,:].expand(-1,16,-1),P[None,:].expand(len(h),-1)).transpose(1,2)>0


def learn(seed,arm):
    torch.manual_seed(seed)
    g=torch.Generator().manual_seed(seed+91370)
    net=Customers()
    opt=torch.optim.Adam(net.parameters(),lr=.006)
    for step in range(STEPS[-1]+1):
        if step in STEPS:
            yield step,net.eval()
            net.train()
        if step==STEPS[-1]:
            break
        w,l,k,r=generate(g,arm)
        h=net.receive(w)[torch.arange(N),l-1]
        b,u=markov(w,l)
        score=b+u*((1-2*r) if diverse(arm) else 1)
        pred=net.answer(h,k)[torch.arange(N),r]
        loss=nn.functional.binary_cross_entropy_with_logits(pred,(score>k).float())
        opt.zero_grad(set_to_none=True)
        loss.backward()
        opt.step()


def check():
    for i in range(30):
        streams=[generate(torch.Generator().manual_seed(490+i),a) for a in ARMS]
        for a,(w,l,k,r) in zip(ARMS,streams):
            base=streams[0][0]
            assert torch.equal(w.sort(1)[0],base.sort(1)[0])
            b,u=markov(w,l)
            current=torch.arange(7)[None,:]<l[:,None]
            has=lambda x: ((w==x)&current).any(1)
            assert not (has(F)&has(R)).any()
            cert=(w>=6)&current
            assert (cert.sum(1)<=1).all()
            later=cert.cumsum(1)>0
            fs=(((w==F)|(w==R))&later&current)
            if a in ['one','two']:
                assert not fs.any()
            if a=='physical':
                assert not (fs&(w==R)).any()
            proof=has(6)|has(7)
            prize=has(8)|has(9)
            assert (b[proof].abs()>75).all() and (u[prize].abs()>20).all()
            assert torch.equal((b+u>k)[proof],(b-u>k)[proof])
            assert torch.equal((b+u>k)[prize],(b-u<k)[prize])
            assert ((b+u>k)==(torch.sigmoid(b.double()*np.log(2))>
                    torch.sigmoid((k-u).double()*np.log(2)))).all()
    print("Episode alignment, likelihoods, customer obligations and exposures pass.")


if __name__=='__main__':
    check()
