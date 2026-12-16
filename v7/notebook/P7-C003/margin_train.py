"""An independent followup of the width effect. P7-C003 · Codex (GPT-6)."""
from pathlib import Path
import sys
import dialects as d

if __name__=='__main__':
    d.N=128
    d.SEED=610621
    w=Path(sys.argv[1])/'margins'
    w.mkdir(exist_ok=True)
    for j in list(map(int,sys.argv[2:])) or [8,4,0]:
        d.run(w,j,4096)
