"""Can old judgments tell us which game the judge is playing?
P7-C013 · Codex (GPT-6) · No opponent labels are used by the readers.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'ring'))
import numpy as np
from channel import games,reader
from scipy.stats import rankdata

T=games()
S=T[:16]
C=S@S.transpose(0,2,1)
SIG=.15
M=(1+11/128)*C/132+SIG**2*np.eye(11)
READ=np.stack([reader(t) for t in S])
# Gaussian working approximation for deciding between covariances.
INV=np.linalg.inv(M)
LOG=np.linalg.slogdet(M)[1]
VAR=M[0,0,0]
RANKC=6/np.pi*np.arcsin(.5*M/VAR)

def fit(y,rank=False):
    """Batch, history index, hand. Returns paired sign, simple, two-stage, full signs."""
    n=y.shape[1]
    if rank:
        z=rankdata(y,axis=1)/(n+1)-.5
    else:
        z=y
    m=z.transpose(0,2,1)@z/n
    if rank:
        lab=((12*m[:,None]-RANKC)**2).sum(axis=(2,3)).argmin(axis=1)
    else:
        lab=(np.einsum('bij,kji->bk',m,INV)+LOG).argmin(axis=1)
    # Least-squares projection of third moments onto all cyclic tournaments.
    moment=(z*z).transpose(0,2,1)@z/n
    value=np.einsum('bij,kij->bk',moment,S)
    cand=np.abs(value).argmax(axis=1)
    vote=value[np.arange(len(lab)),lab]
    rich=((z@READ[lab])**3).sum(axis=(1,2))
    msign=(value[np.arange(len(lab)),cand]>0)
    def pick(c,v):
        return np.where(v,c,31-c)
    return {"pair":lab, "direct":pick(cand,msign),
            "moment":pick(lab,vote>0), "inverse":pick(lab,rich>0)}

def generate(rng,labels,size,sig=SIG):
    p=rng.dirichlet(np.ones(11),size=(len(labels),size))
    x=rng.multinomial(128,p)/128.
    y=x@T[labels].transpose(0,2,1)+sig*rng.normal(size=x.shape)
    return y

def pilot():
    rng=np.random.default_rng(13025000)
    labels=rng.integers(32,size=256)
    y=generate(rng,labels,2048)
    print('pair, direct, two-stage moment, two-stage inversion')
    for n in (8,32,128,512,2048):
        for rank in (False,True):
            v=fit(y[:,:n],rank)
            print(n,rank,' '.join(f'{np.mean(l==(labels if k!="pair" else np.minimum(labels,31-labels))):.3f}' for k,l in v.items()))

if __name__=='__main__':pilot()
