"""Fixed counterfactual price schedules in each independently trained school."""
from pathlib import Path
import sys
import numpy as np
from instruction import thresholds, pack
from sectors import data
from tutors import room

WIDTHS = (16,4,64)
KEYS = ("dc","seoul","road","power")
START,N,CHUNK = 31501,96,8


def path(tmp,key,width):
    return tmp/f"succession_{key}_{width}.npz"


def run(work,key,width,c):
    fitted = np.concatenate([thresholds(c,width,range(k,k+CHUNK)) for k in range(START,START+N,CHUNK)])
    base = c.base[c.b:].T
    actual = c.y[c.b:].T
    assert np.all((fitted>=0)&(fitted<=1))
    assert np.all((actual>=0)&(actual<=1))
    assert np.all((base>=0)&(base<=1))
    np.savez(path(work,key,width),fit=fitted,base=base,y=actual,
             program=pack(fitted),plain=pack(base))
    print(key,width,"ok",flush=True)


if __name__=="__main__":
    tmp,key = Path(sys.argv[1]),sys.argv[2]
    b = room(data(tmp)[key])
    for width in WIDTHS:
        run(tmp,key,width,b)
