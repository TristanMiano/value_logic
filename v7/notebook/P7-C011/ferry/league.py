"""Scoring paired ecologies and prospective bridge to adviser comparisons."""
import argparse
import csv
from scipy.stats import t as student
from harbor import *

COUNTS = tuple(range(664100,664196))
MODES = {'neutral':(0,False), 'alone':(1,False), 'fixed':(0,True),
         'private':(1,True), 'vote':(2,True), 'adult':(1,True,1),
         'exact':(1,True,0,1), 'misled':(1,True,0,2)}
COLS = "birth open money left right paid_left paid_right together private_left private_right first_quote second_quote".split()
HYPOTHESES = [
    # names, direction, meaningful margins
    ('bridge_birth',1,.27),
    ('bridge_late',-1,.40),
    ('bridge_adopt',1,.90),
    ('early_burden',1,.012),
    ('joint_gain',1,.015),
    ('own_gain',-1,-.003),
    ('adult_loss',1,.004),
    ('exact_dissent',-1,-.003),
    ('authority_cost',-1,-.002),
    ('authority_value',1,.0015),
    ('authority_shift',1,.60),
    ('knowledge',1,.010),
    ('late_match',1,.025),
    ('advice_low',-1,.18),
    ('advice_birth',1,.30),
    ('advice_locked',-1,-.0002),
    ('advice_rights',1,.50),
    ('bridge_adviser',1,.06),
    ('held_transfer',1,.010),
    ('held_effect',1,.005),
    ('neutral_order',1,.10),
]


def averages(path):
    return dict(zip(COLS,short(path)))


def run_one(key):
    tape=noise(key)
    worlds={}
    rows=[]
    paths={}
    for name,r in [('bridge',.16), ('advice',.32)]:
        for reg,climate in enumerate(['four','six','split']):
            for mode,v in MODES.items():
                if mode=='misled' and reg!=2:
                    continue
                path=go(tape,r,reg,*v)
                worlds[name,climate,mode]=averages(path)
                paths[name,climate,mode]=path
                for start in (0,10,30,70):
                    rows.append(dict(key=key,task=name,condition=climate,mode=mode,
                                     start=start,**dict(zip(COLS,path[start:start+10].mean((0,1))))))
    unit={}
    fixed,priv=worlds['bridge','four','fixed'],worlds['bridge','four','private']
    unit['bridge_birth']=priv['birth']-fixed['birth']
    unit['bridge_late']=(priv['left']+priv['right'])/2
    unit['bridge_adopt']=(priv['paid_left']+priv['paid_right'])/2
    unit['early_burden']=fixed['money']-(priv['money']-priv['together'])
    unit['joint_gain']=priv['together']
    unit['own_gain']=(priv['private_left']+priv['private_right'])/2
    unit['adult_loss']=priv['money']-worlds['bridge','four','adult']['money']
    ex=worlds['bridge','four','exact']
    unit['exact_dissent']=(ex['private_left']+ex['private_right'])/2
    def changes(name,climate):
        return worlds[name,climate,'private']['money']-worlds[name,climate,'fixed']['money']
    unit['authority_cost']=changes('bridge','six')
    unit['authority_value']=changes('bridge','split')
    def gate(name,climate):
        return worlds[name,climate,'vote']['open']
    unit['authority_shift']=gate('bridge','split')-gate('bridge','six')
    unit['knowledge']=worlds['bridge','split','private']['money']-worlds['bridge','split','misled']['money']
    b,a=worlds['bridge','four','private'],worlds['advice','four','private']
    unit['late_match']=b['left']-worlds['bridge','four','fixed']['left']
    unit['advice_low']=(a['left']+a['right'])/2
    unit['advice_birth']=a['birth']-worlds['advice','four','fixed']['birth']
    unit['advice_locked']=changes('advice','split')
    unit['advice_rights']=gate('bridge','split')-gate('advice','split')
    unit['bridge_adviser']=b['birth']-a['birth']
    # New trials in the other field. Expose all the late inherited thresholds
    # from the original bridge population to eight new practice days.
    old=paths['bridge','four','private'][-10:,:,0]
    new=noise(key+1000000)
    signal=law(.32)
    transfer=[]
    for j in range(len(old)):
        a=np.rint(old[j]*STEPS).astype(np.int64)
        transfer.append(replay(a,new[2][j:j+1],signal))
    z=np.array(transfer)
    unit['held_transfer']=z[:,:,2].mean()
    unit['held_effect']=z[:,:,7].mean()
    unit['neutral_order']=priv['birth']-worlds['bridge','four','alone']['birth']
    return rows,unit


def replay(genes,days,law):
    # one public signal, no change to genes or selection
    cdf,signals,money,response=law
    n=len(genes)
    out=np.zeros((n,12))
    for j,g in enumerate(genes):
        d=np.searchsorted(cdf[g],days[0,j,0])
        b=signals[1,d].mean()
        z=int(np.rint(b*STEPS))
        x,y=X[[g,z]]
        pick=(P/2*(1-EARLY)*((b-x)**2-(b-y)**2)>FEE)
        z=z if pick else g
        pay=EARLY*money[1,g]+(1-EARLY)*money[1,z]-FEE*pick
        out[j,2]=pay
        out[j,7]=pay-money[1,g]
    return out


def table(out,name,rows):
    with (out/(name+'.csv')).open('w',encoding='utf8',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        writer.writeheader()
        for row in rows:
            writer.writerow({k:(f'{float(v):.10g}' if isinstance(v,(float,np.floating)) else v)
                             for k,v in row.items()})


def score(keys,out):
    acc={}
    unit=[]
    for key in keys:
        rows,z=run_one(key)
        assert all(np.isfinite(v) for v in z.values())
        for row in rows:
            idx=tuple(row[j] for j in ('task','condition','mode','start'))
            acc.setdefault(idx,[]).append([row[j] for j in COLS])
        unit.append(dict(key=key,**z))
    means=[]
    for idx,lines in acc.items():
        means.append(dict(zip(('task','condition','mode','start',*COLS),(*idx,*np.mean(lines,axis=0)))))
    n=len(unit)
    limit=student.ppf(1-.025/len(HYPOTHESES),n-1)
    tests=[]
    for name,direction,target in HYPOTHESES:
        x=np.array([r[name] for r in unit])
        error=limit*x.std(ddof=1)/np.sqrt(n)
        tests.append(dict(test=name,n=n,mean=x.mean(),low=x.mean()-error,high=x.mean()+error,
                          direction='>' if direction>0 else '<',target=target,
                          hit=int(direction*(x.mean()-target)>error)))
    out.mkdir(parents=True,exist_ok=True)
    table(out,'worlds',means)
    table(out,'tests',tests)
    table(out,'units',unit)
    print(sum(z['hit'] for z in tests),len(tests))


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument("output",type=Path)
    args=parser.parse_args()
    score(COUNTS,args.output)
