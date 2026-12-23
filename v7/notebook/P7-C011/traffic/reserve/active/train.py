"""Unseen reserve histories for the follow-up to check.md. Requires original GPU environment."""
from pathlib import Path
from itertools import product
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from states import Market

KEY = 157201
BLOCKS, SIZE = 32, 4
ROSTER = list(product([.215,.345,.495],[4.4,6.85,10.25],[-1.,1.],[.2,1.]))


def conditions():
    return {f'm{i:02d}': Market(weight=l,beta=b,link=e*a)
            for i,(l,b,e,a) in enumerate(ROSTER)}


if __name__=='__main__':
    from breed import train
    train(sys.argv[1],BLOCKS,SIZE,KEY,768,items=conditions())
