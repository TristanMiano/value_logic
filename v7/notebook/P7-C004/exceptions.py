"""Construct and verify exceptions to static chess teachers."""
from pathlib import Path
import sys
import numpy as np
import heapq
from numba import njit
from endgame import Board, KINDS, TEACHERS
from fortress import Compressed


def invert(matrix,n):
    # Ignore the outside vertex and padding.
    use = (matrix>=0)&(matrix<n)
    source = np.nonzero(use)[0].astype(np.int32)
    target = matrix[use]
    idx = target.argsort(kind='stable')
    offsets = np.r_[0,np.bincount(target,minlength=n).cumsum()].astype(np.int32)
    return offsets,source[idx]


@njit(cache=True)
def policy(white,score):
    result = np.empty(len(white),np.int32)
    for i in range(len(white)):
        best = -1
        for j in white[i]:
            if j < 0:
                break
            if best < 0 or score[j]>score[best]:
                best = j
        assert best >= 0
        result[i] = best
    return result


@njit(cache=True)
def cycles(F,black,mate):
    """Witnesses encoded by indices: 0 untouched, -1 immediate, else cycle number."""
    n = len(F)
    seen = np.zeros(n,np.int32)
    after = np.full(n,-1,np.int32)
    for i,z in enumerate(F):
        if (black[z,0]<0 and not mate[z]) or np.any(black[z]==n):
            seen[i] = -1
    groups = 0
    # First reserve the shortest witnesses.
    for i,z in enumerate(F):
        if not seen[i] and np.any(black[z]==i):
            groups += 1
            after[i] = i
            seen[i] = groups
    for i,z in enumerate(F):
        if seen[i]:
            continue
        for k in black[z]:
            if k<0:
                break
            if not seen[k] and np.any(black[F[k]]==i):
                groups += 1
                after[i],after[k] = k,i
                seen[i],seen[k] = groups,groups
                break
    # Stack-based DFS on the residual graph. Take an entire cycle on return.
    at = np.where(seen==0,-1,-2)
    edge = np.zeros(n,np.int32)
    path = np.zeros(n,np.int32)
    for r in range(n):
        if at[r]!=-1:
            continue
        at[r] = 0
        path[0] = r
        t = 1
        while t:
            i = path[t-1]
            z = F[i]
            if edge[i]==8 or black[z,edge[i]]<0:
                t -= 1
                at[i] = -2
                continue
            k = black[z,edge[i]]
            edge[i] += 1
            if at[k]==-2:
                continue
            if at[k]<0:
                path[t] = k
                at[k] = t
                t += 1
                continue
            groups += 1
            back = at[k]
            for u in range(back,t):
                v = path[u]
                after[v] = k if u+1==t else path[u+1]
                seen[v] = groups
                at[v] = -2
            t = back
    return seen,after,groups


@njit(cache=True)
def validate_lower(F,black,mate,seen,after,num):
    hit = np.zeros(len(F),np.bool_)
    order = np.zeros(num+1,np.int32)
    count = 0
    for i,z in enumerate(F):
        g = seen[i]
        if g == -1:
            assert (black[z,0]<0 and not mate[z]) or np.any(black[z]==len(F))
            count += 1
        if g>0 and not hit[i]:
            assert not order[g]
            k = i
            while True:
                assert not hit[k] and seen[k]==g
                hit[k] = True
                order[g] += 1
                assert np.any(black[F[k]]==after[k])
                k = after[k]
                if k == i:
                    break
    assert np.all(order[1:]>0)
    return count,order[1:]


