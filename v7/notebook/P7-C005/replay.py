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
    step('checks','harbor_check quotes_check beacon_check',kind='check')
    cities=['oslo','bergen','trondheim']
    fresh=[s+'26' for s in cities]
    step('transit','river',cities)
    step('transit','harbor quotes renew',cities)
    score('transit','harbor_grade')
    step('schools','river',fresh)
    for group,n in [(cities,24),(fresh,192)]:
        step('schools','silence',group)
        for city in group:
            step('schools','beacon switch twins',[city,0,n])
    score('schools','beacon_grade',['pilot'])
    score('schools','beacon_grade gate_audit')
    step('checks','tree_check fair_check forest override_check announce_check lottery',kind='check')
    score('games','legacy')
    step('games','power',[*range(101,133),*range(201,233)])
    score('games','power')
    panels=[*range(101,153),*range(1101,1153)]
    step('net','banks',panels)
    step('net','audit_net scarce trials',panels,'gpu')
    score('net','grade_net')
    step('responses','oversight',[512,7,*panels])
    score('responses','override_grade')
    step('draws','announce',[512,7,*panels])
    score('draws','announce_grade')
    step('checks','repair_check',kind='check')
    new=[*range(201,253),*range(1201,1253)]
    step('repair','banks',new)
    step('repair','repair',['b',*new],'gpu')
    for role in ('init','order','data'):
        step('repair','repair',[role,*range(201,209),*range(1201,1209)],'gpu')
    step('repair','spectrum',new)
    score('repair','repair_grade')
    score('open','opening')
    step('open','tour',[16,*new])
    score('open','tour_grade')
    step('market','minority',[*range(301,557),*range(1301,1557)])
    score('market','minority_grade')
    step('checks','depart_check',kind='check')
    step('curriculum','depart',[8,*range(101,197),*range(1101,1197)])
    score('curriculum','depart_grade')
    step('checks','court_check',kind='check')
    step('leagues','seasons',[h*1000+i for h in range(3) for i in range(101,229)])
    step('leagues','season_eval',range(101,165))
    score('leagues','season_grade')
    score('rights','gate_check')
    step('rights','gate',range(101,261))
    step('rights','gate_eval',range(101,181))
    score('rights','gate_grade')
    last=[*range(301,353),*range(1301,1353)]
    step('corners','banks',last)
    step('corners','pawn',['b',*last],'gpu')
    for role in ('init','order','data'):
        step('corners','pawn',[role,*range(301,309),*range(1301,1309)],'gpu')
    score('corners','pawn_grade')
    step('experts','exchange',[6,*last])
    score('experts','exchange_grade')
    step('pupils','banks',range(1401,1481))
    step('pupils','reread',range(401,481),'gpu')
    score('pupils','reread_grade')
    step('checks','last_check',kind='check')
    step('pressure','gate',range(301,429))
    step('pressure','last_claim',[512,.5,7001])
    step('pressure','finalists',[192,*range(5301,5429),*range(7301,7429)])
    score('pressure','finalists_grade')
    step('timing','late_check',kind='check')
    step('timing','gate',range(501,693))
    step('timing','sunset',[768,96,*range(501,597)])
    step('timing','exchange_late',[512,96,*range(501,597)])
    score('timing','sunset_grade')
    teaching=[*range(401,465),*range(1401,1465)]
    step('relative','banks',teaching)
    step('relative','relative',[12,*teaching])
    score('relative','relative_grade')
    entry=[*range(501,597),*range(1501,1597)]
    step('entry','banks outside',entry)
    score('entry','outside_grade')
    step('price','price_test',kind='check')
    step('price','quotient',['prior'])
    step('price','quotient',entry)
    score('price','quotient_grade')
    buying=[*range(601,697),*range(1601,1697)]
    step('authority','banks outside deeds',buying)
    score('authority','deeds_read')
    audits=[*range(701,813),*range(1701,1813)]
    step('forecasts','banks outside divided',audits)
    score('forecasts','divided_grade')
    step('bargain','district_check',kind='check')
    seats=[*range(821,965),*range(1821,1965)]
    step('bargain','banks outside divided district',seats)
    score('bargain','district_grade')
    step('renewal','trustees',audits)
    score('renewal','trustees_grade trustees_follow lineage_check')
    step('simplify','needle',seats)
    score('simplify','needle_grade')
    step('replicate','needle',audits)
    score('replicate','ladder_grade')
    return calls


def audit(work):
    count=0
    files=list(HERE.glob('*.csv'))
    fail=[]
    matched=0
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
            if path.name=='legacies.csv' and not out.exists():
                print('Using frozen C004 input legacies.csv. See legacy.py to regenerate.')
                continue
            if not out.exists() or path.read_bytes().replace(b'\r\n',b'\n')!=out.read_bytes().replace(b'\r\n',b'\n'):
                fail.append(path.name)
            else:
                matched+=1
    print(len(files),'tables',count,'data rows')
    if fail:
        raise ValueError(fail)
    if work is not None:
        print(matched,'generated tables matched (LF normalization only).')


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
