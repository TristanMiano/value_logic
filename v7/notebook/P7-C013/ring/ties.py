"""Diagnostic on the observed first panel. Codex (GPT-6)."""
import numpy as np
from first import KINDS, RULES, reader, contests, first_max

def compare():
    counts={s:[0,0,0.,0,0] for s in KINDS}
    for seed in range(13013000,13013384):
        rng=np.random.default_rng(seed)
        tables={k:T*rng.choice([-1,1]) for k,T in KINDS.items()}
        p,x,_=contests(rng,512)
        gs=RULES[rng.integers(len(RULES),size=len(p))]
        for which,T in tables.items():
            rec=x@T.T@reader(T,noise=0)
            for goals in (gs,-gs):
                # Every entry in this reference is integral in units of 1/128.
                ref=np.einsum('sij,sj->si',goals,x)*128
                assert np.array_equal(ref,ref.round())
                score=np.einsum('sij,sj->si',goals,rec)
                move=first_max(score)
                target=ref.argmax(axis=1)
                lost=ref.max(axis=1)-ref[np.arange(len(ref)),move]
                assert np.max(lost)==0
                assert np.array_equal(np.rint(139*score),ref)
                row=counts[which]
                row[0]+=len(x)
                row[1]+=int((move!=target).sum())
                row[2]=float(max(row[2],np.max(np.abs(139*score-ref))))
                row[3]+=int((np.round(score,9).argmax(axis=1)!=target).sum())
                row[4]+=int((np.sum(ref==ref.max(axis=1,keepdims=True),axis=1)>1).sum())
    print('columns: plays, altered ties, largest error in integer units, mismatches rounding at 9, actual ties')
    print(counts)
if __name__=='__main__':
    compare()
