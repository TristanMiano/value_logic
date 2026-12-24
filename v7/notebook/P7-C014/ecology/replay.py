"""Check the six ecological studies without overwriting the original files."""
import argparse
import os
from pathlib import Path
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parent
STUDIES = (
    ('field','field','audit','geometry'),
    ('vote','mandate','mandate_audit'),
    ('copies','kin','kin_audit','number','teacher_check'),
    ('teaching','transfer','transfer_audit'),
    ('check','ask','ask_audit'),
    ('forks','look','look_audit'),
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--jobs',type=int,default=1)
    parser.add_argument('--full',action='store_true',help='regenerate population studies too')
    args = parser.parse_args()
    if args.jobs<1:
        parser.error('jobs must be positive')
    env = dict(os.environ,OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',
               OMP_NUM_THREADS='1',NUMBA_NUM_THREADS=str(args.jobs))
    with tempfile.TemporaryDirectory(dir=ROOT,prefix='verify_') as root:
        def run(program,*argv):
            subprocess.run([sys.executable,'-B',program+'.py',*argv],cwd=ROOT,
                           env=env,check=True)
        total = 0
        for name,program,audit,*extra in STUDIES:
            folder = Path(root)/name
            folder.mkdir()
            run(audit)
            for test in extra:
                run(test,str(folder))
            if args.full:
                run(program,str(folder),str(args.jobs))
            output = sorted(p.name for p in folder.glob('*.csv'))
            if args.full:
                assert output==sorted(p.name for p in (ROOT/name).glob('*.csv')),name
            for filename in output:
                def read(path):
                    return path.read_bytes().replace(b'\r\n',b'\n')
                if read(folder/filename)!=read(ROOT/name/filename):
                    raise ValueError(f'{name}/{filename} failed exact replay')
                total += 1
            print(name,len(output),'tables replicated',flush=True)
    print(total,'tables matched, ignoring CRLF vs LF.')


if __name__=='__main__':
    main()
