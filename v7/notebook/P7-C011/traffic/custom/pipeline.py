"""Choose measurements before developing a comparative-income judge."""
from council import *
SIZE0=4
NB=80
SEED=137101


def go(a,root):
    from breed import train
    from states import markets
    options=markets()
    for s in options.values():s.centered=1.-a
    train(Path(root)/str(a),NB,SIZE0,SEED,768,items=options)


if __name__=='__main__':
    for value in CODES:go(value,sys.argv[1])
