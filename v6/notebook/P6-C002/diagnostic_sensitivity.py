"""Exploratory checks of the influence of individual independent units."""
from pathlib import Path
import numpy as np
from diagnostic_summary import read,LIMITS,interval


def main():
    trials=read(Path('diagnostic_trials.csv'))
    print('seed range',min(r['seed'] for r in trials),max(r['seed'] for r in trials))
    for k,b in LIMITS.items():
        x=np.array([r[k] for r in trials])
        limits=[interval(np.delete(x,i),len(LIMITS))[1] for i in range(len(x))]
        print(k,'min, median, max',*(round(v,6) for v in np.quantile(x,[0,.5,1])),
              'exceed',sum(x>b),'minimum LOO lower',round(min(limits),6))
    rows=sorted(trials,key=lambda row:row['payoff'])
    print('worst 5 payoff seeds, old loss, net vs available, acquire vs use loss')
    for r in rows[:5]:
        print(int(r['seed']),*(round(100*r[k],5) for k in ['short','payoff','optimal','askloss','useloss']))
    for k in ['direct','spline','prior','shift','reuse']:
        x=np.array([r[k] for r in trials])
        print('positive',k,sum(x>0),np.median(x))
    print('sum of all paired gains over sum available',
          sum(r['payoff'] for r in trials)/sum(r['optimal'] for r in trials))


if __name__=='__main__':
    main()
