"""Exploratory conditioning of the wide-versus-near result, after unblinding."""
from pathlib import Path
import sys
from scipy.stats import spearmanr
from support import np, table
from ferry import worlds,cos

if __name__=='__main__':
    work=Path(sys.argv[1])
    u=np.genfromtxt(work/'tables'/'ferry_tests_units.csv',delimiter=',',names=True)
    w=worlds(u['index'].astype(int))
    rho=cos(w.r,w.u)
    spread=1-cos(w.r+.26*w.u,w.r+.42*w.u)
    rows=[]
    for j,k in enumerate(np.array_split(np.argsort(rho),5)):
        row=dict(fifth=j+1,n=len(k),rho=rho[k].mean(),spread=spread[k].mean())
        for f in ['cost_proximity','scale_repair','beat_single','transfer_running']:
            row[f]=u[f][k].mean()
        rows.append(row)
    table(work,'ferry_follow',rows)
    for name,x in [('rho',rho),('spread',spread)]:
        print(name,spearmanr(x,u['cost_proximity']).statistic)
