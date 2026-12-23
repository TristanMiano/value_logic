"""Audit a discrepancy in a mathematically exact sign-change control.
First panel had a nonzero maximum only at index six in groups of eight.
Use identical copies, mirrored copies and thread intervention. At the long
checkpoint, check the *mass* of reversals, not only max logit differences.
Retain the first 16 old blocks and another 32 unseen blocks for comparison.
Exploratory diagnostic, no further tests of the original margins. Codex (GPT-6).
"""
from pathlib import Path
import sys
import numpy as np
import torch
from boards import ROWS,law,dump,L
import lessons

script=lessons.scripts
forward=lessons.activations

def same(*args):
    a,b,c=script(*args)
    for x in (a,b,c):
        x[4]=x[0]
    return a,b,c

def run(dst):
    dst.mkdir(exist_ok=True,parents=True)
    rows=[]
    for name in ROWS:
        p=law(ROWS[name]).sum(axis=1)
        for width in (6,48):
            for g in (0,8,64,72,80,88):
                for n,mirror in [(4,True),(4,False),(1,True)]:
                    torch.set_num_threads(n)
                    lessons.scripts=script if mirror else same
                    def probe(z,params):
                        h,u,out=forward(z,params)
                        if not torch.is_grad_enabled() and z.shape[1]==L:
                            probe.record.append(tuple(x.numpy().copy() for x in (h,u,out)))
                        return h,u,out
                    probe.record=[]
                    lessons.activations=probe
                    lessons.repeat(name,width,range(g,g+8))
                    assert len(probe.record)==4
                    s=-1 if mirror else 1
                    h,u,t=probe.record[-1]
                    for k in range(8):
                        i=k*5
                        j=i+4
                        lo=t[i]
                        hi=t[j]*s
                        d=(lo>=0)!=(hi>=0)
                        def cka(x):
                            a,b=x[[i,j]].astype(float)
                            a=(a-p@a)*np.sqrt(p[:,None])
                            b=(b-p@b)*np.sqrt(p[:,None])
                            return np.linalg.norm(a.T@b)**2/(
                                np.linalg.norm(a.T@a)*np.linalg.norm(b.T@b))
                        rows.append([name,width,n,'reverse' if mirror else 'same',
                                     g+k,k,int(g>=64),np.max(abs(lo-hi)),float(p@d),
                                     cka(h),cka(u)])
                print(name,width,g,flush=True)
    dump(dst/'mirror.csv',['board','width','threads','assignment','block','slot','fresh',
                           'max_score','weighted_disagreement','cka1','cka2'],rows)

if __name__=='__main__':run(Path(sys.argv[1]))
