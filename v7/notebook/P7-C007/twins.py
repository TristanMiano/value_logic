"""Locate duplicate boards across or within independent research blocks."""
import sys
from pathlib import Path
import numpy as np
from clubs import folder


def locate(root):
    tags,groups=[],[]
    for i in range(700,764):
        for name in ['a','practice','study','hold','plain','fast']:
            with np.load(folder(root,8,i)/(name+'.npz')) as f:
                z=f['tag']
                groups.append((len(z),i,name))
                tags.append(z)
    rows=np.concatenate(tags,axis=0)
    n=np.cumsum([r[0] for r in groups])
    _,ix,count=np.unique(rows.view('V16').ravel(),return_inverse=True,return_counts=True)
    assert rows.shape[1]==16
    for t in np.where(count>1)[0]:
        pair=[]
        for k in np.where(ix==t)[0]:
            j=np.searchsorted(n,k,side='right')
            pair.append((groups[j][1],groups[j][2],int(k-n[j]+groups[j][0])))
        print(pair)
        assert len(set(r[0] for r in pair))==len(pair)


if __name__=='__main__':
    locate(Path(sys.argv[1]))
