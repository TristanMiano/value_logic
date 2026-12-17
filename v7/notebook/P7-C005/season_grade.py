"""Coordinate convergence and public uses of the same intermediate evaluations."""
from pathlib import Path
import sys
import numpy as np
from collections import defaultdict
from season_eval import ID,FIGHTS,F,PAIRS,NAMES,NATIONS,SHAPES,PICKS,pair,WINDOW
from seasons import SAVE
from book import grade,table

P=('more','less','drift','common','learn','instruct')
SECTS=('total','frame','core','rim','stable','heart')
assert P==NATIONS


def outcomes(z,h):
    # (units, 2 settlements, candidates, 2 orientations, games, regions)
    assert z.shape[1]==2 and z.shape[-3:]==(2,FIGHTS,F)
    y=z.mean(4)*np.array([1.,-1.])[None,None,None,:,None]
    return dict(total=y[...,4:].sum(-1)/36.,frame=y[...,4:7].sum(-1)/20.,
                core=y[...,7:].sum(-1)/16.,rim=y[...,:4].sum(-1)/(28,24,16)[h],
                stable=y[...,h]/(4,8,8)[h],heart=y[...,-1]/4.)


def records(work):
    games=[]
    users=[]
    for i in ID:
        with np.load(work/'invasion'/f'{i}.npz') as a:
            assert tuple(a['picks'])==PICKS
            games.append(a['games'])
            users.append(a['single'])
    return np.stack(games),np.stack(users)


def scan(h,q,menu,agents,tests,out,previous):
    design=q['design']
    raw=q['raw']
    rank=q['rank']
    live=design[:,:,:,h:]
    flags=q['flags'][:,:,:,-WINDOW:].mean((1,3))
    inside=outcomes(menu,h)
    each=outcomes(agents,h)
    assert design.shape==(PAIRS,2,len(P),F)
    for j,name in enumerate(P):
        w=design[:,:,j]
        x=w.mean((0,1))
        u=raw[:,:,j].mean((0,1))
        use=q['student'][:,:,j]
        sim=(w[:,0]*w[:,1]).sum(1)
        hit=(rank[:,:,j]==h)
        rms=np.linalg.norm(w,axis=-1)
        # Common has identical readings. The orientation contrast
        # vanishes identically, so do not break its artificial ties.
        r=rank[:,:,j] if j!=3 else np.abs(raw[:,:,j,h:]).argmax(-1)+h
        a=(r==h)
        out['systems'].append(dict(court=h,league=name,oriented=x[h],weight=u[h],
            up=use[:,:,0,h].mean(),down=use[:,:,1,h].mean(),reversed=flags[:,j].mean(),
            mean_length=rms.mean(),agreement=sim.mean(),hit=a.mean(),both=(a[:,0]&a[:,1]).mean(),
            equal=(r[:,0]==r[:,1]).mean(),immigrants=q['founders'][:,:,j].mean()))
        for z,key in enumerate(NAMES):
            out['location'].append(dict(court=h,league=name,site=key,live=int(z>=h),
                oriented=x[z],weight=u[z],up=use[:,:,0,z].mean(),down=use[:,:,1,z].mean(),
                high=(r==z).mean(),sd=w[:,:,z].std(ddof=1)))
        for t in SAVE:
            out['history'].append(dict(court=h,league=name,generation=t,
                oriented=q['endpoint'][:,:,j,t].mean(),reversed=q['flags'][:,:,j,t].mean(),
                original=q['policy'][:,:,j,t,h].mean()))
    for mode,names,values in [('average',PICKS,inside),('one',P,each)]:
        for j,name in enumerate(names):
            for k,d in enumerate(('more','less')):
                out['play'].append(dict(court=h,style=mode,course=name,client=d,
                         **{f:x[:,:,j,k].mean() for f,x in values.items()}))
    def add(tag,v,target=0.):
        tests.append((f'h{h}_'+tag,v,'>',target))
    def chosen(key):
        j=P.index(key)
        return (rank[:,:,j]==h).all(1).astype(float)
    for j,cut in [(0,.10),(1,.10),(5,.15),(4,.05)]:
        name=P[j]
        p=live[:,:,j].mean(1)
        add(name,p[:,0],cut)
        add('rest_'+name,p[:,0]-p[:,1:4-h].mean(1))
        if j>=4:
            add('replicate_'+name,chosen(name)-chosen('drift'))
            if h:
                old=previous[:,:,j,h].mean(1)
                add('move_'+name,p[:,0]-old,.08 if j==4 else .15)
    add('common',raw[:,:,3,h].mean(1))
    add('read',flags[:,4],.55)
    add('compass',(design[:,:,5,h]-design[:,:,4,h]).mean(1))
    opposite=-(raw[:,:,0]*raw[:,:,1]).sum(-1).mean(1)
    add('opposite',opposite)
    def reward(tag,term='total'):
        return inside[term][:,:,PICKS.index(tag)].mean((1,2))
    def gain(j,other,metric='total'):
        return reward(j,metric)-reward(other,metric)
    for k,t,edge in [('instruct','common',.06),('learn','common',.03),('instruct','learn',0.),
                    ('instruct','drift',.06),('more','drift',0.),('less','drift',0.)]:
        add(k+'_vs_'+t,gain(k,t),edge)
    for name in ('instruct','learn'):
        add('remove_'+name,gain(name,name+'_no'),.015)
    add('heart',gain('instruct_heart','instruct_no'))
    for key in ('frame','core'):
        add(key,gain('instruct','instruct_no',key))
    if h:
        add('local',gain('instruct','lo'),.03)
    for b,i in enumerate(ID):
        out['directions'].append(dict(court=h,index=i,negative_dot=opposite[b],
                both=(rank[b,:,0]==h).astype(int)@(rank[b,:,1]==h).astype(int),
                both_twice=int((rank[b,:,:2]==h).all()),
                first=raw[b,:,0,h].mean(),second=raw[b,:,1,h].mean()))
    return design


def main(work):
    games,users=records(work)
    tests=[]
    out=defaultdict(list)
    old=None
    for h in SHAPES:
        rows=[pair(work,h,i) for i in ID]
        q={k:np.stack([r[k] for r in rows]) for k in rows[0] if k not in ('sample','read','access')}
        old=scan(h,q,games[:,h],users[:,h],tests,out,old)
    assert len(tests)==81
    for k,v in out.items():
        table(work,'season_'+k,v)
    grade(work,'season_tests',tests,ID)


if __name__=='__main__':
    main(Path(sys.argv[1]))
