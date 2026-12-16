"""CIFAR-10H responses, no images. Analysis cache stays outside the checkout."""
import csv
import hashlib
from pathlib import Path
import sys
import zipfile
import numpy as np

V5=Path(__file__).resolve().parents[3]/"v5/notebook/P5-C005"
sys.path.insert(0,str(V5))
from vote_data import DIGEST
sys.path.pop(0)

FILES=['cifar10h-raw.zip','cifar10h-counts.npy']
ORDER=np.asarray(sorted(range(10000),
       key=lambda n:hashlib.sha256(f"P5-C005/crowd/{n}".encode()).digest()))
BASE=slice(0,1000)
LEARN=slice(1000,5000)
CHECK=slice(5000,7500)
RESERVE=slice(7500,10000)


def read(folder):
    raw,counts=[Path(folder)/f for f in FILES]
    for f in [raw,counts]:
        assert hashlib.sha256(f.read_bytes()).hexdigest()==DIGEST[f.name]
    with zipfile.ZipFile(raw) as z, z.open("cifar10h-raw.csv") as s:
        f=csv.reader(row.decode() for row in s)
        hdr=next(f)
        assert hdr[11]=='reaction_time' and hdr[8]=='cifar10_test_test_idx'
        allrows=np.asarray([(int(r[8]),int(r[0]),int(r[1]),int(r[6]),int(r[11]),int(r[5]),
                           int(r[2]),int(r[7])) for r in f],dtype='int64')
    item,user,trial,label,rt,ref,attention,right=allrows.T
    check=item<0
    assert (attention==check).all()
    assert (right==(label==ref)).all()
    assert np.all(np.bincount(user[check])==10)
    passed=np.bincount(user[check],weights=right[check])>=8
    use=~check&passed[user]
    assert (np.bincount(10*item[use]+label[use],minlength=100000).reshape(10000,10)
            ==np.load(counts,allow_pickle=False)).all()
    assert len(np.unique(10000*user[~check]+item[~check]))==(~check).sum()
    truth=np.full(10000,-1)
    truth[item[use]]=ref[use]
    assert (truth>=0).all() and np.array_equal(truth[item[use]],ref[use])
    # Work in hashed order for direct correspondence with P5-C005.
    idx=np.argsort(ORDER)[np.maximum(item,0)]
    rows=np.flatnonzero(use)
    freq=np.bincount(idx[use])
    assert freq.min()>=4
    p=rows[np.argsort(idx[use],kind='stable')]
    ids=idx[p]
    loc=np.arange(len(p))-np.repeat(freq.cumsum()-freq,freq)
    def array(v):
        a=np.full((len(freq),freq.max()),-1,dtype='int32')
        a[ids,loc]=v[p]
        return a
    return dict(label=array(label),worker=array(user),time=array(rt),tr=array(trial),
                count=freq,truth=truth[ORDER])


def summarize(arr):
    c=arr['count'][LEARN]
    a=arr['label'][LEARN]
    mask=a>=0
    n=arr['time'][LEARN][mask]
    ref=arr['truth'][LEARN]
    cols=np.stack([(a==j).sum(1) for j in range(10)],1)
    k=(cols>0).sum(1)
    hist=np.bincount(arr['worker'][BASE].flatten()[arr['label'][BASE].flatten()>=0])
    print('Support on learning side only, reviews, correct, counts per case',mask.sum(),
          (a==ref[:,None]).sum()/mask.sum(),np.quantile(c,[0,.5,1]))
    print('Times, training',np.quantile(n,[0,.001,.01,.05,.5,.95,.99,1]))
    print('Baseline counts',np.quantile(hist[hist>0],[0,.1,.5,.9,1]))
    print('number of classes',np.bincount(k))
    print('eligible pairs',np.sum(c*c-(cols**2).sum(1))//2)
    print('cases with first two disputed, first three all distinct in release order',
          np.mean(a[:,0]!=a[:,1]),np.mean((a[:,0]!=a[:,1])&(a[:,0]!=a[:,2])&(a[:,1]!=a[:,2])))


def load(folder):
    with np.load(Path(folder)/'panel.npz',allow_pickle=False) as f:
        return {k:f[k] for k in f.files}


if __name__=='__main__':
    source,dest=map(Path,sys.argv[1:])
    dest.mkdir(parents=True,exist_ok=True)
    assert not dest.resolve().is_relative_to(V5.parents[2])
    records=read(source)
    summarize(records)
    np.savez(dest/'panel.npz',**records)
