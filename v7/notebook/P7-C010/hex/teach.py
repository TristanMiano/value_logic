"""P7-C010. Fit all fourteen teachers, both independent histories simultaneously."""
import sys,time
from pathlib import Path
from academy import train,MENU

AGES=(0,128,512,1536)
WIDTHS=(24,112)


if __name__=='__main__':
    root=Path(sys.argv[1])
    for key in range(int(sys.argv[2]),int(sys.argv[3])):
        for w in WIDTHS:
            t=time.perf_counter()
            train(root,key,w,MENU,AGES,skip=True)
            print(key,w,round(time.perf_counter()-t,2),flush=True)
