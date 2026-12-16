from pathlib import Path
import sys
from dominated import *
from estimates import ci, wilson, boot
SEEDS=range(65800,65832)
COLUMNS=['ordinary','donor','loss','right','false','excess','inert','move','response','bend','weight','noise','output']


def run(folder,duty):
    base=Path(folder)/duty
    base.mkdir(parents=True,exist_ok=True)
    for seed in SEEDS:
        path=base/f'{seed}.npy'
        if path.exists():
            continue
        v=np.stack([inspect(seed,duty,role) for role in (0,1)])
        assert np.isfinite(v).all()
        tmp=path.with_suffix('.tmp.npy')
        np.save(tmp,v)
        tmp.replace(path)
        print(seed,duty,flush=True)


def panel_data(folder,d):
    return np.stack([np.load(Path(folder)/d/f'{s}.npy') for s in SEEDS]).mean(1)


def report(folder):
    print(COLUMNS,ARMS)
    for duty in DUTIES:
        y=panel_data(folder,duty)
        b,h=y[:,0],y[:,1]
        print(duty,y.mean(0).round(4))
        for l,r in [('concentration',h[:,5]-b[:,5]),('savings',b[:,2]-h[:,2]),
                    ('over terminal',h[:,12]-h[:,2]),
                    ('move winner vs fixed mean',y[:,3,7]-y[:,2,7]),
                    ('weight increase',h[:,10]-b[:,10])]:
            print(l,ci(r,.025),boot(r,alpha=.025).round(4),wilson(r>0))


if __name__=='__main__':
    if len(sys.argv)>2:
        run(sys.argv[1],sys.argv[2])
    else:
        report(sys.argv[1])
