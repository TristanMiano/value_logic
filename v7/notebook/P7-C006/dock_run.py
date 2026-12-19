"""Generate the registered sweep of uncentered learners."""
from pathlib import Path
import sys
from dock_learn import main

if __name__=='__main__':
    for sign in (False,True):
        for h,alt in [(.34,False),(.85,True)]+(
            [(h,False) for h in (.45,.49,.50,.51,.55,.66)] if sign else []):
            print('Start',sign,h,alt,flush=True)
            main(Path(sys.argv[1]),'cuda',144,24,61700,61476,sign,h,alt)
