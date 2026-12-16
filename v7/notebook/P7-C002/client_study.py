"""Fresh source and purchaser histories for the transfer comparison."""
from pathlib import Path
import sys
from weather import study

RATES=[.02,.12,.21,.36,.46,.5,.54,.64,.79,.88,.98]
SERVICES=['net-8-full-square','net-8-full-income','known']
SEED=9981209


if __name__=='__main__':
    study(Path(sys.argv[1]),RATES,96,1536,64,SEED,'client',[SERVICES[int(sys.argv[2])]])
