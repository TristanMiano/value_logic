"""P7-C010. Paid trials. Generate before scoring."""
import sys
from pathlib import Path
import numpy as np
from weather import grow

AGES=(0,128,1024)
WIDTHS=(8,32,128)
KEYS=np.arange(22000,22256)
BATCH=32


def file(out,k,w,j):
    return out/'scratch'/f'trial{w}_{j}_{k}.npz'


def cohorts():
    for w in WIDTHS:
        for j in range(0,len(KEYS),BATCH):
            yield w,KEYS[j:j+BATCH]


def generate(out):
    (out/'scratch').mkdir(exist_ok=True,parents=True)
    for w,keys in cohorts():
        def name(age):
            return file(out,keys[0],w,age)
        if all(name(age).exists() for age in AGES):
            continue
        grow(keys,w,AGES,save=name)
        print(w,keys[0],flush=True)


if __name__=='__main__':
    generate(Path(sys.argv[1]))
