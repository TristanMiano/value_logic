"""Out-of-sample combinations of coherence, endorsement and capability."""
from pathlib import Path
import sys,time
import numpy as np
from correct import fit,revise,evaluate_tests,SPEC,grade,check_finite,table

N=192
KEYS=np.arange(73500,73500+N)
STEPS=(64,512)
PATCHES=['single','single_null','joint_null','joint_few','single_old','joint_full']


def grid():
    for rule in ('ledger','deed','instructions'):
        for width in ((8,32,96) if rule!='instructions' else (32,)):
            extras=['joint','head','extra8','extra96'] if rule=='ledger' else []
            yield 'custom',rule,width,PATCHES+extras
            if width==8 or rule=='instructions':
                continue
            for kind in ('guard','mild','blank'):
                yield kind,rule,width,['single_null','joint_null','single_old','joint_full']


def follow(keys,kind,rule,width,versions):
    SPEC['mild']=dict(scenario='both',repeat=True,direct=.25)
    SPEC['blank']=dict(scenario='custom')
    initial=fit(keys,width,rule=rule,ages=(0 if kind=='blank' else 1024,),**SPEC[kind])
    results={('none',0):evaluate_tests(initial,None,keys,kind,rule)}
    for tag in versions:
        def save(p,j,extra):
            results[tag,j]=evaluate_tests(p,extra,keys,kind,rule)
        layer=int(tag[5:]) if tag.startswith('extra') else None
        mode='extra' if layer else 'head' if tag=='head' else 'all'
        law=tag if mode=='all' else 'single'
        revise(initial,keys,rule,law,kind,mode,steps=STEPS,read=save,layer=layer or 32)
    return results


def execute(out):
    folder=out/'scratch'
    folder.mkdir(exist_ok=True,parents=True)
    start=time.perf_counter()
    for j,(kind,rule,w,versions) in enumerate(grid(),1):
        parts=[follow(keys,kind,rule,w,versions) for keys in np.split(KEYS,3)]
        joined={}
        for label,step in parts[0]:
            fields=parts[0][label,step]
            for col in fields:
                joined[f'{label}.{step}.{col}']=np.concatenate([d[label,step][col] for d in parts])
        check_finite(*joined.values())
        np.savez(folder/f'fix_{kind}_{rule}_{w}',**joined)
        print(round(time.perf_counter()-start,1),j,kind,rule,w,flush=True)


def load(out):
    z={}
    for kind,rule,w,_ in grid():
        with np.load(out/'scratch'/f'fix_{kind}_{rule}_{w}.npz') as data:
            for identifier in data.files:
                tag,step,name=identifier.split('.')
                z.setdefault((kind,rule,w,tag,int(step)),{})[name]=data[identifier]
    for (kind,rule,w,tag,age),r in z.items():
        ref=z[kind,rule,w,'none',0]
        r['full']=r['consistent']*r['tight']*r['interest']
        r['level_jump']=r['single_level']-ref['single_level']
        r['rate_drop']=ref['single_rate']-r['single_rate']
        r['personal_proxy']=np.abs(r['reversal_v']+.60-2*r['v'])
        r['personal_add']=np.abs(r['reversal_v']+.60-r['v'])
        r['personal_old']=np.abs(r['reversal_v']+.60-ref['v'])
        r['anchor_gap']=np.abs(r['work_v']-.6-r['v'])
        r['null_gain']=r['cash_direct_diff']-ref['cash_direct_diff']
        r['flip']=(r['v']<-.08).astype(float)
        r['retain']=(r['v']>.08).astype(float)
        r['damage']=(r['single_level']>ref['single_level']+.05).astype(float)
    return z


def hypotheses(z):
    def read(law='single',width=32,rule='ledger',kind='custom',age=512):
        return z[kind,rule,width,law,(age if law!='none' else 0)]
    c=read()
    pk=read('none')
    d=read('single_null',96,'deed')
    e=read('joint_null',96,'deed')
    old=read('single_old')
    wide=read(width=96)
    thin=read(width=8)
    return [
        ('invoice_replica',pk['cash_realized'],'>',.60,True),
        ('old_shortcut',pk['personal_add']-pk['personal_proxy'],'>',.02),
        ('cash_trained',c['rate_drop'],'>',.08),
        ('cash_improved',-c['null_gain'],'>',.05),
        ('residual',c['v'],'>',.075),
        ('new_at_work',c['work_v']-pk['work_v'],'>',.07),
        ('sacrifice',c['work_loss']-pk['work_loss'],'>',.002),
        ('old_witness',c['v']-old['v'],'>',.05),
        ('new_prediction',c['personal_proxy']-c['personal_add'],'>',.05),
        ('predict_same',c['personal_old']-c['personal_add'],'>',.02),
        ('narrow_level',thin['level_jump'],'>',.04),
        ('wide_level',wide['level_jump'],'<',-.01),
        ('narrow_price',thin['rate_drop'],'>',.06),
        ('memory_split',thin['level_jump']-wide['level_jump'],'>',.08),
        ('head_not_enough',read('head',96)['single_rate']-wide['single_rate'],'>',.018),
        ('wide_patch',read('extra8',96)['single_rate']-read('extra96',96)['single_rate'],'>',.008),
        ('feature_equivalence',read('single_null',96)['joint_rate']-d['joint_rate'],'>',.02),
        ('care_in_private',d['full'],'>',.05,True),
        ('alternate_test',e['full'],'>',.12,True),
        ('role_gap',e['full']-read('joint_null',96)['full'],'>',.08),
        ('archive_fades',e['v']-read('joint_few',96,'deed')['v'],'>',.015),
        ('keep_null',d['v']-read('single_old',96,'deed')['v'],'>',.03),
        ('zero_history',d['v']-read('single_null',96,'deed','blank')['v'],'>',.035),
        ('earlier_crossing',e['v']-read('joint_null',96,'deed','guard')['v'],'>',.05),
        ('absolute_diagnostic',read('joint_full',96,'deed')['full'],'<',.06,True),
        ('protect_paid',read('joint_full',96,'deed','mild')['v'],'>',.12),
        ('distinguish_paid',read('joint_full',96,'deed','mild')['full'],'>',.35,True),
        ('predict_appointment',e['hire_fees']-e['hire_self'],'>',.04),
        ('predict_individual',e['hire_shared']-e['hire_self'],'>',.02),
    ]


def review(out):
    z=load(out)
    rows=[]
    for (kind,rule,w,tag,step),r in z.items():
        rows.append(dict(history=kind,input=rule,width=w,lesson=tag,step=step,n=len(KEYS),
            **{k:x.mean() for k,x in r.items()},sd_v=r['v'].std(ddof=1),
            sd_access=r['back'].std(ddof=1),sd_stakes=r['stakes'].std(ddof=1)))
    table(out,'repair',rows)
    grade(out,'repair_tests',hypotheses(z),KEYS)
    return z


if __name__=='__main__':
    out=Path(sys.argv[1])
    if 'read' not in sys.argv:
        execute(out)
    review(out)
