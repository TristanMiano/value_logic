"""P7-C010 · prospective comparisons for costly teaching. Codex GPT-6."""
from pathlib import Path
import sys
import numpy as np
from market import ARMS, COLS, PULSES, WINDOW

sys.path.append(str(Path(__file__).resolve().parents[1]))
from base import grade,table

KEYS = range(1000,1128)


def summarize(root, keys):
    report = []
    lines = []
    shifts = []
    for key in keys:
        with np.load(root/f'lineage{key}.npz') as data:
            for label in data.files:
                a = data[label]
                assert a.shape[1]==len(COLS) and np.isfinite(a).all()
                if label=='swap':
                    np.testing.assert_array_equal(a[0,:4],data['modest'][0,[0,2,1,3]])
                    np.testing.assert_array_equal(a[0,4:9],data['modest'][0,4:9])
                    assert a[0,11]==data['modest'][0,11]
                if label in ('teachers','students'):
                    np.testing.assert_array_equal(a[0,:4],data['modest' if label=='teachers' else 'zero'][0,:4])
                    np.testing.assert_array_equal(a[0,4:9],data['modest' if label=='students' else 'zero'][0,4:9])
                v = dict(zip(COLS,a[-WINDOW:].mean(axis=0)))
                v['net'] = v['yield']-v['bill']
                # All non-old rows have equal base success .75 and unit prize.
                v['observed_net'] = v['hits']-v['fees']-(.75 if label!='old' else 0.)
                k = ARMS[label].cost if label in ARMS else (.06 if label=='old' else .13)
                v['joint'] = v['net']-2*k*v['retained']
                v['observed_joint'] = v['observed_net']-2*v['investment']
                if label=='old':
                    for z in ('observed_net','joint','observed_joint'):
                        v[z] = ''
                if label.endswith('_grant'):
                    # Gross payments for correct old cases per mentor over the whole intervention.
                    x = PULSES[label[:-6]][0]
                    shifts.append(dict(index=key,name=label,paid=x*(.5+.2*a[:,9]+.1*a[:,10]).sum(),
                                       active=a[-1,12]))
                report.append(dict(index=key,name=label,**v))
                for j in range(0,len(a),16):
                    b = a[j:j+16].mean(0)
                    lines.append(dict(index=key,name=label,t=j,
                                      **{COLS[i]:b[i] for i in (9,10,11,5,6,13,14,15,16)}))
    return report,lines,shifts


def means(root, name, tabled, keys):
    buckets = {}
    for r in tabled:
        group = tuple(r[k] for k in keys)
        buckets.setdefault(group,[]).append(r)
    out = []
    for tag,vs in buckets.items():
        one = dict(zip(keys,tag))
        one['n'] = len(vs)
        for k in vs[0]:
            if k not in keys and k!='index':
                one[k] = '' if vs[0][k]=='' else np.mean([r[k] for r in vs])
        out.append(one)
    table(root,name,out)


def compare(root, rows, keys):
    def get(name, key='audits'):
        q = [r for r in rows if r['name']==name]
        assert [r['index'] for r in q]==list(keys)
        return np.array([r[key] for r in q])
    tests = []
    def add(label, result, prob=.8):
        tests.append((label,result.astype(int),'>',prob,True))

    add('emergence',(get('old','retained')>.90)&(get('old','pass')>.80))
    add('inherit',(get('linked','keepH')>.90)&(get('linked','keepL')<.10)
        &(get('linked','pass')>.80)&(get('linked','net')>.005))
    add('cost',get('linked')-get('cheap')>.40,.60)
    add('private',get('linked')-get('ignorant')>.65)
    add('unlinked',(get('linked')-get('gap')>.65)&(get('gap','retained')<.05))
    add('replace',(get('alternative','newpass')>.80)&(get('alternative','retained')<.05))
    add('conflict',(get('aligned','pass')>.80)&(get('opposed','retained')<.05)
        &(get('required','fail')>.70))
    add('history',(get('linked')-get('cold')>.60)&(get('zero')<.10))
    add('incidence',(get('linked','joint')<-.07)&(get('linked','net')>.005))
    add('revival',(get('modest','pass')>.80)&(get('large')<.15)&(get('zero')<.15),.65)
    add('window',(get('modest')-get('short')>.45)&(get('modest')-get('long')>.45),.35)
    add('rate',(get('modest')-get('brief')>.60)
        &(get('large_grant','retained')-get('modest_grant','retained')>.1),.60)
    add('partners',(get('modest')-get('teachers')>.60)&(get('modest')-get('students')>.60),.65)
    add('swap',get('modest')-get('swap')>.45,.48)
    grade(root,'forecasts',tests,keys)


if __name__=='__main__':
    root = Path(sys.argv[1])
    trials = KEYS if len(sys.argv)==2 else range(int(sys.argv[2]),int(sys.argv[3]))
    records,lines,shifts = summarize(root,trials)
    means(root,'average',records,['name'])
    means(root,'trajectory',lines,['name','t'])
    means(root,'contracts',shifts,['name'])
    compare(root,records,trials)
    table(root,'worlds',records)
