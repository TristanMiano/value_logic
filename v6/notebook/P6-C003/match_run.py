"""Unlabeled interventions on wide files, both schedules."""
from pathlib import Path
import sys
from match import *
from estimates import ci, boot, wilson

SEEDS = range(63800,63832)
KINDS = ('shared.deep','linear')
BOOK = ('full','red')


def run(base,k):
    folder = Path(base)/str(k)
    folder.mkdir(parents=True,exist_ok=True)
    for seed in SEEDS:
        out = folder/f"{seed}.npz"
        if out.exists():
            continue
        cal, tests = files(seed)
        rows = []
        for book in BOOK:
            net = next(train(seed,book,12,KINDS[k],steps=(1800,)))[1]
            rows.append([trial(net,x,book,cal) for x in tests])
        arrays = {name:np.asarray([[trial[j] for trial in a] for a in rows])
                  for j,name in enumerate(['regret','costs','bound','probes'])}
        assert all(np.all(np.isfinite(a)) for a in arrays.values())
        tmp = out.with_suffix('.tmp.npz')
        np.savez_compressed(tmp,**arrays)
        tmp.replace(out)
        print(k,seed,flush=True)


def records(base,k):
    arr = []
    for s in SEEDS:
        with np.load(Path(base)/str(k)/f"{s}.npz") as f:
            arr.append(dict(f.items()))
    return {key: np.stack([z[key] for z in arr]) for key in arr[0]}


def report(base):
    print(METHODS)
    for k,kind in enumerate(KINDS):
        r = records(base,k)
        print(kind, 'probe validation squared errors', r['probes'].mean((0,1,2)))
        for i,book in enumerate(BOOK):
            for j,task in enumerate(['closed','iid']):
                y = r['regret'][:,i,j]
                m = {label:y[:,t,0] for t,label in enumerate(METHODS)}
                print(book,task,np.round(y.mean(0).T,5))
                print('proof and costs',np.round(r['bound'][:,i,j].mean(),5),
                      r['costs'][:,i,j].mean((0,1)).round(5))
                for key in ('raw','hidden','tallies','diff','nearest','allbid','ols','keep','pca'):
                    z = m[key]-m['bid']
                    print(key,'vs bid',ci(z, .025 if key in ['raw','diff'] else .05,5),
                          'wins', int((z>0).sum()),'losses',int((z<0).sum()))
                for key in ('bid','ols','pca','diff'):
                    print(key,'absolute',ci(m[key],digits=5),wilson(m[key]<.5))
                print('ordinary forecasts vs best fitted choice per fit',
                      ci(np.minimum(m['diff'],m['tallies'])-m['bid'],digits=5))
                print('primary bootstrap',*[boot(m[key]-m['bid'],alpha=.025) for key in ['raw','diff']])


if __name__=='__main__':
    if len(sys.argv)>2:
        run(sys.argv[1],int(sys.argv[2]))
    else:
        report(sys.argv[1])
