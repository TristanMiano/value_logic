"""Test draw semantics on and off the training game. No policy labels used as inputs."""
from tree import Game,leaf,search,run,choose
import numpy as np


def transfer(g):
    # One column per imposed early draw. Values at each potential starting position.
    n=len(g.live)
    idx=np.arange(n)
    bad=np.zeros((3,n),int)  # wrong scores, suboptimal moves, changed true values
    shape=(len(g.ply),n)
    truth=np.zeros(shape,np.int8)  # from X's perspective
    a,b,s,t,u,v=np.zeros((6,)+shape,bool)
    terms=np.flatnonzero(g.terminal)
    for i in terms:
        # Direct winner calculation using absolute board marks.
        board=g.board[i].reshape(3,3)
        totals=np.r_[board.sum(0),board.sum(1),board.trace(),np.fliplr(board).trace()]
        winner=int(3 in totals)-int(-3 in totals)
        truth[i]=winner
        a[i]=s[i]=u[i]=bool(winner)
    first=True
    for i in g.order[::-1]:
        k=g.kids[i]
        m=g.mover[i]
        truth[i]=(np.max if m==-1 else np.min)(truth[k],axis=0)
        # Previous mover's outright win, next player's outright win.
        u[i]=v[k].all(0)
        v[i]=u[k].any(0)
        # Fitted thresholds with standard or repaired boundary.
        a[i]=~a[k].any(0)
        b[i]=~b[k].all(0)
        s[i]=~s[k].any(0)
        t[i]=~t[k].all(0)
        score=a[k].astype(np.int8)-b[k]
        choice=k[score.argmax(0)]
        # g.live indexed 1..4519 in the live list, not necessarily contiguous ids.
        if i:
            j=g.live.searchsorted(i)
            assert g.live[j]==i
            truth[i,j]=0
            a[i,j]=b[i,j]=u[i,j]=v[i,j]=False
            s[i,j]=t[i,j]=m==-1
        y=truth[i]*m
        assert np.array_equal(u[i],y==1) and np.array_equal(v[i],y==-1)
        assert np.array_equal(s[i],(y==1)|((y==0)&(m==-1)))
        assert np.array_equal(t[i],(y==-1)|((y==0)&(m==-1)))
        bad[0]+=a[i].astype(np.int8)-b[i]!=y
        miss=(truth[choice,idx]!=truth[i])&(g.live!=i)
        bad[1]+=miss
        bad[2]+=(y!=g.force[i])&(g.live!=i)
        if first and miss.any():
            j=np.flatnonzero(miss)[0]
            print('new draw',g.show(g.live[j]),'at',g.show(i),'children, predicted, true',
                  [(g.show(l),int(p),int(-m*truth[l,j])) for l,p in zip(k,score[:,j])])
            first=False
    for m in (1,-1):
        r=bad[:,g.mover[g.live]==m]
        print('after',m,r.shape[1],'affected variants',np.count_nonzero(r,axis=1),
              'total errors, misses, true changes elsewhere',r.sum(1))
        if m==1:
            assert not r[:2].any()
    assert bad[1].any()


if __name__=='__main__':
    g=Game()
    y=leaf(g)
    keep={}
    w,flags=search(g,y,lambda d,x:keep.update({d:choose(x)}))
    assert keep[3]==(-1,0,0,1,0,-1,1,0)
    assert (w==[0,1,-1,1,1,0,0,0]).all(1).any()
    print('draws and codes',sum(g.force==0))
    for row,f in zip(w,flags):
        z=run(g,y,row)
        high=(g.force==0)&(g.mover==-1)&f
        assert np.array_equal(z,np.column_stack([(g.force==1)|high,(g.force==-1)|high]))
    print('all settings checked, canonical, alternating',len(w),sum(~flags),sum(flags))
    transfer(g)
