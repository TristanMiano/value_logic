"""P7-C010. Earlier wealth of new clients. No supervisors yet."""
import sys
from pathlib import Path
import numpy as np
from bench_live import hearing
from bench_fit import units,history,linear,loss,price

NEW=np.arange(25000,25512)


def first_half(out):
    d=out/'scratch'
    d.mkdir(parents=True,exist_ok=True)
    direct=linear(history(0,NEW))
    rules=units(history(13,NEW),NEW,24)[1024]
    a=float(price(13))+loss(direct,0)-loss(rules,13)
    p,paid=hearing(rules,13,a,n=64,stream=365819)
    np.savez(d/'appeal.npz',scores=p,paid=paid,keys=NEW,rules=rules,initial=a)


if __name__=='__main__':
    first_half(Path(sys.argv[1]))
