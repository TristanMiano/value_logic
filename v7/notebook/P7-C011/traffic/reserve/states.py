"""Evolve both historical service standards in each of 16 settlements."""
from copies import *
from dataclasses import dataclass
from itertools import product
FEES=[.18,.30,.42,.54]
DEMAND=[4.,5.5,7.75,11.]
TYPES=list(product(FEES,DEMAND))
GOVT=list(product(TYPES,[-1.,1.]))


@dataclass
class Market(School):
    beta: float=4.
    centered: bool=False


def markets(centered=False):
    return {f'm{j:02d}':Market(weight=weight,link=e,beta=b,centered=centered) for j,((weight,b),e) in enumerate(GOVT)}


if __name__=='__main__':
    from breed import train
    train(sys.argv[1],*map(int,sys.argv[3:]),items=markets(bool(int(sys.argv[2]))))
