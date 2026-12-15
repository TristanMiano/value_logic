"""Fresh fits testing the economic roles of a returned appraisal."""
from positions import *
ROLE=['left','right','half','sym']
FIRST,LAST=426901,426937


def compute(folder,seed,steps,verbose):
    f=folder/f'role{seed}.csv'
    if f.exists():
        return
    start=time.monotonic()
    rows=[]
    for arm in ROLE:
        m=train_role(seed,arm,steps)
        out=assess_role(m,seed)
        out.update(compensate(m,seed))
        rows.append(dict(seed=seed,arm=arm,**out))
        if verbose:
            print(arm,*(k+' '+str(round(out[k],4)) for k in
                        ('left','right','equal','fix_both','price_l','price_r',
                         'tree00','tree_cal','tree_best','new_gain','misses')),flush=True)
    output(f,rows)
    print('complete',seed,round(time.monotonic()-start,1),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('folder',type=Path)
    p.add_argument('--start',type=int,default=FIRST)
    p.add_argument('--end',type=int,default=LAST)
    p.add_argument('--steps',type=int,default=5200)
    p.add_argument('--verbose',action='store_true')
    a=p.parse_args()
    a.folder.mkdir(exist_ok=True,parents=True)
    for seed in range(a.start,a.end):
        compute(a.folder,seed,a.steps,a.verbose)
