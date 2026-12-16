"""All legal afterstates. Coordinates are relative to whoever just placed a mark."""
from functools import lru_cache
from itertools import product
import numpy as np

LINES=np.array([[0,1,2],[3,4,5],[6,7,8],[0,3,6],[1,4,7],[2,5,8],[0,4,8],[2,4,6]])
SYM=np.array([np.rot90(g,k).ravel() for g in (np.arange(9).reshape(3,3),
                np.arange(9).reshape(3,3).T) for k in range(4)])


def line(s):
    return any(s[i]==s[j]==s[k]!=0 for i,j,k in LINES)


class Game:
    def __init__(self):
        root=(0,)*9
        graph={}
        def visit(s):
            if s in graph:
                return
            player=1 if s.count(0)%2 else -1
            kids=[] if line(s) else [s[:i]+(player,)+s[i+1:] for i in range(9) if s[i]==0]
            graph[s]=kids
            for v in kids:
                visit(v)
        visit(root)
        states=sorted(graph,key=lambda s:(-s.count(0),s))
        ix={s:i for i,s in enumerate(states)}
        self.kids=[np.array([ix[x] for x in graph[s]],int) for s in states]
        n=len(states)
        self.board=np.array(states)
        self.ply=np.count_nonzero(self.board,axis=1)
        self.mover=2*(self.ply%2)-1
        self.rel=self.board*self.mover[:,None]
        self.x=np.concatenate([self.rel==1,self.rel==-1],1).astype(np.float32)
        self.order=np.array([i for i,k in enumerate(self.kids) if len(k)])
        self.live=self.order[1:]
        self.terminal=np.array([not len(k) for k in self.kids])
        self.children=np.full((n,9),-1)
        self.mc=np.zeros((n,3))  # previous mover win, draw, reply side win
        self.force=np.zeros(n,int)
        self.last=np.zeros(n)
        for i in reversed(range(n)):
            k=self.kids[i]
            if len(k):
                sq=np.argmax(self.board[k]!=self.board[i],1)
                self.children[i,sq]=k
                self.mc[i]=self.mc[k].mean(0)[::-1]
                self.force[i]=-max(self.force[k])
                self.last[i]=-.9*self.last[k].mean()
            else:
                self.force[i]=int(line(states[i]))
                self.mc[i,1-self.force[i]]=1
                self.last[i]=1
        self.pair=.75*np.column_stack([self.force==1,self.force==-1])+.25*self.mc[:,::2]
        self.score=self.pair[:,0]-self.pair[:,1]
        self.rot=np.array([[ix[tuple(s[p])] for p in SYM] for s in self.board])
        self.orbit=self.rot.min(1)
        # Three parts by symmetry class, stratified by ply and game value.
        self.part=np.full(n,-1,int)
        rng=np.random.default_rng(90210)
        for t,f in product(range(1,10),range(-1,2)):
            keys=np.unique(self.orbit[(self.ply==t)&(self.force==f)])
            rng.shuffle(keys)
            for j,h in enumerate(keys):
                self.part[self.orbit==h]=(0,2,1,0,2)[j%5]
        self.fit,self.dev,self.test=[self.live[self.part[self.live]==j] for j in range(3)]
        assert (n,len(self.order),len(np.unique(self.orbit)))==(5478,4520,765)
        assert np.max(abs(self.score[self.rot]-self.score[:,None]))<1.e-10
        assert self.force[0]==0 and self.mc[0].sum()>.9999

    def pick(self,p):
        return self.children[self.order,np.where(self.children[self.order]<0,-np.inf,
                              p[self.children[self.order]]).argmax(1)]

    def quality(self,p):
        moves=self.pick(p)
        diff=-self.force[self.order]-self.force[moves]
        assert diff.min()>=0
        policy=dict(zip(self.order,moves))
        def seat(player,random):
            @lru_cache(None)
            def rec(i):
                if self.terminal[i]:
                    return self.force[i]*self.mover[i]*player
                if self.mover[i]==-player:
                    return rec(policy[i])
                a=[rec(j) for j in self.kids[i]]
                return sum(a)/len(a) if random else min(a)
            return rec(0)
        # random opponent reports expected signed result
        return np.array([(diff==0).sum(),diff.sum(),seat(1,False),seat(-1,False),
                         seat(1,True),seat(-1,True),np.max(abs(p[1:]-self.score[1:]))])

    def show(self,i):
        return '/'.join(''.join('.XO'[c] for c in row) for row in self.board[i].reshape(3,3))


if __name__=='__main__':
    g=Game()
    print([len(k) for k in [g.fit,g.dev,g.test]],g.mc[0],g.quality(g.score))
    print([sum(g.part==i) for i in range(3)])
    print('uniform',g.quality(g.mc[:,0]-g.mc[:,2]))
    print('last',g.quality(g.last))