@njit(cache=True)
def repair(F,black,legal,mate,start,need,prev,links,priority,depth):
    """White parent to legal move, move to every possible defender reply.
    Maintain a heap of all parents with an already winning alternative.
    """
    n = len(F)
    result = F.copy()
    # pending[z] counts still-unresolved replies plus any escape.
    pending = need.copy()
    # wait[z] is plies from making z, inclusive.
    wait = np.ones(len(black),np.int32)
    ready = np.empty(len(black),np.int32)
    head = 0
    tail = 0
    for z in np.nonzero(mate)[0]:
        ready[tail] = z
        tail += 1
    time = np.zeros(n,np.int32)
    cost = np.full(n,-1,np.int32)
    option = np.full(n,-1,np.int32)
    # priority order is a permutation.
    heap = [np.int64(-1)]
    heap.pop()
    edits = 0
    done = 0
    while True:
        while head < tail:
            z = ready[head]
            head += 1
            for r in range(start[z],start[z+1]):
                i = legal[r]
                if time[i]:
                    continue
                if F[i]!=z:
                    if option[i]<0:
                        heapq.heappush(heap,np.int64(priority[i])*n+i)
                        option[i] = z
                    else:
                        old = option[i]
                        if (depth[z],wait[z],z) < (depth[old],wait[old],old):
                            option[i] = z
                    continue
                time[i] = wait[z]
                cost[i] = edits
                done += 1
                for a in range(prev[i],prev[i+1]):
                    q = links[a]
                    pending[q] -= 1
                    wait[q] = max(wait[q],time[i]+2)
                    if pending[q]==0:
                        ready[tail] = q
                        tail += 1
        if done==n:
            break
        while True:
            assert heap
            i = heapq.heappop(heap)%n
            if time[i]==0:
                break
        z = option[i]
        assert z>=0 and F[i]!=z
        edits += 1
        time[i] = wait[z]
        result[i] = z
        cost[i] = edits
        done += 1
        for r in range(prev[i],prev[i+1]):
            q = links[r]
            pending[q] -= 1
            wait[q] = max(wait[q],time[i]+2)
            if pending[q]==0:
                ready[tail] = q
                tail += 1
    return result,cost,time


@njit(cache=True)
def check_upper(F,white,black,mate,time,cost):
    for i,z in enumerate(F):
        assert np.any(white[i]==z)
        t = 1
        if black[z,0]<0:
            assert mate[z]
        for k in black[z]:
            if k<0:
                break
            assert k<len(F) and cost[k]<=cost[i]
            t = max(t,2+time[k])
        assert t==time[i] and cost[i]>=0


@njit(cache=True)
def closure(F,black,mate):
    # Literal iteration. Unwon positions remain at -1.
    n = len(F)
    time = np.full(n+1,-1,np.int32)
    for i,z in enumerate(F):
        if mate[z]:
            time[i] = 1
    remaining = np.arange(n)
    count = n
    while True:
        updates = 0
        u = 0
        for j in range(count):
            i = remaining[j]
            if time[i]>=0:
                continue
            z = F[i]
            passes = black[z,0]>=0
            latest = 0
            for k in black[z]:
                if k<0:
                    break
                if time[k]<0:
                    passes = False
                    break
                latest = max(latest,time[k])
            if passes:
                time[i] = latest+2
                updates += 1
            else:
                remaining[u] = i
                u += 1
        count = u
        if not updates:
            break
    return time[:n]


class Book:
    def __init__(self,work,kind):
        self.kind = kind
        self.g = g = Compressed(Board(work,kind))
        self.n = len(g.white)
        self.moves = invert(g.white,len(g.black))
        self.reply = invert(g.black,len(g.white))
        self.need = (g.black>=0).sum(1).astype(np.int32)
        self.opt = policy(g.white,-g.depth)
        assert (g.depth[self.opt]+1==g.parent).all()

    def bounds(self,F):
        g = self.g
        seen,after,num = cycles(F,g.black,g.mate)
        count,lengths = validate_lower(F,g.black,g.mate,seen,after,num)
        assert count==((g.depth[F])==126).sum()
        return count,lengths,seen

    def correct(self,F,rule,seed):
        g = self.g
        t = np.random.default_rng(seed)
        depth = np.zeros_like(g.depth)
        if rule=='short':
            key = g.parent
            depth = g.depth
        elif rule=='fan':
            incoming = np.bincount(F,minlength=g.orbits)
            key = -(np.repeat(incoming,np.maximum(0,self.need)))
            children = g.black[g.black>=0]
            key = np.bincount(children,weights=key,minlength=self.n+1)[:self.n]
        elif rule=='blind':
            key = np.zeros(self.n)
        else:
            raise ValueError(rule)
        order = np.lexsort((t.random(self.n),key)).argsort().astype(np.int64)
        result,cost,time = repair(F,g.black,self.moves[1],g.mate,self.moves[0],self.need,
                                  *self.reply,order,depth)
        check_upper(result,g.white,g.black,g.mate,time,cost)
        changed = np.flatnonzero(result!=F)
        assert np.array_equal(np.sort(cost[changed]),np.arange(1,len(changed)+1))
        if rule=='short':
            assert (g.depth[result[changed]]+1==g.parent[changed]).all()
            assert (g.depth[F[changed]]+1>g.parent[changed]).all()
        return result,cost,time


