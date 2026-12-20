"""Independent small controls and replay checks for the provisioning study."""
from itertools import product
from pathlib import Path
import sys
import numpy as np
import banks as b


def partitions(n, prefix=(0,)):
    if len(prefix)==n:
        yield prefix
    else:
        for k in range(max(prefix)+2):
            yield from partitions(n,prefix+(k,))


def naive(f):
    n = f.shape[1]
    pairs = [(a,c) for a in range(n) for c in range(a)]
    valid = []
    for label in partitions(n):
        if max(label) in (0,n-1):
            continue
        for a,c in pairs:
            if label[a]==label[c] and any(label[row[a]]!=label[row[c]] for row in f):
                break
        else:
            valid.append(max(label)+1)
    return sorted(valid)


def known():
    expected={'free':[2]*3+[4]*3, 'need':[2,4,4], 'tool':[2,4], 'loop':[]}
    rng=np.random.default_rng(171)
    for key, values in expected.items():
        f,p,o=b.habitat(key)
        assert naive(f)==values
        # The explicitly directed parent compares both foods with a remembered
        # preferred food. Permute its state labels (keep birth synchronized).
        x=np.empty((14,8),dtype=np.int32)
        order=np.r_[0,rng.permutation(7)+1]
        x[:12,order]=order[f]
        for s in range(8):
            likes = np.array([int((s&1)==i) for i in [0,1]])
            for k in range(2):
                leftmost = (s>>(k+1)) & 1
                x[12+k,order[s]]=int(likes[leftmost^1]>likes[leftmost])
        d=b.diagnose(x,f,p,o)
        assert d['perfect'] and d['raw_part']==bool(values)
        assert d['bits']==d['raw_bits']==values.count(2)
        assert abs(d['diet_loss']-d['truth_loss']) < 1e-9
        # A contextual policy attending only to orders merges distinct worlds.
        order_bit=o[0]+2*o[1]
        fail=any(len(set(order_bit[row[order_bit==c]]))>1 for row in f for c in range(4))
        assert fail
        # Tiny exact-word fitness against a completely different implementation.
        for states in [5,8,9]:
            a=rng.integers(0,states,(14,states),dtype=np.int32)
            a[12:] %= 2
            raw, mini, *_=b.reduce_machine(a,f)
            if states<=8:
                for z in [raw,mini]:
                    sizes=naive(z)
                    assert bool(sizes)==b.has_part(z) and sizes.count(2)==b.bits(z)
            val=0.
            for word in product(range(12),repeat=3):
                s=w=0
                for j in (*word,0):
                    val+=np.mean(a[12:,s]==o[:,w])
                    s,w=a[j,s],f[j,w]
            assert abs(val/(4*12**3)-b.score(a,f,p,o,4,0))<1e-11
    # Include artificial positive partitions on arbitrary tiny alphabets.
    for _ in range(125):
        n=rng.integers(3,8)
        f=rng.integers(0,n,(rng.integers(1,5),n),dtype=np.int32)
        sizes=naive(f)
        assert bool(sizes)==b.has_part(f) and sizes.count(2)==b.bits(f)


def verify(out):
    import csv
    with (out/'tables/bank_tests_units.csv').open() as stream:
        unit=list(csv.DictReader(stream))
    for h,label in zip(b.PARENTS, ['three','diet','map','mutual']):
        f,_,o=b.habitat(h)
        pack=np.load(out/'scratch'/f'banks_{h}_16_0_0.5.npz')
        for seed,row,a in zip(pack['seed'],unit,pack['x'][:,-1]):
            assert int(row['index'])==seed
            seen=np.zeros((a.shape[-1],8),bool)
            seen[0,0]=True
            while True:
                before=seen.copy()
                j,w=np.where(before)
                for k,fn in enumerate(f):
                    seen[a[k,j],fn[w]]=True
                if np.array_equal(seen,before):
                    break
            j,w=np.where(seen)
            good=bool((a[12:,j]==o[:,w]).all())
            assert good==float(row[label])


if __name__=='__main__':
    known()
    if len(sys.argv)>1:
        verify(Path(sys.argv[1]))
    print('Food and preference control, partition tests, histories and fitness OK.')
