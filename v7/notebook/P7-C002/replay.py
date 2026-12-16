"""Replay P7-C002 with a new short work directory. See reproduce.md."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import argparse
import os
import subprocess
import sys

HERE=Path(__file__).resolve().parent


def run(work,item):
    name,*args=item
    log=name.split("/")[-1]+"_"+"_".join(str(t) for t in args if not isinstance(t,Path))
    env=dict(os.environ,PYTHONUTF8="1",PYTHONDONTWRITEBYTECODE="1",MKL_NUM_THREADS="1",
             OMP_NUM_THREADS="1",OPENBLAS_NUM_THREADS="1")
    cmd=[sys.executable,str(HERE/(name+".py"))]+list(map(str,args))
    print(log,flush=True)
    path=work/"logs"/(log+".txt")
    with path.open("w",encoding="utf-8") as dst:
        result=subprocess.run(cmd,env=env,stdout=dst,stderr=subprocess.STDOUT,
                            creationflags=getattr(subprocess,"CREATE_NO_WINDOW",0))
    if result.returncode:
        raise RuntimeError(str(path)+"\n"+path.read_text(encoding="utf-8")[-1200:])


def parallel(work,items,jobs):
    with ThreadPoolExecutor(max_workers=jobs) as pool:
        for _ in pool.map(lambda item:run(work,item),items):
            pass


def training(work):
    for width in (8,32,96):
        yield "../P7-C001/erase7",work,"count",width,7101,7197
    for a,b in ((12001,12449),(12501,13525)):
        for k in range(a,b,96):
            yield "../P7-C001/erase7",work,"count",32,k,min(k+96,b)


def schools(work,out,jobs,reports_only):
    if not reports_only:
        parallel(work,training(work),jobs)
        for label in ("development","buyers"):
            run(work,("school",work,label))
    for test in ("audit_batch","reach_audit","common_bit","order_lottery","interval_audit","price_boundary"):
        run(work,(test,))
    for report in ("assess_buy","law_check","interpret","reach","reach_fresh",
                   "promote","reconsider"):
        run(work,(report,work,out))


def sectors(work,out,jobs,reports_only):
    for report in ("subscriptions","menu_audit"):
        run(work,(report,out))
    run(work,("rentals",work))
    if not reports_only:
        parallel(work,[("forecasters",work,w,1,24) for w in (4,32,128)],jobs)
        for test in ("news","bulletin"):
            run(work,(test,work))
    for report in ("city_test","drift","sectors","audience_audit","other_questions","rotation"):
        run(work,(report,work,out))


def teachers(work,out,jobs,reports_only):
    if not reports_only:
        sites=("road","power","dc","seoul")
        parallel(work,[("fit_tuition",work,key,16,4,64) for key in sites],jobs)
        parallel(work,[("school_rivals",work,key) for key in sites],jobs)
    for report in ("tuition_results","rights","rivals_test","surcharge","choose_size"):
        run(work,(report,work,out))


def motives(work,out,jobs,reports_only):
    if not reports_only:
        parallel(work,[("reporter_fit",work,key)
                       for key in ("surgery","external","ordinary","readout")],jobs)
        parallel(work,[("allocation",work,person,*widths) for widths in ((16,4),(64,))
                       for person in range(2)],jobs)
    run(work,("reporter_verify",))
    for report in ("sign_costs","motive_check","motive_test","reporter_cert"):
        run(work,(report,out))
    for report in ("reporter_market","allocation_market"):
        run(work,(report,work,out))


def succession(work,out,jobs,reports_only):
    run(work,("rentals",work))
    if not reports_only:
        parallel(work,[("succession_fit",work,key) for key in ("road","power","dc","seoul")],jobs)
    for report in ("preserve","preserve_adjust"):
        run(work,(report,out))
    for report in ("succession","succession_check","policy_cost","succession_use","sensitivity"):
        run(work,(report,work,out))
    run(work,("defer_check",out))


def readers(work,out,jobs,reports_only):
    for check in ('audit_goals','audit_cost'):
        run(work,(check,))
    run(work,("compass",out))
    if not reports_only:
        from script_reader import samples
        for name in ('opt','pen'):
            samples(work,name)
        parallel(work,[('script_reader',work,name,w,16,start,end)
                 for name,start,end in [('opt',100,124),('pen',200,248)]
                 for w in (2,4,16,64)],jobs)
        parallel(work,[('reader_controls',work,name,k,k+24)
                 for name in ('opt','pen') for k in (300,324)],jobs)
    run(work,('digit_audit',work,out))
    run(work,('writer_test',out))
    for op in ('reader_controls','matched_laws'):
        run(work,(op,work,out))


def pressure(work,out,jobs,reports_only):
    run(work,("audit_bill",))
    if not reports_only:
        parallel(work,[("hold_review",work,key) for key in
                       ("sale","normal","greedy","linked","counts","ledger","books",
                        "carry","separate","score","test","both","earn")],jobs)
    run(work,("review_test",work,out))
    for name in ("promotion","account_size"):
        run(work,(name,out))


def sharing(work,out,jobs,reports_only):
    if not reports_only:
        parallel(work,[("share",work,h) for h in (1,8)],jobs)
    for name in ("share_test","who_gains"):
        run(work,(name,work,out))


def switch(work,out,jobs,reports_only):
    if not reports_only:
        parallel(work,[("fresh_switch",work,i) for i in range(5)],jobs)
        parallel(work,[("client_study",work,i) for i in range(3)],jobs)
        parallel(work,[(s,work,h) for s in ("retainer","licenses") for h in (1,8)],jobs)
    run(work,("switch_test",work,out))
    run(work,("separation",work,out))
    run(work,("new_client",work,out))
    run(work,("client_test",out))
    run(work,("induce",out))
    for name in ("retainer_test","personal","license_test","license_price","chain","exchange"):
        run(work,(name,work,out))


STUDIES={"sharing":sharing,"pressure":pressure,"switch":switch,"readers":readers,"schools":schools,"sectors":sectors,"teachers":teachers,"motives":motives,
         "succession":succession}


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("work",type=Path)
    parser.add_argument("--jobs",type=int,default=1)
    parser.add_argument("--only",choices=STUDIES)
    parser.add_argument("--reports-only",action="store_true")
    args=parser.parse_args()
    work=args.work.resolve()
    if work.is_relative_to(HERE):
        raise ValueError("Choose a separate temporary directory.")
    out=work/"tables"
    out.mkdir(parents=True,exist_ok=True)
    (work/"logs").mkdir(exist_ok=True)
    for name,study in STUDIES.items():
        if args.only and name!=args.only:
            continue
        study(work,out,args.jobs,args.reports_only)
    expected={p.name for p in HERE.glob("*.csv")}
    found={p.name for p in out.glob("*.csv")}
    changed=[n for n in sorted(expected&found)
             if (HERE/n).read_bytes().replace(b"\r\n",b"\n")!=(out/n).read_bytes().replace(b"\r\n",b"\n")]
    missing=sorted(expected-found) if not args.only else []
    print(len(found&expected),"compared. Missing",missing,"changed",changed,
          "extra",sorted(found-expected))
    if missing or changed or found-expected:
        raise SystemExit(1)


if __name__=="__main__":
    main()