def probe(work,kind,k):
    b = Book(work,kind)
    g = b.g
    z = np.load(work/'palace'/kind/f'{k}.npz')
    original = z['original'][-1,0,0]
    for j in (0,2,3,4,6,11):
        F = policy(g.white,original[j])
        nbad,lengths,_ = b.bounds(F)
        t = closure(F,g.black,g.mate)
        a = (t>0).sum()
        assert np.isclose(((t>0)&(t<=79)).mean(),z['play'][-1,0,0,j,-1])
        print(kind,TEACHERS[j],len(F),'wins',a,'mandatory',nbad,'cycles',len(lengths),
              'errors',(g.depth[F]+1!=g.parent).sum(),end=' ')
        for name in ('blind','fan','short'):
            Y,cost,h = b.correct(F,name,512)
            assert nbad+len(lengths)<=cost.max()
            assert np.array_equal(t>0,cost==0)
            print(name,cost.max(),h.max(), np.quantile(cost,.50),end=' ')
        print(flush=True)


if __name__=='__main__':
    work = Path(sys.argv[1])
    for kind in KINDS:
        probe(work,kind,1)


@njit(cache=True)
def prune(F,solution,black,mate,sequence):
    """Try to restore the old decision. A return path would create a cycle."""
    n = len(F)
    out = solution.copy()
    stack = np.zeros(n,np.int32)
    stamp = np.zeros(n,np.int32)
    for i,id in enumerate(sequence):
        z = F[id]
        if z == out[id] or (black[z,0]<0 and not mate[z]) or np.any(black[z]==n):
            continue
        top = 1
        stack[0] = id
        # check descendants under hypothetical old action
        old = out[id]
        out[id] = z
        while top>0:
            top -= 1
            u = stack[top]
            for a in black[out[u]]:
                if a<0:
                    break
                if a==id:
                    out[id] = old
                    top = -1
                    break
                if stamp[a]!=i+1:
                    stamp[a] = i+1
                    stack[top] = a
                    top += 1
    return out


def trimmed(b,F,sol,cost,order):
    g = b.g
    seq = np.flatnonzero(sol!=F)
    j = seq[cost[seq].argsort()]
    if order=='desc':
        j = j[::-1].copy()
    result = prune(F,sol,g.black,g.mate,j)
    time = closure(result,g.black,g.mate)
    assert (time>0).all()
    check_upper(result,g.white,g.black,g.mate,time,np.zeros(len(F),int))
    return result, time


def speed(b,sol,H=79):
    """Restore the deadline by tightening excess delay where necessary."""
    g = b.g
    out = sol.copy()
    v = closure(out,g.black,g.mate)
    assert (v>0).all()
    limit = g.parent+H-int(g.parent.max())
    assert (limit>=g.parent).all()
    while v.max()>H:
        ix = np.flatnonzero(v>limit)
        k = ix[g.parent[ix]==g.parent[ix].min()]
        out[k] = b.opt[k]
        prev = v
        v = closure(out,g.black,g.mate)
        assert (v>0).all() and (v<=prev).all() and (v[k]<=limit[k]).all()
    check_upper(out,g.white,g.black,g.mate,v,np.zeros(len(out),int))
    return out,v
