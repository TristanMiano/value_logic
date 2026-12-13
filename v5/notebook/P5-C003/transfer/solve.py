"""Compile a finite game. Q labels optimize every later focal move.

Each row of P is the law of the next focal decision or final state, first
taking the given move and then, in duels, a uniformly chosen opponent move if
still in play. Values on states use first-seat units. Legal move labels and
evaluation returns use the current focal player's units.
"""
import numpy as np
from numba import njit
from scipy.sparse import csr_matrix
from worlds import NAMES, build


def matrix(data):
    return np.array(list(data), dtype=np.float64)


def standard(z):
    z=z-z.mean(axis=0)
    keep=z.std(axis=0)>1e-10
    return z[:,keep]/z[:,keep].std(axis=0)


class Game:
    def __init__(self,name,spec=None):
        if spec is None:
            spec=build(name)
        self.name=name
        self.spec=spec
        self.na=spec.actions
        self.duel=spec.duel
        seen=set(spec.start)
        states=list(spec.start)
        moves={}
        end=[]
        for s in states:
            if spec.finished(s):
                end.append(s)
                continue
            moves[s]=list(spec.moves(s))
            labels=[i for i,_ in moves[s]]
            assert labels and labels==sorted(set(labels))
            for i,options in moves[s]:
                assert 0<=i<spec.actions and abs(sum(q for t,q in options)-1)<1e-14
                for t,q in options:
                    assert spec.step(t)>spec.step(s) and q>0
                    if spec.duel:
                        assert spec.side(t)==-spec.side(s)
                    if t not in seen:
                        seen.add(t)
                        states.append(t)
        self.states=sorted(moves,key=spec.step)
        self.end=end
        self.n=len(self.states)
        self.e=len(end)
        self.index={s:i for i,s in enumerate(self.states+end)}
        self.initial=[self.index[s] for s in spec.start]
        self.side=np.array([spec.side(s) for s in self.states],dtype=float)
        self.step=np.array([spec.step(s) for s in self.states])
        self.raw=matrix(map(spec.raw,self.states))
        assert len(np.unique(self.raw,axis=0))==self.n
        self.cells=matrix(map(spec.attributes,end))
        self.M=matrix(map(spec.structural,end))
        self.W=matrix(map(spec.outcome,end))
        self.M0=matrix(map(spec.structural,self.states))
        self.X=matrix(map(spec.attributes,self.states))
        self.orbit=np.unique(np.array([repr(spec.orbit(s)) for s in self.states]),
                             return_inverse=True)[1]
        self.legal=np.zeros((self.n,self.na),dtype=bool)
        row,col,pr=[],[],[]
        count=0
        for i,s in enumerate(self.states):
            for a,opts in moves[s]:
                self.legal[i,a]=True
                def add(t,p):
                    child=self.index[t]
                    assert child>i and (child>=self.n or self.side[child]==self.side[i])
                    row.append(count)
                    col.append(child)
                    pr.append(p)
                for t,p in opts:
                    if not self.duel or t not in moves:
                        add(t,p)
                    else:
                        for b,opts2 in moves[t]:
                            for u,q in opts2:
                                add(u,p*q/len(moves[t]))
                count+=1
        self.P=csr_matrix((pr,(row,col)),shape=(count,self.n+self.e))
        self.P.sort_indices()
        assert np.allclose(self.P.sum(1),1,atol=1e-14,rtol=0)
        self.S,self.A=np.nonzero(self.legal)
        self.L=len(self.S)
        self.mult=self.side[self.S,None]
        self.num=self.legal.sum(1)
        self.offset=np.r_[0,np.cumsum(self.num)]
        self.row=np.full(self.legal.shape,-1,dtype=int)
        self.row[self.legal]=np.arange(self.L)
        self.kernel=(self.offset,self.P.indptr,self.P.indices,self.P.data)
        self.choice=np.flatnonzero((self.num>=2)&(self.step>0))
        self.nonempty=np.setdiff1d(np.arange(self.n),self.initial)
        self.base=matrix(map(spec.attributes,self.states))

    def solve(self,rewards,uniform=False):
        # rewards: terminal x tasks. Q: legal moves x tasks, in focal units.
        assert rewards.shape[0]==self.e and rewards.ndim==2
        values=np.zeros((self.n+self.e,rewards.shape[1]))
        values[self.n:]=rewards
        q=np.empty((self.L,rewards.shape[1]))
        bellman(values,q,self.side,*self.kernel,uniform)
        return q,values[:self.n]

    def scatter(self,labels,fill=0.):
        z=np.full((self.n,self.na,labels.shape[1]),fill,dtype=labels.dtype)
        z[self.legal]=labels
        return z

    def parts(self,block):
        # New groups, disjoint by exact game symmetries within a split.
        rng=np.random.default_rng([53125,block])
        to_test=rng.random(int(self.orbit.max())+1)<.25
        test=np.flatnonzero(to_test[self.orbit])
        train=np.flatnonzero(~to_test[self.orbit])
        test=np.setdiff1d(test,self.initial)
        assert len(test)>0 and len(train)>128
        rng.shuffle(train)
        return train,test

    def weights(self,test):
        w=np.zeros(self.n)
        for p in np.unique(self.side):
            ids=test[self.side[test]==p]
            assert len(ids)>0
            w[ids]=1/len(ids)
        return w/w.sum()

    def evaluate(self,labels,policy,test):
        # policy holds row IDs, not dense action indices, for every state x task.
        assert (policy>=self.offset[:-1,None]).all() and (policy<self.offset[1:,None]).all()
        work=np.empty((self.n+self.e,labels.shape[1]))
        work[self.n:]=labels
        follow(work,policy,*self.kernel[1:])
        return (self.weights(test)*self.side)@work[:self.n]


