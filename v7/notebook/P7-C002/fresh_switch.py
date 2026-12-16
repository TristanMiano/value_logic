"""Controlled block series with fresh histories. See switch_lock.md."""
from pathlib import Path
import sys
from weather import study

RATES=[0.,.005,.01,.02,.05,.1,.2,.3,.35,.375,.4,.5,.6,.625,.65,.7,.8,.9,.95,1.]
METHODS=['known','grid','linked','separate','net-1-full-square','net-8-full-square',
         'net-8-pooled-square','net-8-full-income','net-8-full-log','net-8-full-square-fixed']
GROUPS=[METHODS[:2],METHODS[2:4]+METHODS[-1:],METHODS[4:6],METHODS[6:8],METHODS[8:9]]
SEED=1882223
PAIRS=64
LENGTH=1536
SIZE=96
NAME='wind'


if __name__=='__main__':
    study(Path(sys.argv[1]),RATES,PAIRS,LENGTH,SIZE,SEED,NAME,GROUPS[int(sys.argv[2])])
