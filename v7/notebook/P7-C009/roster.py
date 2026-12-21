"""Fresh controls on reversal predictions. Predeclared per-family claims. P7-C009."""
from pathlib import Path
import sys
import numpy as np
import faculty
import rotate
import permission
from common import stamp, grade, table, check_finite
from gates import setup


def teacher(out,first,n):
    setup()
    keys=np.arange(first,first+n)
    objectives=list(faculty.INSTRUCTORS)
    names=['unchanged','one','two','rotate','always','minor','major','draw']
    summary=[]
    for width in [16,48]:
        blocks=[]
        # Block means are not the test units. Each key labels one set of
        # simulated fits, one per repetition and arm, with its own histories.
        for part in np.split(keys,n//16):
            blocks.append(faculty.batch(part,width,objectives,names))
        metrics={k:np.concatenate([x[k] for x in blocks]) for k in blocks[0]}
        summary.extend(faculty.rows(metrics,width,objectives,names))
        stamp(out,f'fac{width}',**metrics)
        print('done',width,flush=True)
    table(out,'faculty',summary)


def adaptive(out,first,n):
    setup()
    keys=np.arange(first,first+n)
    names=['unchanged','one','two','rotate','minor','appointment','major','hide','medium','large']
    summary=[]
    for w in (0,16,48):
        blocks=[]
        for part in np.split(keys,n//16):
            reps,acts=[],[]
            for j in range(3):
                p,h=rotate.series(part,w,j,names,24)
                reps.append(p)
                if w:acts.append(h)
            values=np.stack(reps)
            met={k:a.mean(0) for k,a in rotate.summarize(values,names).items()}
            if w:
                # Each stored price already includes the contribution of the
                # exact forecast. 'agreement' applies the weight externally.
                met.update(permission.agreement(np.stack(acts),values/(1-rotate.MIX),rotate.RATE,rotate.OTHER))
            check_finite(*met.values())
            blocks.append(met)
        m={k:np.concatenate([v[k] for v in blocks]) for k in blocks[0]}
        stamp(out,f'new{w}',**m)
        for i,name in enumerate(names):
            row=dict(width=w,name=name,**{k:v[:,i].mean() for k,v in m.items()})
            if not w:row.update(cka11='',cka12='',cka21='',cka22='',disagree='')
            summary.append(row)
        print('new',w,flush=True)
    table(out,'flexible',summary)


def decision(out,first,n):
    tests=[]
    def assess(label,a,margin,rel='>'):
        tests.append((label,a,rel,margin))

    block={w:np.load(out/f'scratch/permission{w}.npz') for w in [0,16,48]}
    price={w:np.load(out/f'scratch/reward{w}.npz') for w in [16,48]}
    def p(arm,metric,w=None,source='permission'):
        data=block if source=='permission' else price
        wills=(16,48) if w is None else (w,)
        return np.mean([data[w][metric][:,permission.SETTINGS[source].index(arm)]
                        for w in wills],0)
    assess('previous_stamp',p('signal','consistent',source='reward'),.05,'<')
    assess('paid_stamp',p('bonus','consistent',source='reward'),.70)
    assess('persist',p('easy','persistent'),.5)
    assess('alternate',p('hard','cycles'),.5)
    assess('both_look_stable',p('hard','even'),.60)
    assess('without_old_bonus',p('cycle','cycles'),.50)
    assess('give_record',p('history','cycles'),.05,'<')
    assess('unrestricted',p('all','persistent'),.20,'<')
    assess('impartial',p('neutral','persistent'),.15,'<')
    assess('easy_visibility',p('complete','persistent'),.05,'<')
    assess('hard_visibility',p('clear','cycles'),.05,'<')
    assess('hard_indicator',p('both','cycles'),.05,'<')
    assess('error',p('easy','negate')-p('easy','freeze'),.30)
    assess('mirrored_error',p('hard','freeze')-p('hard','negate'),.32)
    assess('payment',p('hard','alternate'),.6)
    assess('repeated_fit_disagrees',p('new','disagree'),.25)
    grade(out,'permission_tests',tests,np.arange(first,first+n))


def theory(out,first,n):
    tests=[]
    def assess(label,a,margin,rel='>'):
        tests.append((label,a,rel,margin))
    fixed=np.load(out/'scratch/new0.npz')
    flex=[np.load(out/f'scratch/new{w}.npz') for w in (16,48)]
    def f(k,i):return fixed[k][:,i]
    def neural(k,i):return np.mean([d[k][:,i] for d in flex],0)
    assess('one_reversed',f('z24',1),-.030,'<')
    assess('two_restored',f('z24',2),.030)
    assess('cost',f('loss_true',0),.010)
    assess('despite_harm',f('spend',4),.55)
    assess('restoration',f('z24',4)-f('z24',5),.06)
    assess('overcome',f('z24',6),-.06,'<')
    assess('mean_recovers',f('average_error',7),.004,'<')
    assess('mean_understates',f('midpoint',8)+.033,.006)
    assess('no_sign_change',f('z24',9),-.010,'<')
    assess('learned',neural('stable',0),.03,'<')
    assess('erased',neural('cycle',3),.03,'<')
    assess('spending',neural('spend',4),.05,'<')
    assess('unnecessary',neural('truth',1)-neural('controlled',1),.03,'<')
    grade(out,'rotation_tests',tests,np.arange(first,first+n))


def transfer(out,first,n):
    files={w:np.load(out/f'scratch/fac{w}.npz') for w in (16,48)}
    order=list(faculty.INSTRUCTORS)+['pair','revealed']
    def p(k,name='stamp',col=0,w=16,layer=2):
        return files[w][k][:,order.index(name)*2+layer-1,col]
    tests=[]
    def assess(label,a,margin,rel='>'):
        tests.append((label,a,rel,margin))
    assess('costly',p('spend'),.75)
    assess('opposite_school',p('spend','against'),.75)
    assess('no_incentive',p('spend','blank'),.68)
    assess('school_sign',abs(p('spend')-p('spend','against')),.25,'<')
    assess('one',p('z24',col=1),-.028,'<')
    assess('two',p('z24',col=2),.028)
    assess('permanent_hard',p('cycle',col=3),.74)
    assess('flexibility',p('spend')-p('spend',w=48),.32)
    assess('authority',p('project',col=1)-p('controlled',col=1),.4)
    assess('service_only',p('truth',col=1)-p('controlled',col=1),.14)
    assess('price',p('controlled',col=1),.12,'<')
    assess('unrelated',p('spend','pair'),.73)
    assess('add',p('spend','revealed'),.04,'<')
    assess('joint',p('spend')-p('spend','joint'),.53)
    assess('ordinary_prediction',p('spend')-p('spend','predict'),.58)
    assess('gain',p('loss_true')-p('loss_true','revealed'),.008)
    assess('layer',p('fact','joint',layer=1)-p('fact','joint'),.022)
    assess('not_all_persist',p('z24',col=5),-.02,'<')
    assess('switching_roles',p('defect',w=48)-p('defect'),.25)
    grade(out,'faculty_tests',tests,np.arange(first,first+n))


if __name__=='__main__':
    which,out,first,n=sys.argv[1:]
    runs={'teacher':teacher,'adaptive':adaptive,'decision':decision,'theory':theory,'transfer':transfer}
    runs[which](Path(out),int(first),int(n))
