"""Decision transfer, representation stability and cost of reusing a frozen reader."""
import sys,time
from pathlib import Path
import numpy as np
from tutors import (NAMES,NS,FIRST,HEADS,TIMES,WIDTHS,ROLES,train,tensor,targets,path,DEVICE,
                    N,MAP,START,MAIN,RIVAL,TOTAL,NEW,costs)
from banks import inspect,JOBS
from learn import ridge,diff
from stability import moments,cka,compare
import torch

C=len(NAMES)
LAYERS=3
DEV=2*N
ANCHOR=3*N
FOREIGN=7


def fraction(pred,truth):
    # Amount above coin divided by maximum over coin for each task, then average tasks.
    a=torch.sign(pred)*truth
    d=truth.abs().mean(-2)
    return a.mean(-2)/d.clamp_min(1.e-9)


def outcomes(pred,t):
    return .5*(torch.sign(pred)*t).mean(-2)


def summary(pred,t):
    return fraction(pred,t).mean(-1)


def rotate(moment):
    return tuple(a.roll(-FOREIGN,0) for a in moment)


def accuracy(net,payload,school,index):
    # Scalar teachers each have one output and an arbitrary scale.
    a,b,c=targets(payload,index,school)
    z=diff(net)
    actual=tensor(a[:,:,0]-a[:,:,1]).unsqueeze(-1)
    multi=diff(tensor(b))
    return torch.cat([summary(z[:NS,:,:1],actual),summary(z[NS:FIRST,:,2:4],multi[:,2:4]),
                      summary(z[FIRST:-2,:,2:4],diff(tensor(c))),
                      summary(z[-2:],multi)])


def user_data(work,n,i):
    with np.load(path(work,n,i)/'users.npz') as f:
        t=diff(tensor(costs(f['v'])))
        return dict(t=t,v=f['v'],aux=f['aux'],tally=f['tally'],features=f['features'])


def readout(hidden,t,query):
    x=diff(hidden)
    y=t[query]
    train=x[:,:N]
    test=x[:,query]
    pred,w=ridge(train,t[:N],test,want_beta=True)
    pos=moments(hidden[:,query,0])
    movement=moments(test)
    payoff=outcomes(pred,y)
    grade=fraction(pred,y)
    return dict(pos=pos,move=movement,z=x,w=w,s=pred,raw=payoff,grade=grade)


def align(source,other,truth,query):
    # Can the same reader be sent intact, or translated on 512 unlabeled pairs?
    x,z=source['z'],other['z']
    inp=z[:,query]
    anchor=slice(ANCHOR,START)
    translated=ridge(z[:,anchor],x[:,anchor],inp)
    unadapted=inp@source['w']
    new=translated@source['w']
    old=source['s']
    return torch.stack([summary(unadapted,truth),summary(new,truth),
                        compare(new,old).mean((1,2)),compare(unadapted,old).mean((1,2))],1)


