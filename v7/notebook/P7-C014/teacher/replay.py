"""Rebuild all tables in a temporary subdirectory and compare their bytes.

Run 'python -B replay.py' with the working directory containing this file.
Use this module as the entry point to set thread limits before NumPy loads.
"""
from pathlib import Path
import os
from tempfile import TemporaryDirectory

for key in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[key]='1'

import regatta,checks,one,vote,appeal,ties,loss,audit


def main():
    root=Path(__file__).resolve().parent
    with TemporaryDirectory(dir=root) as stage:
        out=Path(stage)
        checks.run(out)
        regatta.run(out,2)
        one.run(out)
        vote.main(out,2)
        appeal.main(out,2)
        ties.main(out,2)
        loss.main(out,2)
        audit.main(out)
        data=root/'table'
        rebuilt={p.name for p in out.glob('*.csv')}
        expected={p.name for p in data.glob('*.csv')}
        if rebuilt!=expected:
            raise RuntimeError(f'Different file sets {rebuilt ^ expected}')
        different=[f for f in sorted(expected) if
                   (data/f).read_bytes().replace(b'\r\n',b'\n')!=(out/f).read_bytes()]
        if different:
            raise RuntimeError(f'Different table content {different}')
        print('Matched all',len(expected),'CSV tables ignoring checkout line endings.')


if __name__=='__main__':
    main()
