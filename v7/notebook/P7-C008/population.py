"""Study 8. Binomial population calculation and numerical sensitivity."""
from pathlib import Path
import sys
from evidence import table
from exchangeable import law, path


def run(out):
    rows, check = [],[]
    for m,n in [(k,k) for k in [8,16,32,48,64,80,96,128,192,256]]+[(32,256),(256,32)]:
        w = law(m,n)
        for t in [0.,.4,.6,1.]:
            root = dict(m=m,n=n,t=t)
            for init in ['job','fact','interest','mix']:
                series, last = path(w,t,init)
                if init=='job':
                    rows.extend([dict(**root,**r) for r in series])
                item = dict(**root, initial=init, settled=last, **series[-1])
                for e in [1e-7,1e-14]:
                    rival,_ = path(w,t,init,tol=e)
                    item[f'eps_{e}'] = rival[-1]['score']
                check.append(item)
    table(out,'population',rows)
    table(out,'population_ends',check)


if __name__ == '__main__':
    run(Path(sys.argv[1]))
