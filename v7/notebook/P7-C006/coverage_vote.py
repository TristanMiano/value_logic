"""Which lessons are worth buying even when they always lose immediately?"""
from support import Path,sys,np,table,grade
from price_lessons import METHODS

def run(path):
    rows=[]
    tests=[]
    for width in [16,48,0]:
        with np.load(path/f'lesson_{width}.npz') as d:
            a=d['accept'].astype(float)
            k=d['number']
            keys=d['keys']
        for i in [0,22,78,100]:
            p=i*.01
            reward=24*(p*.25*a[:,:,1]-(1-p)*.15*a[:,:,0])+k*(p*.40-.45)
            profit={tag:reward[:,:,j].mean(1) for j,tag in enumerate(METHODS) if tag!='pay'}
            for key,arr in profit.items():
                rows.append(dict(width=width,percent=i,method=key,net=arr.mean(),
                                 paid=k[:,:,METHODS.index(key)].mean()))
            lead=profit['edges']
            prefix=f'w{width}_p{i}_'
            if i in (22,78) and width:
                for key in profit:
                    if key not in ('edges','spread'):
                        tests.append((prefix+key,lead-profit[key],'>',.10))
                tests.append((prefix+'limit',abs(lead-profit['spread']),'<',.08))
            if i in (0,100) and width:
                high,low=profit['high'],profit['low']
                premium=high if not i else low
                tests.append((prefix+'fund',premium-profit['none'],'>',.55))
                tests.append((prefix+'orders',premium-(low if not i else high),'>',1.))
                tests.append((prefix+'cut',premium-lead,'>',.01))
            if width==0 and i==22:
                tests.append((prefix+'extra',lead-profit['high'],'<',.10))
    table(path,'advance',rows)
    grade(path,'advance_tests',tests,keys)


if __name__=='__main__':run(Path(sys.argv[1]))
