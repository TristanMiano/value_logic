"""P7-C010. Generate buyers on new histories for the archive interventions."""
from pathlib import Path
import numpy as np
import sys
from trial import WIDTHS,AGES,BATCH,file,grow

KEYS=np.arange(23000,23256)


def generate(out):
    (out/'scratch').mkdir(exist_ok=True,parents=True)
    for j in range(0,len(KEYS),BATCH):
        keys=KEYS[j:j+BATCH]
        for w in WIDTHS:
            def name(age):
                return file(out,keys[0],w,age)
            if not all(name(age).exists() for age in AGES):
                grow(keys,w,AGES,save=name)
            print(w,keys[0],flush=True)


if __name__=='__main__':
    generate(Path(sys.argv[1]))
