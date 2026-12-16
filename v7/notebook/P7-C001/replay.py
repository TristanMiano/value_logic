"""One CPU runner for P7-C001. Use a clean work directory for an independent replay."""
import argparse
import os
from pathlib import Path
import subprocess
import sys

HOME=Path(__file__).resolve().parent
GAMES=("lines","count")


def game_runs(work):
    for name in GAMES:
        for world in ("control","chance"):
            yield "lessons",work/"scores",name,world,32,1,8
            yield "menus",work/"menus",name,world,32,1,8
            yield "menus",work/"menus",name,world,32,101,32
        yield "lessons",work/"scores",name,"control",32,101,64
        yield "resupply",work/"alt",name,101,64
        yield "preserve",work/"preserve",name,32,1,8
        yield "preserve",work/"preserve",name,32,101,32
        yield "anchor","run",work/"anchor",name,101,32
        for width in (8,32,96):
            for first,n in ((1,4),(101,24)):
                yield "trace",work/"trace",name,width,"original",first,n
                yield "implicit",work/"trace",work/"marker",name,width,first,n
            yield "trace",work/"trace",name,width,"parts",101,24
            yield "choice","run",work,name,width,101,24
        yield "guard","run",work,name,32,101,24
        yield "why","run",work,name,101,24
        for i in (0,1):
            yield "renew",work,name,64,i,1,8,2
        for n in (64,512):
            for i in range(5):
                yield "renew",work,name,n,i,101,64,4
        for n,i in ((512,0),(64,1),(64,2),(64,4)):
            yield "persist","run",work,name,n,i
            yield "matched","run",work,name,n,i
    for name in ("gravity","connect"):
        yield "guard","run",work,name,32,501,48
        yield "why","run",work,name,501,48


def scheduling(work,out):
    yield "dispatcher","train",work,701,765
    yield "dispatcher","predict",work,out
    yield "dispatch_test","sample",work,701,765
    yield "dispatch_scope","more",work,701,765
    yield "indifference","run",work,801,865
    yield "dispatch_sale","run",work,701,765
    yield "dispatch_query","run",work,701,765


def backups(work):
    for case in range(4):
        yield "spare",work,901,965,case
    yield "spare_long",work,901,965
    yield "spare_long",work,1001,1129
    yield "correct7","run",work,0,1
    for p in ("zero","known","new"):
        for w in (0,4,32):
            yield "valuation",work,p,w


def records(work):
    for off in (3001,3065):
        yield "select7",work,off
        yield "impulse","run",work,off
        yield "interfere","run",work,off
    for off in (4001,4065):
        for w in (4,32,128):
            for study in ("transfer7","move7","memory7"):
                yield study,work,w,off
        yield "carry7",work,off
        for s in (0,1):
            yield "schedule7",work,off,s


def record_tables(work,out):
    for table in ("wager7","reflect7","selective_test"):
        yield table,work,out
    for table in ("impulse","interfere"):
        yield table,"report",work,out
    yield "barrier",out
    yield "joint7",work,out
    yield "receipts7",work,out
    for table in ("predict7","response7","memory_test","carry_test","sponsor7","record_cost"):
        yield table,work,out


def teaching(work):
    for name in GAMES:
        yield "purpose7",work,name,32,101,165
        yield "threat7",work,name,32,101,125,400
    for w,steps,stop in ((32,400,5749),(8,400,5725),(96,400,5725),(32,1600,5725)):
        yield "threat7",work,"count",w,5701,stop,steps
    for name in ("claims","bids","draw","delivery"):
        yield "purpose7",work,name,32,6101,6149


def teaching_tables(work,out):
    for table in ("purpose_test","license7","threat_test","twins7","hold7",
                  "travel7","pair_license","mutual7"):
        yield table,work,out


def courses(work):
    for g in ("lines","count","bids","delivery"):
        for first,last in ((6501,6509),(6601,6665)):
            yield "course7",work,g,first,last
    for g,w,n in (("count",32,64),("count",8,24),("count",96,24),("lines",32,24)):
        yield "erase7",work,g,w,6801,6801+n


def course_tables(work,out):
    for s in ("course_choice","course_test","early7","erase_test"):
        yield s,work,out
    yield "course_audit",work


def procedure(work):
    for width in (8,32,96):
        yield "erase7",work,"count",width,7101,7197
    yield "cap7",work,7401,7465


def procedure_tables(work,out):
    for s in ("office7","office_pulse","cap_test","example7"):
        yield s,work,out


def information(work):
    yield "erase7",work,"count",32,7601,7665


def information_tables(work,out):
    for s in ("price7","detect7","finite7","probes7","ranking7","quote7","quote_error"):
        yield s,work,out
    yield "audit_rank",


def reports(work,out):
    yield "contracts",work/"scores",out
    yield "audit_game",work/"scores"
    yield "supply",work,out
    yield "offer",work/"menus",out
    yield "audit_menus",work/"menus"
    yield "fund",work/"preserve",out
    yield "anchor","summary",work/"anchor",out
    yield "diagnose",work,out
    yield "choice","report",work,out
    yield "guard","metrics",work,out
    yield "guard","confirm",work,out
    yield "score_guard",work,out
    yield "why","report",work,out
    yield "paths",work,out
    yield "withdraw",work,out
    yield "reserve",work,out
    yield "persist","report",work,out
    yield "matched","report",work,out
    yield "audit_paid",work
    yield "dispatch_limit",out
    yield "dispatcher","predict",work,out
    yield "dispatch_test","report",work,out
    yield "dispatch_audit",work,out
    yield "dispatch_scope","report",work,out
    yield "indifference","report",work,out
    yield "dispatch_sale","report",work,out
    yield "dispatch_query","report",work,out
    yield "transport7",out
    yield "link7",out
    yield "damaged",out
    yield "spare_eval",work,out
    yield "spline",
    yield "lasting",work,out
    yield "neighbors",work,out
    yield "correct7","report",work,out
    yield "premium",work,out
    yield from record_tables(work,out)
    yield from teaching_tables(work,out)
    yield from course_tables(work,out)
    yield from procedure_tables(work,out)
    yield from information_tables(work,out)


def run(*jobs):
    for name,*args in jobs:
        cmd=[sys.executable,str(HOME/(name+".py")),*map(str,args)]
        print(" ".join(cmd),flush=True)
        subprocess.run(cmd,check=True)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("work",type=Path)
    p.add_argument("--out",type=Path)
    p.add_argument("--external",type=Path)
    p.add_argument("--reports-only",action="store_true")
    args=p.parse_args()
    for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"):
        os.environ[k]="1"
    os.environ["PYTHONDONTWRITEBYTECODE"]="1"
    work=args.work
    dest=args.out or work/"tables"
    dest.mkdir(parents=True,exist_ok=True)
    if args.external:
        run(("prior",args.external,work/"pvi"),("agreement",work/"pvi",args.external,dest/"prior.csv"))
    if not args.reports_only:
        run(*game_runs(work),*scheduling(work,dest),*backups(work),*records(work),*teaching(work),*courses(work),*procedure(work),
            *information(work))
    run(*reports(work,dest))
