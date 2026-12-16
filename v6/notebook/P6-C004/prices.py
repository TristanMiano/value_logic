"""Independent questions for unfinished boards. See dictionary in report."""
from itertools import combinations
import numpy as np
from game import LINES,Game


def offers(g):
    prices={}
    facts={}
    m,d,r=g.mc.T
    a,b=g.pair.T
    add=prices.update
    add(mix_M=a,mix_R=b,mix_draw=1-a-b,mix_diff=a-b,
        random_M=m,random_R=r,random_draw=d,random_diff=m-r,
        force_M=g.force==1,force_R=g.force==-1,force_draw=g.force==0,force_diff=g.force,
        last=g.last,random_X=np.where(g.mover>0,m,r),random_O=np.where(g.mover>0,r,m),
        mix_X=np.where(g.mover>0,a,b),mix_O=np.where(g.mover>0,b,a),
        force_X=g.force*g.mover==1,force_O=g.force*g.mover==-1)
    # Optimal pursuit of own win against uniformly random replies, draws pay zero.
    best=(g.force==1).astype(float)
    weak=np.zeros_like(best)
    # t is absolute remaining moves until termination.
    duration=np.zeros_like(best)
    # If the eventual winner has two lines, either line ticket pays.
    final=((g.rel[:,LINES]==1).all(2)).astype(float)
    now=np.zeros_like(final)
    later=np.zeros_like(final)
    now[g.terminal]=final[g.terminal]
    for i in g.order[::-1]:
        k=g.kids[i]
        best[i]=weak[k].mean()
        weak[i]=best[k].max()
        duration[i]=1+duration[k].mean()
        now[i]=later[k].mean(0)
        later[i]=now[k].mean(0)
    add(exploit_M=best,exploit_R=weak,fee_moves=duration)
    colprefix=len(prices)
    facts.update(ply=g.ply,X_moved=g.mover==1)
    live=g.live
    for j in range(9):
        for tag,v in [('M',1),('R',-1),('empty',0)]:
            facts[f'{tag}.cell{j}']=g.rel[:,j]==v
    for j,row in enumerate(LINES):
        for tag,v in [('M',1),('R',-1),('empty',0)]:
            facts[f'{tag}.count{j}']=(g.rel[:,row]==v).sum(1)
    for name,v,final_claim in [('M',1,now),('R',-1,later)]:
        board=g.rel*v
        own=(board[:,LINES]==1).sum(2)
        foe=(board[:,LINES]==-1).sum(2)
        free=(foe==0)
        threat=free&(own==2)
        f=free*2.**(own-3)
        for j in range(8):
            for kind,q in [('claim',final_claim),('lottery',f),('option',threat),
                           ('investment',free*own/3),('open',free)]:
                prices[f'{name}.{kind}{j}']=q[:,j]
        actions=np.zeros((len(board),9),bool)
        for j,row in enumerate(LINES):
            actions[:,row]|=threat[:,j,None]&(board[:,row]==0)
        for j in range(9):
            prices[f'{name}.win_at{j}']=actions[:,j]
            if v<0:
                # A right to the actual next move at this cell, with no play if occupied.
                idx=g.children[:,j]
                prices[f'R.forced_at{j}']=(idx>=0)*(g.force[idx]==1)
                prices[f'R.random_at{j}']=(idx>=0)*g.mc[idx,0]
        cnt=actions.sum(1)
        prices[f'{name}.can_win']=cnt>0
        prices[f'{name}.fork']=cnt>=2
        prices[f'{name}.forced_block']=cnt==1
        prices[f'{name}.many']=cnt
        prices[f'{name}.line_rights']=free.sum(1)
        prices[f'{name}.bundle']=f.sum(1)
        prices[f'{name}.best_line']=f.max(1)
    return (list(prices),np.asarray(list(prices.values()),float).T,
            list(facts),np.asarray(list(facts.values()),float).T,colprefix)


def siblings(g,part,ongoing=True):
    x=[]
    for i in g.order:
        k=g.kids[i]
        m=g.part[k]==part
        if ongoing:
            m&=~g.terminal[k]
        x.extend((i,a,b) for a,b in combinations(k[m],2))
    return np.asarray(x).T


def menus(g):
    parents=[]
    for i in g.order:
        idx=g.kids[i]
        if len(idx)>1 and (g.part[idx]==2).all():
            parents.append(i)
    return parents


if __name__=='__main__':
    g=Game()
    p,v,f,q,k=offers(g)
    print(len(p),len(f),k,v.shape,siblings(g,2).shape,len(menus(g)))
    assert np.max(abs(g.score-v[:,3]))<1e-12
    for i,key in enumerate(p):
        if 'claim' in key:
            assert (v[:,i]<=g.mc[:,0 if key[0]=='M' else 2]+1e-10).all()
    for j in g.live:
        assert (g.force[j]==-1) or not v[j,p.index('R.can_win')]
