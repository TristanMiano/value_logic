"""Eight finite decision settings. Rewards live on final states.

Moves in a two-player game alternate, including forced moves. The first seat
has sign +1 and receives the prize. A fresh focal player can occupy either seat.
For the last two problems one player acts against nature.
"""
from functools import cache
import numpy as np


NAMES = ("lines", "count", "gravity", "connect", "claims", "bids", "draw", "delivery")


def sure(s):
    return ((s, 1.),)


class World:
    duel = True

    def orbit(self, s):
        return s

    def raw(self, s):
        return (*self.attributes(s), self.side(s)) if self.duel else self.attributes(s)


@cache
def geom(rows, cols, hexagonal):
    dirs = ((0,1),(1,0),(1,-1)) if hexagonal else ((0,1),(1,0),(1,-1),(1,1))
    lines, pairs = [], []
    for y in range(rows):
        for x in range(cols):
            for dy,dx in dirs:
                i = y*cols+x
                step = dy*cols+dx
                if 0<=y+dy<rows and 0<=x+dx<cols:
                    pairs.append((i,i+step))
                if 0<=y+2*dy<rows and 0<=x+2*dx<cols:
                    lines.append((i,i+step,i+2*step))
    return lines, pairs


def connections(board, mark):
    # 3 by 3 rhombus. Positive connects north to south, negative west to east.
    pairs = geom(3,3,True)[1]
    owned = {i for i,c in enumerate(board) if c==mark}
    reached = {i for i in owned if (i//3 if mark==1 else i%3)==0}
    while True:
        prior = len(reached)
        for i,j in pairs:
            if i in reached and j in owned:
                reached.add(j)
            if j in reached and i in owned:
                reached.add(i)
        if len(reached)==prior:
            break
    return max((1+(i//3 if mark==1 else i%3) for i in reached), default=0)


class Board(World):
    def __init__(self, name):
        self.name = name
        self.cols = 4 if name=="gravity" else 3
        self.hex = name=="connect"
        self.actions = 4 if self.cols==4 else 9
        self.lines, self.pairs = geom(3,self.cols,self.hex)
        self.start = [(0,)*(3*self.cols)]
        self.limit = 8 if name=="count" else len(self.start[0])
        self.relations = self.pairs

    def step(self,s):
        return len(s)-s.count(0)

    def side(self,s):
        return 1-2*(self.step(s)%2)

    def orbit(self,s):
        if self.hex:
            return min(s,s[::-1])
        if self.cols==4:
            return min(s,tuple(s[4*y+3-x] for y in range(3) for x in range(4)))
        variants = []
        for _ in range(4):
            variants.extend([s,tuple(s[3*y+2-x] for y in range(3) for x in range(3))])
            s = tuple(s[3*(2-x)+y] for y in range(3) for x in range(3))
        return min(variants)

    def totals(self,s):
        if self.hex:
            return connections(s,1),connections(s,-1)
        values = [s[a]+s[b]+s[c] for a,b,c in self.lines]
        return values.count(3), values.count(-3)

    def finished(self,s):
        if self.step(s)>=self.limit:
            return True
        if self.name=="count" or self.step(s)<5:
            return False
        return max(self.totals(s)) >= (3 if self.hex else 1)

    def outcome(self,s):
        pos,neg=self.totals(s)
        return int(pos>neg)-int(pos<neg)

    def moves(self,s):
        p=self.side(s)
        for a in range(self.actions):
            i = a
            if self.cols==4:
                i=next((j for j in (a+8,a+4,a) if s[j]==0),None)
            if i is not None and s[i]==0:
                yield a,sure(s[:i]+(p,)+s[i+1:])

    def attributes(self,s):
        return s

    def structural(self,s):
        marks = self.totals(s)
        lines = [s[a]+s[b]+s[c] for a,b,c in self.lines]
        adj = sum(s[a] if s[a]==s[b] else 0 for a,b in self.pairs)
        mix = sum(s[a]*s[b]<0 for a,b in self.pairs)
        center = sum(s[i] for i in ([4] if self.cols==3 else [5,6]))
        return (marks[0]-marks[1],sum(marks),adj,mix,center,
                lines.count(2)-lines.count(-2),lines.count(2)+lines.count(-2),
                sum(s[i]*s[-1-i] for i in range(len(s)//2)),self.step(s))


class Claims(World):
    name="claims"
    actions=8
    start=[(4,4,4,4,1)]
    # Four piles of 4, take 1 or 2. Emptying a pile claims it for that seat.
    # End as soon as anyone has two piles. Claimed piles are coded +/-5.
    relations=[(i,j) for i in range(4) for j in (i+4,(i+1)%4)] + [(i+4,(i+1)%4+4) for i in range(4)]

    def step(self,s):
        return 16-sum(k for k in s[:4] if abs(k)<5)

    def side(self,s):
        return s[-1]

    def orbit(self,s):
        return (*sorted(s[:4]),s[-1])

    def finished(self,s):
        return 5 in s[:4] and s.count(5)>=2 or s.count(-5)>=2

    def outcome(self,s):
        return int(s.count(5)>=2)-int(s.count(-5)>=2)

    def moves(self,s):
        for j,k in enumerate(s[:4]):
            if abs(k)==5:
                continue
            for amount in (1,2):
                if k>=amount:
                    new=k-amount if k>amount else 5*self.side(s)
                    yield 2*j+amount-1, sure(s[:j]+(new,)+s[j+1:4]+(-s[-1],))

    def attributes(self,s):
        return tuple(k/4 if abs(k)<5 else 0 for k in s[:4])+tuple(k/5 if abs(k)==5 else 0 for k in s[:4])

    def structural(self,s):
        x=self.attributes(s)
        return (self.outcome(s),s.count(5)+s.count(-5),sum(x[4:]),self.step(s),
                max(x[:4]),s[:4].count(1),s[:4].count(2),s[-1],
                x[4]*x[5]+x[6]*x[7])


class Bids(World):
    name="bids"
    actions=4
    # Five lots, two budgets, no money value in the conventional objective.
    stakes=(1,2,3,2,1)
    start=[(5,5,(),-1)]
    relations=[(i,j) for i in range(7) for j in range(i+1,7) if i<2 or j==i+1]

    def step(self,s):
        return 2*len(s[2])+int(s[3]>=0)

    def side(self,s):
        return 1 if s[3]<0 else -1

    def finished(self,s):
        return len(s[2])==5

    def moves(self,s):
        x,y,w,b=s
        if b<0:
            for a in range(min(x,3)+1):
                yield a,sure((x,y,w,a))
        else:
            yield 0,sure((x-b,y,w+(1,),-1))
            if y>b:
                yield 1,sure((x,y-b-1,w+(-1,),-1))

    def attributes(self,s):
        x,y,w,b=s
        return (x/5,y/5,*w,*([0]*(5-len(w))),(b+1)/4)

    def outcome(self,s):
        margin=sum(u*v for u,v in zip(s[2],self.stakes))
        return int(margin>0)-int(margin<0)

    def structural(self,s):
        x,y,w,b=s
        return (sum(u*v for u,v in zip(w,self.stakes)),sum(w),x-y,x+y,
                int(x==0)-int(y==0),int(x==0)+int(y==0),
                sum(a*b<0 for a,b in zip(w,w[1:])),len(w),w[0] if w else 0)


class Draw(World):
    duel=False
    name="draw"
    actions=3
    start=[(goal,0,0,0,0) for goal in (13,16,19)]
    relations=[(0,1),(0,2),(1,2),(1,3),(2,3)]

    def step(self,s):
        return 2*s[1]+s[-1]

    def side(self,s):
        return 1

    def finished(self,s):
        goal,t,n,h,b=s
        return bool(b or n>goal or t==8)

    def outcome(self,s):
        return 1 if s[0]-2<=s[2]<=s[0] else -1

    def moves(self,s):
        goal,t,n,h,b=s
        yield 0,sure((goal,t,n,h,1))
        for i,draws in enumerate(((1,2),(0,2,5))):
            yield i+1,tuple(((goal,t+1,n+u,h+i,0),1/len(draws)) for u in draws)

    def attributes(self,s):
        return (s[0]/20,s[1]/8,s[2]/23,s[3]/8,s[-1])

    def structural(self,s):
        g,t,n,h,b=s
        return (-abs(g-n),n-g,h,t-h,n,t,int(n>g),b,n%2)


class Delivery(World):
    duel=False
    name="delivery"
    actions=4
    start=[(0,0,0)]
    cargo={3:1,8:2,13:4,6:8}
    relations=[(0,1),(0,2),(1,2),(3,4),(4,5),(3,5),(1,3),(2,4),(3,6),(4,6),(5,6)]

    def step(self,s):
        return s[0]

    def side(self,s):
        return 1

    def finished(self,s):
        return s[0]==12 or (s[1]==15 and s[2].bit_count()>=2)

    def outcome(self,s):
        return 1 if (s[1]==15 and s[2].bit_count()>=2) else -1

    def moves(self,s):
        t,p,b=s
        y,x=divmod(p,4)
        to={}
        for a,(dy,dx) in enumerate(((0,1),(1,0),(0,-1),(-1,0))):
            if 0<=y+dy<4 and 0<=x+dx<4:
                to[a]=p+4*dy+dx
        for a in to:
            outcomes = []
            for q,prob in [(to[a],.8),(to.get((a-1)%4,p),.1),(to.get((a+1)%4,p),.1)]:
                outcomes.append(((t+1,q,b|self.cargo.get(q,0)),prob))
            yield a,tuple(outcomes)

    def attributes(self,s):
        t,p,b=s
        return (t/12,(p//4)/3,(p%4)/3,*(int(bool(b&z)) for z in (1,2,4,8)))

    def structural(self,s):
        t,p,b=s
        return (b.bit_count(),6-p//4-p%4,t,int(p==15),
                int((p%4 in (0,3)) or (p//4 in (0,3))),
                p//4-p%4,int(b.bit_count()>=3),int(b.bit_count()>=2),int(not b))


def build(name):
    assert name in NAMES
    if name in NAMES[:4]:
        return Board(name)
    return {"claims":Claims,"bids":Bids,"draw":Draw,"delivery":Delivery}[name]()