@njit
def bellman(values,q,side,offset,ptr,col,prob,uniform):
    t=values.shape[1]
    for s in range(len(side)-1,-1,-1):
        a,b=offset[s],offset[s+1]
        for i in range(a,b):
            for j in range(t):
                q[i,j]=0.
            for k in range(ptr[i],ptr[i+1]):
                v=col[k]
                p=prob[k]*side[s]
                for j in range(t):
                    q[i,j]+=p*values[v,j]
        for j in range(t):
            result=q[a,j]
            for i in range(a+1,b):
                if uniform:
                    result+=q[i,j]
                elif q[i,j]>result:
                    result=q[i,j]
            values[s,j]=side[s]*result/(b-a if uniform else 1)


@njit
def follow(values,policy,ptr,col,prob):
    for s in range(policy.shape[0]-1,-1,-1):
        for j in range(policy.shape[1]):
            r=policy[s,j]
            v=0.
            for k in range(ptr[r],ptr[r+1]):
                v+=prob[k]*values[col[k],j]
            values[s,j]=v


@njit
def argbest(scores,offset):
    # scores in compressed legal-row order, ties to the first action.
    answer=np.empty((len(offset)-1,scores.shape[1]),np.int32)
    for s in range(len(offset)-1):
        for j in range(scores.shape[1]):
            i=offset[s]
            for a in range(i+1,offset[s+1]):
                if scores[a,j]>scores[i,j]:
                    i=a
            answer[s,j]=i
    return answer


def verify(game):
    """One physical turn at a time, without compiled transitions."""
    rng=np.random.default_rng(242)
    pay=np.column_stack([game.W,rng.uniform(-1,1,size=(game.e,4))])
    spec=game.spec
    for uniform in (False,True):
        q,values=game.solve(pay,uniform)
        for seat in np.unique(game.side):
            price=dict(zip(game.end,pay))
            for s in reversed(game.states):
                arr=[]
                for a,opts in spec.moves(s):
                    v=sum(price[t]*p for t,p in opts)
                    arr.append(v)
                    if spec.side(s)==seat:
                        idx=game.row[game.index[s],a]
                        assert np.max(np.abs(seat*v-q[idx]))<1e-12
                if uniform or spec.side(s)!=seat:
                    price[s]=np.mean(arr,axis=0)
                else:
                    price[s]=np.max(seat*np.array(arr),axis=0)*seat
    q,v=game.solve(pay)
    train,test=game.parts(0)
    chosen=argbest(q,game.offset)
    attained=game.evaluate(pay,chosen,test)
    assert np.max(np.abs(attained-(game.weights(test)*game.side)@v))<1e-12
    assert len(set(game.orbit[test])&set(game.orbit[train]))==0
    return np.mean(v[game.initial,0])


if __name__=="__main__":
    for name in NAMES:
        g=Game(name)
        folds=np.array([list(map(len,g.parts(i))) for i in range(48)])
        print(name,g.n,g.e,g.L,len(np.unique(g.orbit)),folds.min(axis=0),
              np.bincount(g.W.astype(int)+1),verify(g))
