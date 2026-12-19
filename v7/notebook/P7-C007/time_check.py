"""Two cross-checks for the level and public timing solvers."""
import numpy as np
import support
import later
import endings
from tree_check import options,end

ORDER = [0,1,4,5,2,8,14,16,28,29,30,31,10,9,6,7]


def replay(n):
    z = later.games(n,501000+n,24,2,8)
    v,trace = endings.solve(z['x'],z['y'],np.zeros((len(z['x']),2,5)),np.zeros((5,32)))
    truth = np.concatenate((v[:,:,[0,3,4,1,2,6,5]],np.zeros_like(v[:,:,:1])),axis=2)
    truth[:,:,7] = trace[:,:,2,None]
    np.testing.assert_allclose(truth[:,:,:,ORDER],z['v'][:,:,:8],atol=1.e-6)
    np.testing.assert_array_equal(trace[:,:,:2],z['mass'])


def direct(n):
    z = later.games(n,502000+n,20,2,6)
    passes = terminals = 0
    def visit(path,actor,skipped):
        nonlocal passes,terminals
        if skipped==2:
            terminals += 1
            f = end(path,np.zeros(10),np.zeros((5,32)))[ORDER]
            return np.stack([f,-f]),np.zeros((later.TIMES,len(f))),1
        b = path[-1][1]
        children = list(options(b,actor))
        if len(children)==0:
            passes += np.any(b==0)
            children = [b]
            skipped += 1
        else:
            skipped = 0
        solved = [visit(path+[(actor,m)],-actor,skipped) for m in children]
        optimize = np.max if actor==1 else np.min
        seen = optimize([f for f,_,_ in solved],axis=0)
        reveal = np.vstack([seen.mean(axis=0),optimize([lag[:-1] for _,lag,_ in solved],axis=0)])
        return seen,reveal,1+sum(nodes for _,_,nodes in solved)
    for j,x in enumerate(z['x']):
        avail = list(options(x,1))
        for a in (0,1):
            y = z['y'][j,a]
            assert any(np.array_equal(y,m) for m in avail)
            assert (x.flat[z['a'][j,a]],y.flat[z['a'][j,a]])==(0,1)
            seen,reveal,nodes=visit([(0,x),(1,y)],-1,0)
            np.testing.assert_array_equal(z['v'][j,a,1:3],seen)
            np.testing.assert_array_equal(z['v'][j,a,8:],reveal)
            assert nodes==z['mass'][j,a,0]
    print(n,terminals,'independent terminals',passes,'non-full passes',flush=True)
    return passes


if __name__=='__main__':
    for n in (6,8,12,16,20):
        replay(n)
    assert sum(direct(n) for n in (4,8,12,16,20))>0
    print('levels, public disclosure, directions, passes and positions verified')