def layer_compare(a,b,t,q,p,extra):
    label=t[q]
    heavy=label.abs().topk(len(label)//4,dim=0,sorted=False)[1]
    score=compare(a['s'],b['s'])
    important=score.gather(1,heavy.unsqueeze(0).expand(C,-1,-1)).mean((1,2))
    pc=cka(a['pos'],b['pos'])
    mc=cka(a['move'],b['move'])
    agree=score.mean((1,2))
    passed=(pc>=.75)&(mc>=.75)&(agree>=.80)
    out=dict(board=pc,move=mc,agree=agree,important=important,
             passed=passed.float(),rms=(a['grade']-b['grade']).square().mean(1).sqrt(),
             change=(a['grade']-b['grade']).abs().mean(1),
             net=((a['grade']+b['grade'])*.5).mean(1))
    if extra:
        # Different teachers share no training data and neither uses the other model.
        # The reference is a fixed derangement of the teacher menu.
        cross=compare(a['s'],b['s'].roll(-FOREIGN,0)).mean((1,2))
        un,al,repl,same=(.5*align(a,b,label,q)+.5*align(b,a,label,q)).unbind(1)
        secondary=ridge(b['z'][:,N:DEV],t[N:DEV],b['z'][:,q])
        held=compare(a['s'],secondary)
        perm=cka(a['move'],moments(b['z'][:,q][:,p]))
        out.update(different=cross,other_board=cka(a['pos'],rotate(b['pos'])),
                   other_move=cka(a['move'],rotate(b['move'])),scrambled=perm,
                   next_student=held.mean((1,2)),own_new=compare(b['s'],secondary).mean((1,2)),
                   independent_utility=summary(secondary,label),
                   raw_swap=un,calibrated=al,swap_match=same,mapped_match=repl,
                   effective_rank=.5*(a['move'][3]+b['move'][3]))
    return out


def evaluate(banks,data,index,role,n):
    t=data['t']
    out={}
    for split,q in [('usual',slice(START,RIVAL)),('further',slice(RIVAL,TOTAL))]:
        if split=='further' and role!='b':
            continue
        p=torch.as_tensor(np.random.default_rng([903,n,index]).permutation(len(t[q])),device=DEVICE)
        a,b=banks
        name=split+'_'
        if role=='b':
            z=[accuracy(pack[0][:,q],dict(v=data['v'][q],aux=data['aux'][q],tally=data['tally'][q]),
                        'a' if j==0 else 'b',index+3010) for j,pack in enumerate(banks)]
            out[name+'competence']=torch.stack(z)
            va,vb=[diff(pack[0][:,q]) for pack in banks]
            out[name+'output']=torch.cat([
                 compare(va[:NS,...,0],vb[:NS,...,0]).mean(1),
                 compare(va[NS:-2,:,2:4],vb[NS:-2,:,2:4]).mean((1,2)),
                 compare(va[-2:],vb[-2:]).mean((1,2))])
        rows=[]
        for j in range(1,LAYERS+1):
            l=readout(a[j],t,q)
            r=readout(b[j],t,q)
            row=layer_compare(l,r,t,q,p,role=='b')
            if role=='b':
                row.update(raw=torch.stack([l['raw'],r['raw']],1),
                           task=torch.stack([l['grade'],r['grade']],1),
                           by_goal=compare(l['s'],r['s']).mean(1))
                if split=='usual':
                    def trial(z):
                        return outcomes(z['z'][:,DEV:ANCHOR]@z['w'],t[DEV:ANCHOR])
                    row['trial']=torch.stack([trial(l),trial(r)],1)
            rows.append(row)
        for k in rows[0]:
            out[name+k]=torch.stack([z[k] for z in rows])
        if role=='b':
            out[name+'oracle']=t[q].abs().mean(0)*.5
            if split=='usual':
                out[name+'trial_limit']=t[DEV:ANCHOR].abs().mean(0)*.5
    return out


def plain(data):
    # direct ridge with identical examples. Also random initialized layers.
    t=data['t']
    x=tensor(data['features'])
    u=x[:N].reshape(-1,x.shape[-1])
    z=diff((x-u.mean(0))/u.std(0,unbiased=False).clamp_min(.1))
    out={}
    for name,q in [('usual',slice(START,RIVAL)),('further',slice(RIVAL,TOTAL))]:
        pred=ridge(z[None,:N],t[:N],z[None,q])[0]
        out[name+'_direct']=fraction(pred,t[q])
        out[name+'_direct_pay']=outcomes(pred,t[q])
    return out


def save(dest,parts):
    raw={k:v.detach().cpu().numpy() for k,v in parts.items()}
    invalid=[k for k,v in raw.items() if not np.isfinite(v).all()]
    if invalid:
        raise ValueError((dest,invalid))
    pending=dest.with_suffix('.partial')
    with open(pending,'wb') as f:
        np.savez(f,**raw)
    pending.replace(dest)


def run(work,n,i,width,full=True):
    folder=path(work,n,i)
    roles=ROLES if full else ROLES[:2]
    todo=[role for role in roles[1:] if not (folder/f'profile{width}_{role}.npz').is_file()]
    if not todo:
        return
    print(n,i,width,DEVICE,flush=True)
    start=time.perf_counter()
    data=user_data(work,n,i)
    base=dict(train(work,n,i,width,'a',(0,*TIMES)))
    for role in todo:
        out=plain(data) if role=='b' else {}
        for k,z in train(work,n,i,width,role,(0,*TIMES),role=='b'):
            if role!='b' and k==0:
                continue
            with torch.no_grad():
                info=evaluate([base[k],z],data,i,role,n)
                out.update({str(k)+'_'+key:v for key,v in info.items()})
        save(folder/f'profile{width}_{role}.npz',out)
        print('  ',role,round(time.perf_counter()-start,2),flush=True)


if __name__=='__main__':
    directory=Path(sys.argv[1])
    for j in map(int,sys.argv[2:]):
        n=12 if j>=1000 else 8
        k=j%1000
        for width in WIDTHS:
            run(directory,n,k,width,full=(k<20 or 101<=k<=116))
