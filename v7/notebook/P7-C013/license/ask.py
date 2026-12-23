"""What can the absolute size of an aggregate grade reveal? Codex (GPT-6)."""
from functools import lru_cache
from itertools import product
from pathlib import Path
import sys
import numpy as np

def design(n=8):
    v=np.array(list(product([1,-1],repeat=n)),dtype=int)
    positive=v[v[:,0]==1]
    keys=positive[positive.sum(1)==0]
    # Pairs of opposite interventions have identical absolute consequences.
    tests=positive[1:]
    lens=abs(keys@tests.T)
    mask=tuple(range(len(keys)))
    @lru_cache(None)
    def parts(candidates):
        raw=lens[list(candidates)]
        children={}
        for i,q in enumerate(raw.T):
            groups={}
            for j,s in zip(candidates,q):
                groups.setdefault(s,[]).append(j)
            if len(groups)<2:continue
            shape=tuple(sorted((tuple(g) for g in groups.values()),key=lambda x:(-len(x),x)))
            children.setdefault(shape,i)
        return tuple(sorted(children.items(),key=lambda x:tuple(map(len,x[0]))))
    assert n==8  # any third branch of a grade identifies one class
    @lru_cache(None)
    def choose(candidates,steps):
        if len(candidates)<=1:return -1
        if len(candidates)>2**(steps+1)-1:return None
        for groups,i in parts(candidates):
            if all(choose(c,steps-1) is not None for c in groups):
                return i
        return None
    depth=0
    while choose(mask,depth) is None:depth+=1
    return keys,tests,mask,lens,depth,choose,parts

def path_tree():
    keys,tests,mask,lens,depth,choose,parts=design()
    def make(states,k):
        if len(states)==1:return keys[states[0]]
        idx=choose(states,k)
        scores=lens[:,idx]
        children={}
        for i in states:children.setdefault(int(scores[i]),[]).append(i)
        return (tests[idx],{q:make(tuple(items),k-1) for q,items in children.items()})
    return make(mask,depth)

if __name__=='__main__':
    keys,tests,mask,lens,depth,choose,parts=design()
    print('classes, interventions, levels',len(mask),len(tests),depth)
    print('first move branches',sorted(set(tuple(map(len,g)) for g,i in parts(mask))))
    tree=path_tree()
    cnt=[]
    for key in keys:
        st=tree
        steps=0
        while isinstance(st,tuple):
            v,ch=st
            st=ch[abs(v@key)]
            steps+=1
        assert np.array_equal(st,key)
        cnt.append(steps)
    print('lengths',np.bincount(cnt),'first',tree[0])
