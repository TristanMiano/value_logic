"""P7-C010. Is extra teaching by an imperfect judge carried in its tie choices?"""
import sys,time
from pathlib import Path
import numpy as np
from metrics import clients,runset,weights,ridge,torch
from balance import groups,value,KEYS
from stone import table
from teach import MENU

J=MENU.index('win')
C=MENU.index('coin')
A=MENU.index('spread')
D=MENU.index('blind')
REFS=('given','learned','same','repair','reverse','coin','learner','spread','blind',
      'round1','round2','round4','round8','coinsolo','softcoin')


def bid(score,y,n=256):
    return ridge(score[:,None,...,None],y,n)[:,0,0].sign()


def take(score,sense,y,mask=None):
    # Keep signs even if the switch price is infinitesimal.
    u=score.unsqueeze(-1)*sense[:,None,None,:]
    if mask is not None:
        u=u.masked_fill(~mask,-torch.inf)
    p=u.argmax(2,keepdim=True)
    which=torch.gather(y.unsqueeze(0).expand(len(sense),-1,-1,-1),2,p)
    a=(which.squeeze(2)-y.mean(1)).mean(1)
    b=(y.amax(1)-y.mean(1)).mean(0)
    assert b.min()>0.
    return a/b


def jobsense(tru,y):
    return [bid(x,y) for x in tru]


@torch.no_grad()
def cases(root,key,law,w=112,j=1536):
    ps,c,s,names=weights(root,key,w,j)
    assert tuple(names)==MENU
    book=clients(root,key,'pupil')
    train=runset(ps,c,s,book)[1]
    exact=book[-1]
    sign,fitted,other,if_coin=jobsense([exact[:,J],train[:,J],
                         exact[:,C],train[:,C]],book[2])
    probe=clients(root,key,law)
    inp=probe[-1]
    y=probe[2]
    g=runset(ps,c,s,probe)[1]
    a=inp[:,J]
    b=g[:,J]
    # Max/decreasing/constant readings. Ties get the first shuffled site.
    z=a[...,None]*sign[:,None,None,:]
    eligible=z==z.amax(2,keepdim=True)
    flat=take(a,sign,y)
    taught=take(b,fitted,y)
    fixed=take(b,sign,y)
    best=take(b,sign,y,eligible)
    rest=[take(q,sign,y,eligible) for q in (-b,inp[:,C],g[:,C],inp[:,A],inp[:,D])]
    coarse=[take((b*(2**(bits-1))).round(),sign,y,eligible) for bits in (1,2,4,8)]
    values=torch.stack([flat,taught,fixed,best,*rest,*coarse,
                        take(inp[:,C],other,y),take(g[:,C],if_coin,y)])
    strict=(z.amax(2)-z.amin(2))>0
    hard=(eligible.sum(2)==1)
    # How often is the best action identical to the one with strict priority?
    got=(b[...,None]*sign[:,None,None,:]).argmax(2,keepdim=True)
    miss=~eligible.gather(2,got).squeeze(2)
    rows={
        'score':values,
        'change':(fitted!=sign).float(),'flat':(sign==0).float(),
        'live':strict.float().mean(1),'unique':hard.float().mean(1),
        'violation':miss.float().mean(1)
    }
    return {k:v.cpu().numpy().astype(float) for k,v in rows.items()}


def record(root,keys,lawset,widths):
    row=[]
    tally=[]
    bygroup=[]
    for law in lawset:
        for w in widths:
            samples=[]
            for key in keys:
                result=cases(root,key,law,w)
                samples.append(result)
                vals=value(result['score']).mean(1)
                tally.append(dict(domain=law,width=w,key=key,**dict(zip(REFS,vals))))
            agg={k:np.stack([r[k] for r in samples]) for k in result}
            profile=agg.pop('score')
            stake={k:value(v).mean() for k,v in agg.items()}
            row.append(dict(domain=law,width=w,**stake,
                   **dict(zip(REFS,value(profile).mean((0,2))))))
            for i,name in enumerate(('strategy','security','spectacle','territory')):
                x=groups(profile)[...,i].mean((0,2))
                bygroup.append(dict(domain=law,width=w,group=name,**dict(zip(REFS,x))))
            print(law,w,flush=True)
    prefix='new_' if lawset[0]=='new' else ''
    table(root,prefix+'signals',row)
    table(root,prefix+'signals_units',tally)
    table(root,prefix+'signals_jobs',bygroup)


if __name__=='__main__':
    record(Path(sys.argv[1]),KEYS,('new',) if 'new' in sys.argv else ('test','bigger'),(24,112))
