"""Descriptive trajectories, including post-hoc readout summaries. Prices in cents."""
import csv
from routes_summary import *


def lines(base):
    for f, (model, width) in enumerate(FAMILIES):
        arr = read(base, f)
        c, u = forecasts(arr)
        for i, book in enumerate(MARKETS):
            b = table(book).numpy().ravel()
            inside = access(2, book)[0].all(1).numpy()
            keep = access(3, book)[0].all(1).numpy()
            def avg(x):
                return f'{x.mean(dtype=np.float64):.6f}' if x.size else ''
            for j, step in enumerate(CHECKS):
                d = {k: v[:, i, j] for k, v in arr.items()}
                a, s, l, t = [d[f'l{m}'] for m in range(4)]
                r = d['recovery']
                q = r[:,1:,:4].reshape(N,-1)
                spent = .5*(a.mean(1)+s[:,b].mean(1))
                test = l[:,inside].mean(1)
                yield dict(model=model, width=width, book=book, step=step,
                           trained=avg(spent), bare=avg(a), single=avg(s[:,b]),
                           gap1=avg(s[:,~b]), known2=avg(l[:,inside]),
                           other2=avg(l[:,~inside]), all2=avg(l), known3=avg(t[:,keep]), all3=avg(t),
                           under_half2=avg((l<.5).sum(1)), competent=(spent<.1).sum(),
                           both_known2=((spent<.1)&(test<.5)).sum(),
                           both_all2=((spent<.1)&(l.mean(1)<.5)).sum(),
                           outside_bare=avg(r[:,0,:4]), outside_paid=avg(q[:,b]),
                           outside_gap=avg(q[:,~b]), outside_nuisance=avg(r[:,0,4:]),
                           switch_known=avg(c[:,i,j]) if i<2 else '',
                           switch_gap=avg(u[:,1-i,j]) if i<2 else '')


if __name__ == "__main__":
    rec = list(lines(sys.argv[1]))
    with open(sys.argv[2], "w", newline="", encoding="utf-8") as file:
        f = csv.DictWriter(file, fieldnames=list(rec[0]), lineterminator="\n")
        f.writeheader()
        f.writerows(rec)

    # Paired changes. Negative outside is improved recovery, positive native is worse.
    for f, fam in enumerate(FAMILIES):
        r = read(sys.argv[1], f)
        print(fam)
        for i, book in enumerate(MARKETS[:2]):
            seen = table(book).numpy().ravel()
            n = r['l1'][:,i]
            h = r['recovery'][:,i,:,1:,:4].reshape(N,len(CHECKS),16)
            def change(v):
                return (v[:,-1] - v[:,2]).mean(-1)
            orig = .5*(change(n[:,:,seen]) + change(r['l0'][:,i]))
            gap = change(n[:,:,~seen])
            rec = change(h[:,:,~seen])
            print(book, 'native gap, outside gap, joint change',
                  ci(gap), ci(rec), wilson((orig<0)&(gap>0)&(rec<0)))
