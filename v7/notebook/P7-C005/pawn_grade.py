"""Repeated-fit ratings in every layer, with the same strengthened criterion."""
from pathlib import Path
from collections import defaultdict
import sys
from book import grade,table
from repair_grade import stack,inspect,path,STEPS,C,summarize
from pawn import BOOK

KEYS=tuple(range(301,353))


def main(work):
    tests=[]
    out=defaultdict(list)
    for n in (8,12):
        dirs=[path(work,n,i) for i in KEYS]
        for i in KEYS:
            out['inputs'].append(inspect(work,n,i))
        d=stack(dirs,'pawn_b')
        for k in STEPS:
            summarize(d,'usual',k,n,out,book=BOOK)
        summarize(d,'further',2048,n,out,book=BOOK)
        for role in ('init','order','data'):
            a=stack(dirs[:8],f'pawn_{role}')
            summarize(a,'usual',2048,n,out,role,book=BOOK)
        def take(form,name='corner',measure='net0'):
            return d['usual_2048_'+measure][:,2,BOOK.index((form,name))]
        for form in ('smooth','small_linear'):
            def add(k,delta,h):
                tests.append((f'n{n}_{form}_{k}',delta,'>',h))
            for key,h in [('agree0',.10),('net0',.05)]:
                add(key,take(form,measure=key)-take('usual',measure=key),h)
            add('copy',take(form)-take(form,'copy_corner'),.04)
            for key in ('net0','new0'):
                add('role_'+key,take(form,'one_of_two',key)-take(form,measure=key),.03)
    assert len(tests)==20 and len(out['pass'])==C
    grade(work,'pawn_tests',tests,KEYS)
    for name,records in out.items():
        table(work,'pawn_'+name,records)


if __name__=='__main__':
    main(Path(sys.argv[1]))
