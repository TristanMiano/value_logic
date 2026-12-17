"""P7-C004 recipe. List first. Rebuilding requires separate scratch space."""
from pathlib import Path
import argparse
import csv
import os
import subprocess
import sys

HERE=Path(__file__).resolve().parent


def ids(a,b,sizes=(8,12)):
    return [1000*n+k for k in range(a,b+1) for n in sizes]


def recipe():
    out=[]
    def run(stage,names,arguments=(),gpu=False,grade=False,no_dir=False):
        for name in names.split():
            out.append((stage,name,tuple(map(str,arguments)),gpu,grade,no_dir))

    def score(stage,names,extra=()):
        run(stage,names,extra,grade=True)
    run('checks','checks check_teach check_geometry check_symmetry arena_check council_check '
        'broker_check lagoon_check pair_check forecast_check archive_check motifs',no_dir=True)
    orig=ids(10,33,(6,8,10))
    run('base','games academy',['basic',*orig])
    run('base','second',['second',*orig])
    run('base','transfer',['basic','atlas','32,128',*orig],True)
    score('base','atlas check_atlas')
    run('base','stability',['basic','32,128',*orig],True)
    score('base','recurrence persistence choose_stable screen_stable')
    run('base','reader',[512,*orig])
    score('base','reader_grade')

    sample=ids(40,71)
    run('size','fresh_size',sample+ids(72,119)+ids(160,207,(14,)))
    run('size','symmetry parts',sample)
    score('size','size_grade parts_grade')
    run('search','catalog',orig+[v+20000 for v in sample])
    run('search','search',range(12))
    score('search','search_grade')
    run('search','surgery',sample)
    score('search','surgery')
    run('play','league',[1,24,*ids(40,41)])
    run('play','league',[2,64,*ids(42,71)])
    score('play','graded inquiry champion')
    run('play','compass',[1,24,*ids(40,40)])
    run('play','compass',[2,80,*ids(42,71)])
    score('play','steer')
    run('groups','council unpack',ids(41,41)+ids(72,119),True)
    score('groups','accord unpack_grade')

    run('chess','royal')
    score('chess','royal_check fortress')
    run('chess','palace',[1,*range(10,46),*range(50,82)],True)
    score('chess','crown exceptions repair_book deadline')

    run('ecology','harvest',['trial',*range(10,74)])
    score('ecology','migration')
    run('ecology','establish',[8,*range(100,196)])
    score('ecology','entries')
    run('ecology','dormant',range(100,196))
    score('ecology','timegrade')
    run('ecology','extremes two_sides',range(200,264))
    score('ecology','two_sides',['score'])
    run('ecology','others')
    run('ecology','others',range(300,380))
    score('ecology','others_grade')
    pairs=ids(40,42)+ids(72,119)
    run('orders','shortlist',pairs+ids(160,207,(14,)))
    run('orders','broker',pairs)
    score('orders','broker_grade')
    run('orders','compound',pairs)
    run('orders','compound_test',range(160,208))
    score('orders','compound_grade',['score'])
    run('evidence','invoices',range(500,1012))
    score('evidence','invoice_grade')
    run('evidence','archives',range(100,356))
    score('evidence','treaty_grade treaty_net')
    run('succession','choice',[1,*range(400,496),*range(500,596)])
    score('succession','choice_grade office_check')
    run('succession','turnover office',range(500,596))
    score('succession','office_grade')

    chains=ids(1,4)+ids(20,67)
    run('chain','schools',chains)
    run('chain','shelves',chains,True)
    run('chain','carry approval mandate distill corners lineages forecast',chains)
    score('chain','authority_check carry_grade approval_grade forecast_grade')

    loc=ids(1,3)+ids(101,140)
    wide=loc+ids(201,212)
    run('law','tunnel',wide)
    score('law','tunnel_check')
    run('law','tunnel_fit',wide,True)
    run('law','locator',loc)
    score('law','tunnel_grade')
    run('law','hearing evidence chamber',wide)
    score('law','forum_grade')

    new=ids(1,4)+ids(301,340)
    later=ids(1,4)+ids(401,436)
    run('design','rebuild',new)
    run('design','currents_fit',new,True)
    score('design','rebuild_grade')
    run('design','constituents federation',new)
    score('design','federation_grade')
    run('norm','rebuild',ids(401,436))
    run('norm','ties convention separate',later,True)
    score('norm','ties_grade incumbent_grade commission separate_grade notices_grade '
          'letters client_stress window confirmations')
    return out


def audit(work):
    files=sorted(HERE.glob('*.csv'))
    if not files:
        raise ValueError('No reference tables')
    wrong=[]
    count=0
    for path in files:
        with path.open('r',encoding='utf-8',newline='') as f:
            source=csv.reader(f)
            cols=next(source)
            if len(set(cols))!=len(cols):
                raise ValueError(('duplicate column',path.name))
            for j,row in enumerate(source,2):
                if len(row)!=len(cols):
                    raise ValueError((path.name,j))
                count+=1
        if work is not None:
            actual=work/'tables'/path.name
            if not actual.is_file() or actual.read_bytes()!=path.read_bytes():
                wrong.append(path.name)
    print(len(files),'tables',count,'data rows')
    if wrong:
        raise SystemExit(f'Missing or differing tables: {wrong}')
    if work is not None:
        print('Every source table matches the supplied build.')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode',choices=['list','rebuild','rescore','audit'])
    parser.add_argument('work',nargs='?',type=Path)
    parser.add_argument('--only',nargs='+')
    parser.add_argument('--gpu-python',default=sys.executable)
    args=parser.parse_args()
    work=args.work.resolve() if args.work else None
    tasks=recipe()
    for stage,name,_,_,_,_ in tasks:
        if not HERE.joinpath(name+'.py').is_file():
            parser.error('missing script '+name)
    if args.mode=='audit':
        audit(work)
        return
    if args.only and not set(args.only)<={q[0] for q in tasks}:
        parser.error('unknown stage')
    if args.mode!='list':
        if work is None or work.is_relative_to(HERE.parents[2]):
            parser.error('provide a scratch directory outside this checkout')
        work.mkdir(exist_ok=True,parents=True)
    env=dict(os.environ,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',
             PYTHONUTF8='1',PYTHONDONTWRITEBYTECODE='1',CUBLAS_WORKSPACE_CONFIG=':4096:8',
             NUMBA_CACHE_DIR=str(work/'nbcache') if work else '')
    for stage,name,extra,gpu,grade,no_dir in tasks:
        if args.only and stage not in args.only:
            continue
        if args.mode=='rescore' and not grade and stage!='checks':
            continue
        print(stage,name,'accelerated' if gpu else 'cpu',len(extra),'additional arguments',flush=True)
        if args.mode=='list':
            continue
        cmd=[args.gpu_python if gpu else sys.executable,str(HERE/(name+'.py'))]
        if not no_dir:
            cmd.append(str(work))
        subprocess.run([*cmd,*extra],env=env,check=True)


if __name__=='__main__':
    main()
