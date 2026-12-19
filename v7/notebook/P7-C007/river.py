"""Generator shared by neural training and independent intervention code."""
import numpy as np


def law(k,style):
    # Each alphabet character is just an input row, without factor embedding.
    m=k+1
    w=np.arange(1<<m)
    bits=(w[:,None]>>np.arange(m))&1
    labels=bits[:,1:] ^ bits[:,:1]
    changes=[]
    for i in range(m):
        parent=dict(free=-1,need=(0 if i else -1),
                    loop=(i-1)%m,tool=(1 if i==0 else (-1 if i==1 else 0)))[style]
        for group in range(2):
            for sign in range(2):
                y=sign^(bits[:,parent] if group and parent>=0 else 0)
                changes.append((w&~(1<<i)) | (y<<i))
    return np.array(changes),labels,bits
