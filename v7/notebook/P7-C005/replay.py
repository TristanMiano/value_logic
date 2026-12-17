"""P7-C005 recipe. See reproduce.md for workflow and external data."""
from pathlib import Path
import sys
import os
import csv
import argparse
import subprocess

HERE=Path(__file__).resolve().parent


def program():
    calls=[]
    def step(stage,script,args=(),kind='run'):
        for s in script.split():
            calls.append((stage,s,tuple(map(str,args)),kind))
    def score(stage,script,args=()):
        step(stage,script,args,'score')
    step('checks','path_check meter_check price_check',kind='check')
    score('classes','coverage_check')
    for size in (6,8):
        step('classes','classes resolution',[size,*range(101,197)])
    score('classes','class_grade')
    score('classes','resolution',['score'])
    step('contracts','toll onebit',range(101,613))
    score('contracts','toll_grade compact_grade')
    step('contracts','late',range(101,357))
    score('contracts','late_grade')
    return calls


def audit(work):
    count=0
    files=list(HERE.glob('*.csv'))
    fail=[]
    for path in sorted(files):
        with path.open('r',encoding='utf-8',newline='') as f:
            rows=csv.reader(f)
            header=next(rows)
            if len(set(header))!=len(header):
                raise ValueError(path)
            for line,row in enumerate(rows,2):
                if len(row)!=len(header):
                    raise ValueError((path,line))
                count+=1
        if work is not None:
            out=work/'tables'/path.name
            if not out.exists() or path.read_bytes()!=out.read_bytes():
                fail.append(path.name)
    print(len(files),'tables',count,'data rows')
    if fail:
        raise ValueError(fail)
    if work is not None:
        print('All tables matched.')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode',choices=['list','audit','rebuild','rescore'])
    parser.add_argument('work',nargs='?',type=Path)
    parser.add_argument('--only',nargs='+')
    parser.add_argument('--gpu-python',default=sys.executable)
    args=parser.parse_args()
    work=args.work.resolve() if args.work else None
    if args.mode=='audit':
        audit(work)
        return
    calls=program()
    if args.only and not set(args.only)<={z[0] for z in calls}:
        parser.error('unknown stage')
    if args.mode!='list':
        if work is None or work.is_relative_to(HERE.parents[2]):
            parser.error('provide external scratch')
        work.mkdir(exist_ok=True,parents=True)
    env=dict(os.environ,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',
             PYTHONUTF8='1',PYTHONDONTWRITEBYTECODE='1',CUBLAS_WORKSPACE_CONFIG=':4096:8',
             NUMBA_CACHE_DIR=str(work/'nbcache') if work else '')
    for stage,name,extra,kind in calls:
        path=HERE/(name+'.py')
        if not path.is_file():
            parser.error('missing script '+name)
        if args.only and stage not in args.only:
            continue
        if args.mode=='rescore' and kind not in ['score','check']:
            continue
        print(stage,name,kind,len(extra),'extra arguments',flush=True)
        if args.mode=='list':
            continue
        call=[args.gpu_python if kind=='gpu' else sys.executable,str(path)]
        if kind!='check':
            call.append(str(work))
        subprocess.run([*call,*extra],check=True,env=env)


if __name__=='__main__':
    main()
