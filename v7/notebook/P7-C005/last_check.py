"""Unpadded-board recursion with explicit chance node versus envelope solver."""
from last_claim import *


def options(b,p):
    for i,j in zip(*np.where(b==0)):
        turns=[]
        for a in (-1,0,1):
            for c in (-1,0,1):
                if a==c==0:
                    continue
                x,y=i+a,j+c
                line=[]
                while 0<=x<8 and 0<=y<8 and b[x,y]==-p:
                    line.append((x,y))
                    x+=a
                    y+=c
                if line and 0<=x<8 and 0<=y<8 and b[x,y]==p:
                    turns.extend(line)
        if turns:
            yield (i,j),turns


def simple(b,p,end,r,previous=False,root=False):
    ordinary=[]
    special=None
    for act,line in options(b,p):
        z=b.copy()
        for index in [act,*line]:
            z[index]=p
        if act==end:
            yes=simple(z,-p,None,r)
            z[act]=-p
            no=simple(z,-p,None,r)
            special=tuple(r*a+(1-r)*c for a,c in zip(yes,no))
        else:
            ordinary.append(simple(z,-p,end,r))
    if root:
        return tuple(v-max(row[q] for row in ordinary) for q,v in enumerate(special))
    if special is not None:
        ordinary.append(special)
    if ordinary:
        return tuple((max if p==1 else min)(a) for a in zip(*ordinary))
    if not previous:
        return simple(b,-p,end,r,True)
    u=int(b[1:-1,1:-1].sum())
    return u,-u


def check():
    example=(((START,5,-10),(F(3,5),-1,0)),((START,-1,0),(F(2,5),-5,10)))
    s,r=solution(example,HALF)
    assert (s['early'],s['access'],s['mixed'],s['point'],s['later'])==(F(4,5),F(5,4),2,0,0)
    assert not r
    a,b=boards(16,739171,4)
    for z,tag in zip(a,b):
        bids=solve(model(z))
        for p in [START,F(1,7),HALF,F(9,11),END]:
            s=simple(z.reshape(10,10)[1:-1,1:-1],1,divmod(int(tag[1])-11,10),p,root=True)
            assert s==tuple(at(f,p) for f in bids)
    # Point comparisons at, and strictly between, every switch including passes.
    for left in [4,5,6,7]:
        a,b=boards(96,38470+left,left)
        for root in a:
            nodes=model(root)
            bids=solve(nodes)
            crossings=sorted(set([END,*(x for f in bids for x,_,_ in f)]))
            mids=[(x+y)/2 for x,y in zip(crossings,crossings[1:])]
            for t in crossings+mids:
                c,o,_=point(nodes,t.numerator,t.denominator)
                assert tuple(at(f,t)*t.denominator for f in bids)==tuple(c-o)
            solution(bids,HALF)
    print('analytical example, direct recursion and independent point checks passed')


if __name__=='__main__':
    check()
