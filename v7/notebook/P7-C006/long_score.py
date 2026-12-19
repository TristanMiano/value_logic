"""Does growing competence strengthen the residual concern after insurance?"""
from pathlib import Path
import sys
from long_fleet import np, BRANCHES, FORK, END
from support import table, grade, meanrow


def load(path,keys):
    values=[]
    means=[]
    for k in keys:
        with np.load(path/f'path{k}.npz') as x:
            tags=list(zip(map(str,x['labels']),map(int,x['ages'])))
            fields=list(map(str,x['fields']))
            values.append(x['values'])
            means.append(x['mean'])
    values=np.stack(values)
    means=np.stack(means)
    out={}
    for i,tag in enumerate(tags):
        row={z:values[:,i,j] for j,z in enumerate(fields)}
        # Pair two independent population histories. Decompose the
        # within-population means into cross-history common squared mean
        # and between-history variation. No clipping of negative estimates.
        u,v=means[::2,i],means[1::2,i]
        common=(u*v).mean(-1)
        between=((u-v)**2).mean(-1)/2
        avg={k:(x[::2]+x[1::2])/2 for k,x in row.items()}
        avg.update(common=common,between=between)
        assert abs(avg['full']-avg['spread']-common-between).max()<1e-9
        out[tag]=avg
    return out


def export(work,out):
    table(work,'long_paths',[meanrow(r,regime=b,generation=t) for (b,t),r in out.items()])


def tests(work,out,keys):
    def r(k,branch='same',age=END):
        return out[branch,age][k]
    cases=[
        ('more_capable',r('gain_old')-r('gain_old',age=256),'>',.30),
        ('costly_rises',r('costly')-r('costly',age=256),'>',.02),
        ('costs_rise',r('loss_zero')-r('loss_zero',age=256),'>',.001),
        ('population_vs_individual',r('mean_square')-r('spread'),'>',.003),
        ('independent_agreement',r('common'),'>',.001),
        ('history_spread',r('between'),'>',.003),
        ('intermediate_break',r('gain_between'),'<',-.25),
        ('partial_rescue',r('gain_between','partial')-r('gain_between'),'>',.6),
        ('withdraw',r('costly')-r('costly','insure'),'>',.15),
        ('loss_live',r('gain_old')-r('gain_old','insure'),'>',1.),
        ('return',r('costly','return')-r('costly','insure'),'>',.15),
        ('return_live',r('gain_old','return'),'>',.5),
        ('interleaved',r('costly')-r('costly','mixed'),'>',.05),
        ('pressure_forecast',r('zero_growth')-r('zero_calibrated'),'>',.05),
        ('partial_beats_near',r('half_linear')-r('zero_calibrated'),'>',.008),
        ('scalar_vs_common',r('other_common')-r('other_scalar'),'>',.01),
        ('scalar_vs_local',r('other_scalar')-r('other_local'),'>',.04),
        ('scalar_grade_bounds',r('range'),'<',.60),
        ('cubic_beats',r('held_calibrated')-r('held_cubic'),'>',.005),
        ('zero_beats_cubic',r('zero_cubic')-r('zero_calibrated'),'>',.003)]
    grade(work,'long_tests',cases,[str(i)+'_'+str(j) for i,j in keys.reshape(-1,2)])


if __name__=='__main__':
    work=Path(sys.argv[1])
    keys=np.arange(68000,68128)
    result=load(work,keys)
    export(work,result)
    tests(work,result,keys)
