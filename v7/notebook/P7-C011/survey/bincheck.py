"""Audit an edge case in Numba 0.61.2 binomial sampling. Never write to archived rounds."""
from pathlib import Path
import shutil,sys,subprocess,os
import numpy as np
from numba import njit

# This helper should be defined *before* the decorated code in both copies.
PATCH='''
@njit(cache=True)
def checked_draw(n,p):
    # Keep the original stream where no part of n is lost. For all other
    # calls use independent blocks small enough to avoid the split branch.
    if n<=1022 or (n%4==0 and n<=4088) or max(p,1.-p)**n>1.e-306:
        return np.random.binomial(n,p)
    count=0
    while n>0:
        take=min(n,512)
        count+=np.random.binomial(take,p)
        n-=take
    return count

'''


def alter(s):
    assert 'np.random.binomial(' in s
    return s.replace('np.random.binomial(','checked_draw(').replace('@njit(',PATCH+'@njit(',1)


def copies(root):
    folder=Path(__file__).resolve().parent
    old=folder.parent.parent/'P7-C010'/'inherit'
    for source,tag,path in [(old,'inherit','market.py'),(folder,'survey','contest.py')]:
        dest=root/tag
        dest.mkdir(parents=True,exist_ok=True)
        for f in source.glob('*.py'):
            if f.name=='bincheck.py':
                continue
            s=f.read_text(encoding='utf8')
            if f.name==path:
                s=alter(s)
            (dest/f.name).write_text(s,encoding='utf8',newline='\n')


def audit(root,tag,skip=False):
    os.environ["PYTHONPATH"]=str(Path(__file__).resolve().parents[2]/"P7-C010")+os.pathsep+os.environ.get("PYTHONPATH","")
    def call(name,*args):
        subprocess.run([sys.executable,'-B',str(root/tag/(name+'.py')),str(root/tag/'results'),
                        *args],check=True)
    if tag=='inherit':
        if not skip:
            call('market','1000','1128')
        call('review')
        call('bonus')
        call('check')
    else:
        call('wind')


@njit(cache=True)
def demo(n):
    np.random.seed(1)
    return np.random.binomial(n,.5,100000).mean()


if __name__=='__main__':
    root=Path(sys.argv[1])
    if sys.argv[2]=='prepare':
        copies(root)
        for n in (2047,2048,32015):
            print(n,n/2,demo(n),np.random.default_rng(100).binomial(n,.5,100000).mean())
    else:
        audit(root,sys.argv[2],'skip' in sys.argv)
