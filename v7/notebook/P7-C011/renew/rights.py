"""Exact two-job demonstration. Compare both permitted menus at every second appointment."""
from fractions import Fraction as Q


def witness(N):
    grid=[Q(i,N) for i in range(N+1)]
    def loss(a,b):
        return (b-(Q(1,10)+Q(3,5)*a))**2/16
    second={a:min(grid,key=lambda b:loss(a,b)) for a in grid}
    assert all(sum(loss(a,b)==loss(a,second[a]) for b in grid)==1 for a in grid)
    v=[(loss(0,b)+loss(0,second[b]),b,second[b]) for b in grid]
    low,runner=sorted(v)[:2]
    assert low[0]<runner[0]
    return low,(loss(0,second[0]),second[0])


if __name__=='__main__':
    (coarse,a,b),x=witness(8)
    (fine,c,d),y=witness(32)
    assert (a,b,c,d)==(Q(1,8),Q(1,8),Q(1,16),Q(1,8))
    assert fine-coarse==Q(1,20480)
    assert y[0]<x[0]
    print('First and second announcements, coarse and fine:',a,b,c,d)
    print('Coarse saving on two jobs',fine-coarse,'fine saving on a single job',x[0]-y[0])



def outside(drop):
    grid=[Q(i,7) for i in range(8) if i!=drop]
    past={a:() for a in grid}
    margin=[]
    for h in range(3):
        old=past.copy()
        for a in grid:
            target=Q(19,100)+Q(62,100)*a
            paths=[(b,)+old[b] for b in grid]
            test=sorted((sum((b-target)**2/16 for b in path),path) for path in paths)
            margin.append(test[1][0]-test[0][0])
            past[a]=test[0][1]
            if not a:owner=test[0][0]
    assert min(margin)>0
    return owner,tuple(int(a*7) for a in past[Q(0)])


if __name__=='__main__':
    a,path=outside(None)
    b,changed=outside(3)
    assert path==(1,1,2) and changed==(1,2,2)
    assert b-a==Q(17,39200)
    print('Cost of losing the always unused share:',b-a)
