"""Codex (GPT-6) P7-C012. Four projects. Opportunity to wait."""
from prepay import *

TESTS=[
 ('list_flip','',1,.96),('ols_flip','',1,.96),
 ('list_joint','',1,.76),('ols_joint','',1,.88),
 ('four_list_low','one_list_low',1,.39),('one_list_high','four_list_high',1,.39),
 ('common_list_low','one_list_low',-1,.02),('common_list_low','one_list_low',1,-.02),
 ('one_list_fee','four_list_fee',1,.30),
 ('four_list_cheap','one_list_cheap',1,.026),
 ('one_list_dear','four_list_dear',1,.010),
 ('four_ols_cheap','one_ols_cheap',1,.026),
 ('one_ols_dear','four_ols_dear',1,.010),
 ('list_delay','',1,.62),('ols_delay','',1,.78),
 ('four_ols_cheap_gain','',1,.014),('one_ols_dear_gain','',1,.005),
 ('four_list_cheap_gain','',1,.01),('one_list_dear_gain','',1,.003)
]


def save(name,items):
    with (Path(__file__).parent/name).open('w',newline='') as f:
        w=csv.DictWriter(f,list(items[0]),lineterminator='\n')
        w.writeheader()
        for d in items:w.writerow({k:round(v,10) if isinstance(v,float) else v for k,v in d.items()})


if __name__=='__main__':
    blocks=[]
    for i in range(B):
        a=panel(START+i)
        blocks.append({k:x.mean() for k,x in a.items()})
    save('times_blocks.csv',[dict(block=i,**a) for i,a in enumerate(blocks)])
    means={k:np.mean([a[k] for a in blocks]) for k in blocks[0]}
    save('times_means.csv',[dict(key=k,mean=g) for k,g in means.items()])
    rows=[]
    c=t.ppf(1-.05/(2*len(TESTS)),B-1)
    for l,r,s,m in TESTS:
        x=np.array([a[l]-a.get(r,0.) for a in blocks])
        g=x.mean()
        e=c*x.std(ddof=1)/np.sqrt(B)
        rows.append(dict(left=l,right=r or '-',direction='>' if s==1 else '<',
                         margin=m,mean=g,lower=g-e,upper=g+e,passed=int(s*g-e>s*m)))
    save('times_tests.csv',rows)
    print(sum(d['passed'] for d in rows),'of',len(rows))
