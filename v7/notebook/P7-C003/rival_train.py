"""Fresh managers for costly cross-appointment. P7-C003 · Codex (GPT-6)."""
from pathlib import Path
import sys
import dialects as d

if __name__=='__main__':
    d.N=128
    d.SEED=61154911
    w=Path(sys.argv[1])/'delegates'
    w.mkdir(exist_ok=True)
    for j in list(map(int,sys.argv[2:])) or [4,5,13,0,1,12]:
        d.run(w,j)
