"""Separate game prefixes for teachers and pupils. Keep everything large outside Git."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import time
import numpy as np

import later
from support import child,table

PLAN = dict(
    a=(16384,6,6,-1), b=(16384,6,6,-1),
    study=(4096,7,7,-1), deeper=(768,8,8,-1),
    # Reserved tests, including one-style games.
    fast=(2048,6,6,2), plain=(2048,7,7,0), hold=(2048,7,7,-1),
    theory=(384,8,8,-1),
    practice=(4096,6,6,-1),
    fifth=(6144,5,5,-1))


def keycodes(board):
    # Exact binary coding in active colors including empties.
    size = board.shape[1]
    best = None
    for z in range(4):
        for mat in (board,board.transpose(0,2,1)):
            cells = mat.reshape(len(board),-1)
            bits = np.packbits(np.hstack([cells==1,cells==-1]),axis=1)
            # minimum by fixed-width unsigned byte order
            if best is None:
                best = bits
            else:
                mask = np.argmax(bits!=best,axis=1)
                row = np.arange(len(bits))
                take = bits[row,mask]<best[row,mask]
                best[take] = bits[take]
        board = np.rot90(board,axes=(1,2))
    return np.ascontiguousarray(best)


def folder(root,n,trial):
    return Path(root)/'boards'/str(n)/f'{trial:04d}'


def generate(req):
    root,n,trial,items = req
    start = time.perf_counter()
    hashes = []
    dest = folder(root,n,trial)
    dest.mkdir(exist_ok=True,parents=True)
    for item in items:
        key = child(517021,n,trial,list(PLAN).index(item))
        f = dest/(item+'.npz')
        count,lo,hi,prior = PLAN[item]
        if f.exists():
            with np.load(f) as z:
                assert int(z['seed'])==key and z['v'].shape==(count,2,later.SIZE,later.N)
                tag = z['tag']
        else:
            bank = later.games(n,key,count,lo,hi,prior)
            tag = keycodes(bank['x'])
            target = f.with_suffix('.part')
            with open(target,'wb') as stream:
                np.savez_compressed(stream,seed=key,tag=tag,**bank)
            target.replace(f)
        hashes.append(tag)
    tags = np.concatenate(hashes,axis=0)
    return n,trial,round(time.perf_counter()-start,2),len(tags)


def audit(root,sizes,trials,items):
    rows = []
    for n in sizes:
        codes = []
        for trial in trials:
            for item in items:
                path = folder(root,n,trial)/(item+'.npz')
                with np.load(path) as z:
                    x = z['tag']
                    m = z['mass'].astype(np.int64)
                    codes.append(x)
                    rows.append(dict(n=n,trial=trial,role=item,seed=int(z['seed']),cases=len(x),
                                     visits=m[:,:,0].sum(),ends=m[:,:,1].sum()))
        arr = np.concatenate(codes,axis=0)
        ordered = arr.view('V'+str(arr.shape[1])).ravel()
        unique = len(np.unique(ordered))
        print(n,len(arr),'duplicates',len(arr)-unique,flush=True)
    table(root,'catalogue',rows)


def run(folder,sizes,begin,end,items,jobs):
    tasks = [(folder,n,i,items) for i in range(begin,end) for n in sizes]
    with ProcessPoolExecutor(max_workers=jobs) as pool:
        for j,status in enumerate(pool.map(generate,tasks)):
            print(j,*status,flush=True)
    audit(folder,sizes,range(begin,end),items)


if __name__=='__main__':
    p = argparse.ArgumentParser()
    p.add_argument('root',type=Path)
    p.add_argument('--sizes',type=int,nargs='+',default=[12,16])
    p.add_argument('--first',type=int,default=0)
    p.add_argument('--last',type=int,default=4)
    p.add_argument('--items',nargs='+',default=['a','b','study','deeper'])
    p.add_argument('--jobs',type=int,default=10)
    a = p.parse_args()
    run(a.root,a.sizes,a.first,a.last,a.items,a.jobs)
