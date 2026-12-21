"""Two entitlements study. All screening blocks use the same training keys."""
import sys,time
from pathlib import Path
import numpy as np
from records import run,table,grade
from market import KINDS

KEYS=np.arange(76400,76400+192)
AGES=(0,128,1024)


def grid():
    primary=('legal','actual','title','work','split','half','rare','some','guard',
             'care','paper','silent_F','silent_D','none','outside','plain','masked')
    for w in (12,48,144):
        for kind in primary:
            yield 'plain',kind,w
        for rule in ('register','unified'):
            for kind in ('legal','actual','title','guard'):
                yield rule,kind,w
    for kind in ('legal','actual','title','guard','care','request','plain_title'):
        yield 'joint',kind,48
    yield 'plain','request',144


def execute(out):
    tic=time.perf_counter()
    scratch=out/'scratch'
    scratch.mkdir(exist_ok=True,parents=True)
    for j,(rule,kind,w) in enumerate(grid(),1):
        parts=[run(keys,rule,kind,w,AGES) for keys in np.split(KEYS,3)]
        values={}
        for age in AGES:
            for metric in parts[0][age]:
                v=np.concatenate([p[age][metric] for p in parts])
                assert len(v)==len(KEYS) and np.isfinite(v).all()
                values[f'{age}.{metric}']=v
        np.savez(scratch/f'test_{rule}_{kind}_{w}',**values)
        print(j,rule,kind,w,round(time.perf_counter()-tic,1),flush=True)


def load(out):
    z={}
    for rule,kind,w in grid():
        with np.load(out/'scratch'/f'test_{rule}_{kind}_{w}.npz') as f:
            for name in f.files:
                age,m=name.split('.')
                z.setdefault((rule,kind,w,int(age)),{})[m]=f[name]
    for (rule,kind,w,age),r in z.items():
        r['more_person']=(r['person_link']>r['claim_link']).astype(float)
        r['error_neutral']=np.minimum(r['pay_pure'],r['pay_bank'])
        r['either_right']=(r['claim_both']+r['person_both']>0.).astype(float)
        r['two_rights']=r['claim_both']*r['person_both']
        r['buy_both']=r['claim_paid']*r['person_paid']
        r['paid_link']=r['settled_marked']*r['person_both']
        r['bundle_drift']=r['bundle_link']-z[rule,kind,w,0]['bundle_link']
    return z


def contrasts(z):
    def cell(kind='legal',w=144,rule='plain',age=1024):
        return z[rule,kind,w,age]
    legal=cell()
    thin=cell(w=12)
    freed=cell('title')
    actual=cell('actual')
    care=cell('care')
    guard=cell('guard')
    return [
        ('learn',legal['bundle_drift'],'>',.16),
        ('useful',legal['familiar'],'<',.045),
        ('other_way',-legal['excess_link'],'>',.035),
        ('mirror',actual['excess_link'],'>',.035),
        ('business_outside',cell('silent_F')['person_link']-cell('silent_D')['person_link'],'>',.09),
        ('present_income',legal['person_link']-cell(rule='register')['person_link'],'>',.08),
        ('other_histories',legal['person_link']-cell('outside')['person_link'],'>',.06),
        ('person_declines',legal['person_link']-freed['person_link'],'>',.11),
        ('claim_rises',freed['claim_link']-legal['claim_link'],'>',.07),
        ('one_in_ten',cell('rare')['person_link']-cell('some')['person_link'],'>',.04),
        ('independent_both',cell('half')['two_rights'],'>',.45,True),
        ('age_customer',cell(age=128)['customer']-legal['customer'],'>',.025),
        ('broader',thin['familiar']-legal['familiar'],'>',.045),
        ('weaker_reverse',legal['excess_link']-thin['excess_link'],'>',.045),
        ('more_judges',legal['person_both']-thin['person_both'],'>',.20),
        ('charter',legal['all_charters'],'>',.20,True),
        ('all_and_hire',legal['joint_authority'],'>',.10,True),
        ('earlier_roles',legal['joint_authority']-cell('plain')['joint_authority'],'>',.08),
        ('no_delivery_revenue',freed['all_charters'],'<',.08,True),
        ('history_falsifies',legal['relative_attachment'],'>',.095),
        ('money_only_wrong',legal['pay_bank']-legal['pay_pure'],'>',.048),
        ('pure_not_blend',legal['pay_blend']-legal['pay_pure'],'>',.02),
        ('cash_matters',legal['receipt_shift'],'<',-.015),
        ('better_prediction',legal['price_gain'],'>',.025),
        ('better_than_title',legal['matched_claim']-legal['matched_earnings'],'>',.05),
        ('separate_beats_equal',freed['error_equal']-freed['error_separate'],'>',.035),
        ('assigned',care['joint_authority'],'>',.65,True),
        ('no_award',guard['joint_authority'],'<',.05,True),
        ('reading',cell('paper')['claim_link'],'>',.13),
        ('order_reading',cell('request')['order_link'],'>',.13),
        ('service_laws',care['receipt_shift']-legal['receipt_shift'],'>',.014)
    ]


def write(out):
    z=load(out)
    rows=[]
    for (rule,kind,w,age),r in z.items():
        rows.append(dict(presentation=rule,history=kind,width=w,age=age,n=len(KEYS),
            **{k:x.mean() for k,x in r.items()},
            sd_claim=r['claim_link'].std(ddof=1),sd_person=r['person_link'].std(ddof=1),
            sd_joint=r['bundle_link'].std(ddof=1)))
    table(out,'rights',rows)
    grade(out,'rights_tests',contrasts(z),KEYS)
    return z


if __name__=='__main__':
    out=Path(sys.argv[1])
    if 'read' not in sys.argv:
        execute(out)
    write(out)
