"""Matched budgets for same-letter versus mixed reversals, and first experiments past training depth."""
from certain_panel import evaluate,panel
from certain import *
from pathlib import Path
import sys

SCHOOLS=['before','same','mixed','sameone','mixedone']
SEEDLIST=range(74400,74432)
INTRO=torch.tensor([[0,1,j] for j in range(6,10)])
MAX_D=9


def program(g,school):
    w,l,k,r=generate(g,'both')
    i=torch.arange(N)
    dates=torch.arange(7)[None,:]
    mask=dates<l[:,None]
    first=(((w==F)|(w==R))&mask).long().argmax(1)
    mark=((w>=6)&mask).long().argmax(1)
    available=(((w==F)|(w==R))&mask).any(1)&(mark>first)&(l>2)
    select=available & (torch.rand(N,generator=g)<.3)
    # Of the 8% with a preceding toggle, select 5/6 * .3 in expectation.
    extra=torch.rand(N,7,generator=g).masked_fill(~mask|(dates==first[:,None])|(dates==mark[:,None]),2.)
    ix=torch.stack([first,mark,extra.argmin(1)],1).sort(1)[0]
    u,v=w[i,first],w[i,mark]
    suffix=F+R-u if school.startswith('mixed') else u
    edits=torch.stack([u,v,u] if school=='before' else [v,u,suffix],1)
    w[i[select,None],ix[select]]=edits[select]
    return w,l,k,r


def fit_extended(seed,school):
    torch.manual_seed(seed)
    g=torch.Generator().manual_seed(seed+127390)
    net=Customers()
    opt=torch.optim.Adam(net.parameters(),lr=.006)
    for step in range(5000):
        w,l,k,r=program(g,school)
        h=net.receive(w)[torch.arange(N),l-1]
        b,u=markov(w,l)
        score=b+u*(1 if school.endswith('one') else 1-2*r)
        pred=net.answer(h,k)[torch.arange(N),r]
        loss=nn.functional.binary_cross_entropy_with_logits(pred,(score>k).float())
        opt.zero_grad(set_to_none=True)
        loss.backward()
        opt.step()
    return net.eval()


@torch.no_grad()
def tree(net,school,depth=MAX_D):
    # All 4 x 2^d branches, never intervening on a file. Append one of F,R each step.
    h=net.receive(INTRO)[:,-1]
    proof=INTRO[:,-1]<8
    yes=INTRO[:,-1]%2==0
    rates=[]
    for d in range(depth+1):
        z=net.sweep(h)
        correct=z[:,0]==yes[:,None]
        sec=yes if school.endswith('one') else yes^~proof
        right=(z[:,1]==sec[:,None]).all(1)
        ok=correct.all(1)
        rates.append([float(x.float().mean()) for x in
                     [correct,ok,ok&right,ok[proof],ok[~proof],correct[:,8]]])
        if d<depth:
            fs=torch.arange(2*len(h))%2==0
            proof=proof.repeat_interleave(2)
            yes=yes.repeat_interleave(2)^(proof==fs)
            w=torch.where(fs,F,R)
            h=net.gru(EYE[w,None,:],h.repeat_interleave(2,0).unsqueeze(0))[0][:,0]
    return np.asarray(rates)


def check():
    count=0
    for seed in range(20):
        pairs=[]
        for school in SCHOOLS:
            data=program(torch.Generator().manual_seed(seed),school)
            w,l,k,r=data
            mark=(w>=6)
            f=((w==F)|(w==R))
            fs=(f&(mark.cumsum(1)>0)).sum(1)
            multiple=fs>1
            assert (fs<3).all() and (mark.sum(1)<=1).all()
            assert torch.equal((w==F).any(1)&(w==R).any(1),multiple&school.startswith('mixed'))
            if school=='before':
                assert not multiple.any()
            if school=='same':
                count+=int(multiple.sum())
            pairs.append((l,k,r,f.sum(1),mark.sum(1)))
        assert all(torch.equal(a,b) for values in pairs for a,b in zip(pairs[0],values))
    print('Double assignments',count,'in',20*N,'matched jobs.')
    assert count>15
    for sc in SCHOOLS:
        rates=tree(Customers(),sc)
        assert np.isfinite(rates).all()
        assert rates.shape==(MAX_D+1,6)
    print('Support, payee matching, tree and intervention checks passed.')


if __name__=='__main__':
    check()
