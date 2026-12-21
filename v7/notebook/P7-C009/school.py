"""P7-C009. Evaluate frozen representations as teachers for a different client."""
from pathlib import Path
import sys
import numpy as np
from printshop import (examples, tests, rewards, rng, inspect_one, frozen, goal, TESTS,
                       H, WIDTH, HEADS, ROLES, DRAWS, CUES)
from common import check_finite, stamp, table

AUX = ('raw', 'absolute', 'quadratic', 'translated', 'hybrid')
ALL = HEADS+AUX
L = len(ALL)
SIZES = (32,160)
PAIRS = ((0,1),(0,2),(1,2))


def scale(x, center, group):
    """Use training cards only for the centering and total-energy normalization."""
    s = x[...,group,:]
    c = s.mean(-2,keepdims=True) if center else 0.
    norm = np.sqrt(np.mean(np.sum((s-c)**2,-1),-1))
    return (x-c)/np.maximum(norm[...,None,None],1e-12)


def basis(parts,p,level):
    reps = inspect_one(parts,p)[level]
    h = p@TESTS
    quadratic = (p[:,None,:]*p[:,:,None]).reshape(len(h),16)
    signals = [2*(p-.25), abs(h), quadratic, h*h, np.concatenate([abs(h),h],1)]
    # h^2 spans all quadratic invariants under XOR under the normalization of p.
    aux = np.zeros((len(signals),DRAWS,len(h),reps.shape[-1]))
    for i,label in enumerate(signals):
        aux[i,:,:,:label.shape[-1]] = label
    return np.concatenate([reps,aux])


def fit(x,y,penalty=.4):
    """Unpenalized intercept with multi-response matrix and independent ridges."""
    xt = np.swapaxes(x,-2,-1)
    gram = xt@x
    return np.linalg.solve(gram+penalty*np.eye(gram.shape[-1]),xt@(y-y.mean(0)))


def cka(x):
    x = x-x.mean(-2,keepdims=True)
    g = x@x.swapaxes(-2,-1)
    g /= np.linalg.norm(g,axis=(-2,-1),keepdims=True)
    return sum((g[:,j]*g[:,i]).sum((1,2)) for i,j in PAIRS)/3


def stability(pr):
    # Disagreement at a uniform reservation value on [0,1].
    return sum(abs(pr[:,j]-pr[:,i]) for i,j in PAIRS)/3


def truth(seed,p):
    # Teacher test scores on each original duty.
    ok = rewards(seed,p)
    bits = 1.+(p*np.log2(p.clip(1e-200))).sum(1)/2
    return np.stack([ok[:,4]-.5,ok[:,3]-.5,.5-ok[:,3],ok[:,6]-.25,bits],0)


def evaluate(seed,parts):
    # Use one matched and three independent records for transfer students.
    quiz = tests(seed)
    reference = rewards(seed,quiz)
    training = []
    for r in range(DRAWS):
        g = rng(seed,34,r)
        p = examples(g,max(SIZES))
        y = g.binomial(16,rewards(seed,p))/16
        training.append((p,y))
    scores = inspect_one(parts,quiz)[0]
    er = (scores[2:7].mean(3)-truth(seed,quiz)[:,None,:])**2
    rmse = np.zeros(H)
    rmse[1] = np.sqrt(((scores[1]-(quiz-.25))**2).mean())
    rmse[2:7] = np.sqrt(er.mean((1,2)))
    bits = quiz@TESTS/2
    for j, target in enumerate((abs(bits),abs(bits).mean(1,keepdims=True),bits),7):
        rmse[j] = np.sqrt(((scores[j,:,:,:3]-target)**2).mean())
    result = dict(rmse=rmse)
    for level in (1,2):
        test = basis(parts,quiz,level)
        result['cka'+str(level)] = cka(test)
        features = [basis(parts,p,level) for p,y in training]
        for size in SIZES:
            label = str(level)+'_'+str(size)
            values = []
            for (_,y),h in zip(training,features):
                x = scale(np.concatenate([h[:,:,:size],test],2),True,slice(size))
                w = fit(x[:,:,:size],y[:size])
                pr = x[:,:,size:]@w+y[:size].mean(0)
                values.append(pr.clip(0.,1.))
            # Diagonal is independent training data on both sides.
            pr = np.stack([v[:,j] for j,v in enumerate(values)],1)
            result['regret'+label] = ((pr-reference)**2).mean((1,2))/2
            result['mixed'+label] = stability(pr).mean(1)
            result['fixed'+label] = np.mean([stability(v).mean(1) for v in values],0)
    check_finite(*result.values())
    return result


def score(out,start,n):
    records = []
    for width in WIDTH:
        results = [evaluate(seed,frozen(out,seed,width)) for seed in range(start,start+n)]
        summary = {k:np.stack([r[k] for r in results]) for k in results[0]}
        stamp(out,f'school{width}',**summary)
        mean = {k:v.mean(0) for k,v in summary.items()}
        for j,teacher in enumerate(ALL):
            for level in (1,2):
                for size in SIZES:
                    desc = str(level)+'_'+str(size)
                    a = dict(width=width,teacher=teacher,layer=level,cards=size,
                             alignment=mean['cka'+str(level)][j],
                             goal_error=mean['rmse'][j] if 0<j<H else '')
                    regret = mean['regret'+desc][j]
                    a.update(regret=regret.mean(),decision=regret[:11].mean(),
                             stakes=regret[7:11].mean(),wagers=regret[11:].mean(),
                             change=mean['mixed'+desc][j].mean(),
                             same=mean['fixed'+desc][j].mean())
                    records.append(dict(**a,**dict(zip(ROLES,regret))))
    table(out,'school_fees',records)


if __name__ == '__main__':
    score(Path(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]))
