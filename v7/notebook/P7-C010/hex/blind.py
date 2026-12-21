"""Does a blind draw's apparent attention to sign foretell success?"""
import sys
from pathlib import Path
import numpy as np
from market import AGES,WIDTHS,MENU,KEYS,src,observe,brief,newer,table


def analyze(root,laws):
    out=[]
    for key in KEYS:
        for sch in (0,1):
            with np.load(src(root,key,sch)) as z:
                t=z['tossed']
            a=(t+t[::-1])*.5
            b=(t-t[::-1])*.5
            ev=a.var()/t.var()
            out.append(dict(key=key,school=sch,even=ev,
                 width_loss=abs(t[3]-t[2]),width_win=abs(t[4]-t[5]),
                 sign=abs(t[3]-t[4]),odd=float(np.sign((t[4:]-t[:4]).mean())),
                 front=t[3]-t[4],short=((a[2]-a[3])**2)))
    for law in laws:
        q=observe(root,law)
        for j in AGES:
            for w in WIDTHS:
                item=q[w,j]
                score=item['pay'][:,-1,:,MENU.index('blind')]
                for name,arr in zip(('old','new'),(brief(score),newer(score))):
                    for i,v in enumerate(arr.ravel()):
                        out[i][f'{name}_{law}_{w}_{j}']=v
    return out


if __name__=='__main__':
    root=Path(sys.argv[1])
    full='new' in sys.argv
    laws=['new'] if full else ['test','bigger']
    table(root,'new_blind' if full else 'blind',analyze(root,laws))
