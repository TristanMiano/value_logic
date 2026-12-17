"""Who must benefit, and who is in competition?"""
from pathlib import Path
import numpy as np
from others import ROUTES,SCHEMES,COLUMNS
from summary import table,contrasts,interval
import sys


def publish(work):
    stored = np.stack([np.load(work/'extreme'/f'others{k}.npz')['m'] for k in range(300,380)])
    x = stored.reshape(len(stored),len(SCHEMES),len(ROUTES),7,len(COLUMNS))
    def get(group,recipient='peer',key='care'):
        return x[:,list(SCHEMES).index(group),ROUTES.index(recipient),-1,COLUMNS.index(key)]
    a = get('usual')
    l,c = get('loose'),get('closed')
    fixed = [('public',a,'>',.02),
             ('location',a-get('usual','other'),'>',.055),
             ('mix',a-l,'>',.085),('closed',a-c,'>',.045),
             ('funding',a-get('blind'),'>',.035),
             ('funding_high',get('high')-get('other_blind'),'>',.03),
             ('investment',get('closed','own')-c,'>',.055),
             ('self',get('loose','own')-l,'>',.20),
             ('coefficient',get('usual',key='joint'),'>',.045),
             ('resemblance',get('closed',key='similar')-get('closed',key='away_similar'),'>',.75)]
    outputs = []
    for i,group in enumerate(SCHEMES):
        for j,way in enumerate(ROUTES):
            for h in range(7):
                r = x[:,i,j,h]
                one = r[:,COLUMNS.index('families')]
                outputs.append(dict(setting=group,where=way,day=600*(h+1),
                           single=(one<1.000001).mean(),**dict(zip(COLUMNS,r.mean(0))),
                           **interval(r[:,COLUMNS.index('care')])))
    contrasts(work,'others',fixed,True)
    table(work,'others_time',outputs)


if __name__=='__main__':
    publish(Path(sys.argv[1]))
