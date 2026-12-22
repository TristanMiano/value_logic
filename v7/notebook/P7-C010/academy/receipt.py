"""Matched prices of installing the same lessons under different authority."""
from control import *


def run(out,keys):
    scripts=course(np.arange(len(keys))*4)
    work={}
    table1=[]
    for kind,rule in [('old','joint'),('bank','joint'),('cross','joint'),
                      ('control','joint'),('old','register')]:
        book=study(keys,64,scripts,kind,rule)
        for stage,data in book.items():
            if rule=='joint':
                work[(kind,stage)]=data
            table1.append(dict(kind=kind,rule=rule,stage=stage,
                               **{c:z.mean() for c,z in data.items()}))
        print(kind,rule,flush=True)
    table(out,'dependence',table1)
    def col(k,s,tag='premium'):
        return work[k,s][tag].astype(float)
    before=col('old','before')
    after=col('old','money')
    diag=col('old','across')
    bonus=col('control','across')
    bm=col('control','money')
    tests=[
        ('old',before,'>',.065),
        ('history',after-col('bank','money'),'>',.025),
        ('owner',after-diag,'>',.02),
        ('zero_high',diag,'<',.025),
        ('zero_low',diag,'>',-.025),
        ('calibration',col('old','money','correct')-col('old','before','correct'),'>',.65),
        ('strict',col('old','money','both'),'<',.25,True),
        ('erosion',col('control','before')-bm,'>',.025),
        ('contrast',bonus-bm,'>',.035),
        ('reversal',bonus-bm+after-diag,'>',.065),
        ('pay',bonus,'>',.11),
        ('free',col('cross','across'),'<',.025),
        ('personal',col('control','across','zero')-col('control','across','own'),'>',.045),
        ('positive',col('control','across','both'),'>',.15,True)]
    grade(out,'coupling',tests,keys)


if __name__=='__main__':
    run(sys.argv[1],np.arange(92000,92192))
