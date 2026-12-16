"""Independent restarts and coupled histories for the subsidy prediction."""
from pathlib import Path
import sys
import numpy as np
from grants import WORLDS, TRACK, competition, score

NEW = 512


def grow(work):
    for index in (3,4):
        saved, generations, bank = [], [], None
        for block in range(8):
            path,bank = competition(WORLDS[index],'personal',[7301571, block],
                                    start=bank,count=NEW)
            saved.extend(path if block==0 else path[1:])
            generations.extend((64*block+k) for k in TRACK if k or not block)
        vals = score(np.stack(saved),WORLDS[index],'personal')
        assert np.all(np.diff(vals,axis=0)>=-1e-10)
        np.savez(work/f'basin_{index}.npz',path=np.stack(saved),
                 bank=bank, generation=generations)
        print(index,flush=True)


if __name__=='__main__':
    grow(Path(sys.argv[1]))
