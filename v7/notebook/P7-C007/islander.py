"""Convert promising solutions to independently checkable integer enclosures."""
import argparse
import json
from pathlib import Path
import numpy as np
from barriers import check
from havens import find
from support import table


def witness(path, band, scope='wide', gen=-1, swap=False):
    z = np.load(path)
    genomes = z['pop'][:,gen]
    if swap:
        perm = np.array([0,2,1,3])
        genomes = genomes[:,perm][:,:,np.r_[[0,1],perm+2,perm+6]]
    result = find(genomes,band,scope,relay=True)
    if result is None:
        return
    idx,low,high,bottom,top = result
    for i,l,h in zip(idx,low,high):
        yield dict(task=z['task'].item(),seed=int(z['seeds'][i]),gen=int(z['gens'][gen]),
                   swap=bool(swap),index=int(i),key=int(z['key']),
                   genes=[[x.hex() for x in r] for r in genomes[i]],
                   lower=[[x.hex() for x in r] for r in l],
                   upper=[[x.hex() for x in r] for r in h],
                   prices_low=list(map(str,bottom)),prices_high=list(map(str,top)))


def check_series(folder, tasks, save, scope='wide', band=.01):
    entries = []
    for name in tasks:
        path = folder/'scratch'/('island_'+name+'.npz')
        for swap in (False,True):
            for item in witness(path,band,scope,swap=swap):
                check(item)
                both = True
                try:
                    check(item,True)
                except ArithmeticError:
                    both = False
                entries.append({k:item[k] for k in list(item)[:6]} | dict(
                    span=scope, premium=band, tracking=int(both)))
                if both and save is not None:
                    save.write_text(json.dumps(item,indent=2)+'\n',encoding='utf-8',newline='\n')
                    save = None
    return entries


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('folder',type=Path)
    p.add_argument('tasks',nargs='+')
    p.add_argument('--write',type=Path)
    p.add_argument('--scope',default='wide')
    p.add_argument('--band',default=.01,type=float)
    a = p.parse_args()
    rows = check_series(a.folder,a.tasks,a.write,a.scope,a.band)
    if rows:
        table(a.folder,'barriers_'+a.scope,rows)
    print(len(rows),sum(x['tracking'] for x in rows))
