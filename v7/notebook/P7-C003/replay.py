"""Full P7-C003 replay into a new external scratch directory. Codex (GPT-6)."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
from itertools import zip_longest
import math
from pathlib import Path
import os
import subprocess
import sys
import time

HERE=Path(__file__).resolve().parent
GROUPS={
    'early': ['desk','desk_opt','desk_forks','desk_report','private_prices','reader',
              'recover','recover_tests']+['meaning '+s for s in 'plain sets corners records data long'.split()]
             +['meaning_report','grant_proof','grants','grant_tests','grant_replay'],
    'basins':['cohorts','cohort_tests','basin','basin_tests','basin_return'],
    'net':['net_value','net_pop','net_views','net_assay'],
    'information':['questions','library_jobs','library_stats']
             +['library_jobs --depth 2 --label '+s for s in 'clean small less ternary'.split()]
             +['library_more','paths --train 3 4 5','paths','venues 3 4 5','venues','path_check',
               'garble_run 5','garble_run 6','garble_run']
             +[f'screen {d} {tag}' for d in [5,6] for tag in ['neural','report']],
    'market':['guild_check','guild_pop','guild_eval','restart','restart_report','private_vote',
              'exchange_run primary arbitrary independent balanced original nofee slow tiny short selective united fragments match',
              'exchange_run','adopt','adoption_tests','regular','ring','distributed',
              'orders axis change slow current two_way serial','orders','longer','influence',
              'traveler','spiral','time_vote','new_axis','tilt','cubic','digits'],
    'selection':['archive all','archive','ranking all','ranking','fixation','standing','mixture',
                 'cards all','cards','random_rules','rank_check','cards_true all','cards_true'],
    'office':['operator_run','operator_stats','operator_forks','renew_train','renewal','twin',
              'wager_check','bonus','drift','entry'],
    'orientation':['garden_fit','garden_vote','width_fit','widths','passage_fit','passage',
                   'rigidity','window','relax '+' '.join(map(str,range(35))),'relax','cone_check'],
    'reports':['report_fit','report_stats','catalogue'],
    'classrooms':['bundle','bundle_stats','discipline','fee_exact'],
    'closure':['retire found','retire close','retire_stats'],
    'career':['career','career_stats'],
    'code':['dialects','dialect_stats','margin_train','margin_stats'],
    'delegates':['rival_train','rival_stats','compact','common_scale'],
    'venues20':['port_train','port_stats','two_venues','pivotal','port_check'],
    'district':['habitat_fit '+' '.join(map(str,range(9))),'habitat','districts','angle_check',
                'lease '+' '.join(map(str,range(24))),'lease_stats','lease_exact','isolation','insulate 3 4 5 6','insulate',
                'guard 3 4 5 6','guard'],
}


def equivalent(a,b):
    if a==b:
        return True
    try:
        return math.isclose(float(a),float(b),rel_tol=1.e-7,abs_tol=1.e-9)
    except ValueError:
        return False


def check(work):
    reference=sorted(HERE.glob('*.csv'))
    a=work/'tables'
    problems=[]
    minor=[]
    for path in reference:
        q=a/path.name
        if not q.is_file():
            problems.append((path.name,'missing'))
            continue
        if path.read_bytes().replace(b'\r\n',b'\n')==q.read_bytes().replace(b'\r\n',b'\n'):
            continue
        def cells(v):
            with v.open(encoding='utf-8',newline='') as file:
                yield from csv.reader(file)
        for n,(x,y) in enumerate(zip_longest(cells(path),cells(q))):
            if x is None or y is None or len(x)!=len(y) or not all(map(equivalent,x,y)):
                problems.append((path.name,n+1))
                break
        else:
            minor.append(path.name)
    extra=sorted(p.name for p in a.glob('*.csv') if not (HERE/p.name).is_file())
    print('Tables',len(reference),'numeric-only matches',minor,'problems',problems,'extra',extra)
    return not (extra or problems)


def batch(work,name,env):
    for step,item in enumerate(GROUPS[name],1):
        stem,*args=item.split()
        file=work/f'{name}_{step:02}_{stem}.log'
        t=time.monotonic()
        with file.open('w',encoding='utf-8') as stream:
            v=subprocess.run([sys.executable,str(HERE/(stem+'.py')),str(work),*args],
                               stdout=stream,stderr=subprocess.STDOUT,env=env)
        print(name,step,stem,round(time.monotonic()-t,2),v.returncode,flush=True)
        if v.returncode:
            print('Failed',file,flush=True)
            return False
    return True


def bands(work):
    if not all((work/'tables'/(name+'_tests.csv')).exists() for name in
             'report bundle retire career dialect margin rival port'.split()):
        return False
    from pair_bands import run
    run(work)
    return True


def main():
    p=argparse.ArgumentParser()
    p.add_argument('scratch',type=Path)
    p.add_argument('--jobs',type=int,default=2)
    p.add_argument('--groups',nargs='+',choices=sorted(GROUPS))
    p.add_argument('--check',action='store_true')
    args=p.parse_args()
    w=args.scratch.resolve()
    if args.check:
        return check(w)
    if w==HERE or HERE in w.parents:
        p.error('Keep scratch work outside the research record.')
    if not args.groups and w.exists() and any(w.iterdir()):
        p.error('Use an empty directory, or select specific groups to resume.')
    w.mkdir(parents=True,exist_ok=True)
    (w/'tables').mkdir(exist_ok=True)
    env=dict(os.environ,OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',
             PYTHONDONTWRITEBYTECODE='1',PYTHONUTF8='1')
    with ThreadPoolExecutor(max_workers=args.jobs) as executor:
        ok=list(executor.map(lambda name:batch(w,name,env),args.groups or GROUPS))
    if not all(ok):
        return False
    complete=bands(w)
    return bool(args.groups) or (complete and check(w))


if __name__=='__main__':
    sys.exit(0 if main() else 1)
