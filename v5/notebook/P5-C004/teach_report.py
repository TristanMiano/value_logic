"""Aggregate all six settings within each block before student comparisons."""
import argparse
from pathlib import Path
import numpy as np
from scipy.stats import rankdata, t

GAMES = ('lines', 'count', 'gravity', 'connect', 'claims', 'bids')
BLOCKS = tuple(range(600,624))


def collect(work, out):
    assembled = {}
    shared = {}
    for b in BLOCKS:
        for game in GAMES:
            with np.load(work/f'teacher_{game}_{b}_640.npz', allow_pickle=False) as z:
                assert z['game']==game and z['block']==b and z['steps']==640
                for key in z.files:
                    if key in ('methods','variants','direct','exams','situations','steps'):
                        if key in shared:
                            assert np.array_equal(z[key],shared[key])
                        shared[key] = z[key]
                    elif key not in ('game','block'):
                        assert np.isfinite(z[key]).all()
                        assembled.setdefault(key,[]).append(z[key])
    stack = {k:np.array(v).reshape((len(BLOCKS),len(GAMES),*v[0].shape))
             for k,v in assembled.items()}
    np.savez_compressed(out, games=GAMES, blocks=BLOCKS, **shared, **stack)


def ci(data, digits=5):
    assert data.ndim==1
    y = data.mean()
    r = t.ppf(.975, len(data)-1)*data.std(ddof=1)/np.sqrt(len(data))
    return ('%.*f [%.*f, %.*f]'%(digits,y,digits,y-r,digits,y+r))


def spearman(a,b):
    def scale(x):
        x = rankdata(x,axis=-1)
        y = x-x.mean(-1, keepdims=True)
        return y/np.maximum(np.linalg.norm(y,axis=-1,keepdims=True), 1.e-15)
    return (scale(a)*scale(b)).sum(-1)


def read(file):
    z = np.load(file,allow_pickle=False)
    assert tuple(z['games'])==GAMES and tuple(z['blocks'])==BLOCKS
    y = z['reward']
    assert np.allclose(y[:,:,:, :, :, :, :, 3],
                       y[:,:,0:1,0:1,0:1,:,:,3])
    # Every rank-three version has duplicate orientation entries.
    assert np.array_equal(y[:,:,0,:,0],y[:,:,0,:,1])
    assert (z['gaps'] > 0).all()
    assert np.max(z['pre'][:,:,:,0]-z['pre'][:,:,0:1,0]) < 1e-8
    assert (y[...,0] <= y[...,3]+1e-9).all()
    return z


def summary(z):
    # block,game,learner,file,orientation,opponent,exam,metric
    y = z['reward'][...,0].mean(axis=4)
    b = z['baselines'][...,0]
    s = z['skill'].mean(axis=4)
    models = z['methods']
    arms = z['variants']
    a = y[...,1,:7].mean(-1)
    a0 = y[...,0,:7].mean(-1)
    print("Changed opponent, seven structured uses. Gain over uniform play")
    print("learner",*models)
    for i, label in enumerate(arms):
        print(label, np.round(a[:,:,:,i].mean((0,1)),6))
    print("direct",list(zip(z['direct'].tolist(),b[...,1,:7].mean((0,1,3)).round(6).tolist())))
    print("Uniform opponent old structured")
    print(a0.mean((0,1)).round(6))
    for m, learner in enumerate(models):
        gains = a[:,:,m,0,None]-a[:,:,m,:]
        old = a0[:,:,m,0,None]-a0[:,:,m,:]
        print(learner,'steer less competitors, by block')
        for v in (6,7,1,2,3,4,5,8,9):
            print(arms[v], ci(gains[:,:,v].mean(1),6),
                  'uniform',ci(old[:,:,v].mean(1),6))
        print("changed lottery vs random, shuffle, same")
        print(*[ci((y[:,:,m,0,1,7]-y[:,:,m,i,1,7]).mean(1)) for i in (6,7,1)])
        print("own old return change vs same, zero, natural",
              *[ci((s[:,:,m,0,0]-s[:,:,m,i,0]).mean(1)) for i in (1,8,9)])
        print("steer less target, raw, dictionary",
              *[ci((a[:,:,m,0]-b[:,:,i,1,:7].mean(-1)).mean(1)) for i in (5,1,6)])
    print("last vs first gain over shuffling",
          ci((a[:,:,2,0]-a[:,:,2,7]-a[:,:,1,0]+a[:,:,1,7]).mean(1)))
    fit = z['fitted'].mean(4)
    predictors = [z['pre'][:,:,None,:8,q] for q in [0,1]]+[fit[...,:8]]
    for tag, arr in zip(['changed','uniform'],[a,a0]):
        print(tag,'Spearman against actual returns over matched variants')
        X = np.stack([spearman(P,arr[...,:8]) for P in predictors])
        for i, name in enumerate(models):
            print(name, *[ci(x[:,:,i].mean(1),4) for x in X])
        print('deep last across settings, change / state / fitted')
        print(X[:,:,:,2].mean(1).round(4))
    print("Settings by learner steer-shuffle")
    print((a[:,:,:,0]-a[:,:,:,7]).mean(0).round(6))
    print("Settings by learner steer-same")
    print((a[:,:,:,0]-a[:,:,:,1]).mean(0).round(6))
    print("Structured per family, last: steer-shuffle")
    print((y[:,:,2,0,1,:7]-y[:,:,2,7,1,:7]).mean((0,1)).round(6))


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('file',type=Path,nargs='?',default=Path(__file__).with_name('teaching.npz'))
    p.add_argument('--work',type=Path)
    a = p.parse_args()
    if a.work:
        collect(a.work,a.file)
    summary(read(a.file))
