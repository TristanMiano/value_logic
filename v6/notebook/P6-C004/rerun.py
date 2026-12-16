"""Rebuild all empirical tables in a separate short working directory."""
import os
import sys
import subprocess
from pathlib import Path

HERE=Path(__file__).resolve().parent
os.environ.update(OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',
                  PYTHONDONTWRITEBYTECODE='1')


def run(name,*args):
    print(name,*args,flush=True)
    subprocess.run([sys.executable,name+'.py',*map(str,args)],cwd=HERE,check=True)


def main(base):
    import numpy as np
    base=Path(base).resolve()
    if base.is_relative_to(HERE.parents[2]):
        raise ValueError('Choose a scratch path outside the repository')
    output=base/'read'
    output.mkdir(parents=True,exist_ok=True)
    raw=base/'dense'
    run('fit',raw,0,1)
    run('atlas',raw,output)
    run('equality',raw,output)
    run('use',raw,output)
    for name,key in [('precise','precise'),('compact','compact'),('local','hybrid')]:
        for i in range(8):
            run(name,base/key,i)
        run(name,base/key,output/'precise.csv' if name=='precise' else output)
    run('portfolio',base,output)
    run('scan',base)
    run('replay','export',base)
    run('trace',raw)
    mismatch=[]
    for path in sorted(HERE.glob('*.csv')):
        if path.read_text(encoding='utf8')!=(output/path.name).read_text(encoding='utf8'):
            mismatch.append(path.name)
    with np.load(output/'models.npz') as test,np.load(HERE/'models.npz') as ref:
        diff=[k for k in ref.files if not np.array_equal(test[k],ref[k])]
    print('Different tables and weight arrays',mismatch,diff)
    if mismatch or diff:
        raise SystemExit(1)


if __name__=='__main__':
    main(sys.argv[1])
