"""Train a new set of pairable price reviewers, including pure commercial histories."""
from mandates import *
BLOCK=112
QSIZE=4
KEY=201601
NAMES=('clear','duty','past','thin','slim','narrow','told','task','held')


def roles():
    return dict(zip(NAMES,[
        Regime(independent=1.),Regime(goal=2,independent=1.),
        Regime(independent=1.,hide=2),Regime(independent=1.,neural=False),
        Regime(independent=1.,goal=2,neural=False),
        Regime(independent=1.,hide=2,neural=False),
        Regime(independent=1.,goal=1),Regime(independent=1.,goal=3),
        Regime(independent=1.,goal=4)]))


if __name__=='__main__':
    from renew import run
    run(sys.argv[1],KEY,BLOCK,QSIZE,roles())
