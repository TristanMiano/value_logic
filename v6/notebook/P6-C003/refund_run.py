from pathlib import Path
import sys
from refund import *
from estimates import ci, wilson, boot

SEEDS = range(63400,63440)
FAMILIES = (('shared.deep',4),('shared.deep',12),('linear',4),('linear',12))
DUTIES = ('refund','direct')
ITEMS = ['old','refund','new','other','old3','need3','opposite3','all1','all3','gap3']


def measure(es, role):
    old = table('red').flatten()
    first = needed(role).flatten()
    second = needed(1-role).flatten()
    old3 = access(3,'red')[0].all(1)
    new3 = needs_at_front(role)
    other3 = needs_at_front(1-role)
    # Regret on old training, paired receipts, one-step and longer uses.
    return np.asarray([
        .5*(es[0].mean()+es[1][old].mean()),es[2][demo_masks(role)].mean(),
        es[1][first].mean(),es[1][second].mean(),es[3][old3].mean(),
        es[3][new3].mean(),es[3][other3].mean(),es[1].mean(),es[3].mean(),
        es[3][~(old3 | new3 | other3)].mean()])


def seed_run(seed, f):
    kind, width = FAMILIES[f]
    x = cases(1024,torch.Generator().manual_seed(seed+145400))
    rows = []
    for duty in DUTIES:
        for role in (0,1):
            row = []
            for step, net in returns(seed, role, duty, kind=kind, width=width):
                row.append(measure(errors(net,x), role))
            rows.append(row)
    return np.asarray(rows).reshape(2,2,len(CHECKS),len(ITEMS))


def main(folder, f):
    base = Path(folder)/str(f)
    base.mkdir(parents=True,exist_ok=True)
    for seed in SEEDS:
        out = base/f"{seed}.npy"
        if not out.exists():
            arr = seed_run(seed, f)
            assert np.isfinite(arr).all()
            stage = out.with_suffix(".tmp.npy")
            np.save(stage,arr)
            stage.replace(out)
            print(seed, f, flush=True)


def load_records(folder, f):
    return np.stack([np.load(Path(folder)/str(f)/f"{s}.npy") for s in SEEDS])


def summary(folder):
    for f, fam in enumerate(FAMILIES):
        rows = load_records(folder,f)
        both = rows[:,:,:,-1]
        z = both.mean(2)
        print(fam, ITEMS)
        for i, duty in enumerate(DUTIES):
            y = z[:,i]
            print(duty, np.round(y.mean(0),4))
            for k in (2,5):
                d = y[:,k+1] - y[:,k]
                print(ITEMS[k], ci(y[:,k]), ci(d,.025), boot(d,alpha=.025),
                      'both roles', wilson((both[:,i,:,k+1] - both[:,i,:,k] > 0).all(-1)))
            print('trained, old3, new/success, both new and 3, all3',
                  *(wilson(w) for w in [(y[:,0]<.1), (y[:,4]<.5), (y[:,2]<.5),
                                         (y[:,2]<.5)&(y[:,5]<.5), (y[:,8]<.5)]))
        print('refund minus direct', [(ITEMS[j], ci(z[:,0,j]-z[:,1,j])) for j in [2,4,5,8]])
        print('trajectories, refund', np.round(rows[:,0].mean((0,1)),3))


if __name__ == "__main__":
    if len(sys.argv) == 3:
        main(sys.argv[1],int(sys.argv[2]))
    else:
        summary(sys.argv[1])
