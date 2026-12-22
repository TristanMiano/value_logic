"""Fresh siblings and fixed test assignments separate successful volunteering from sorting."""
from pairs import *

KEYS=list(range(401,529))


def score(d):
    def view(key,office='vote'):
        panel=d[(d.arm==key)&(d.office==office)].set_index('key').sort_index()
        assert list(panel.index)==KEYS
        return panel
    i=view('initial')
    r=view('initial','random')
    m=view('initial','cash')
    a=view('joint')
    h=view('heir')
    f=view('flex')
    g=view('heir','random')
    c=view('heir','cash')
    v=view('flex','cash')
    return table([
        ('lose',-i.live,.22),
        ('endorse',i.approval,.055),
        ('teacher',i.own_same_cash,.025),
        ('filter',i.diff_same_cash,.045),
        ('filter_cause',i.caused_same_cash,.035),
        ('robust',i.diff_truth_cash,.042),
        ('bettor',r.own_same_cash-i.own_same_cash,.035),
        ('plan',m.live,1.8),
        ('changed',i.own_same_cash-h.own_same_cash,.10),
        ('lost',-h.own_same_cash,.045),
        ('protected',h.diff_same_cash,.004),
        ('hurt',-a.own_same_cash,.10),
        ('rare_filter',g.diff_same_cash-h.diff_same_cash,.23),
        ('rare_cost',-g.own_same_cash,.48),
        ('switch',c.live-h.live,.09),
        ('teacher_cost',h.own_same_cash-c.own_same_cash,.10),
        ('borrow',f.live-h.live,.25),
        ('taught',f.own_same_cash-h.own_same_cash,.06),
        ('split',f.own_same_cash-v.own_same_cash,.035),
        ('child_review',f.approval,.010)
    ])


def run_test(source,dest,stage):
    if stage=='all':
        handle(KEYS[0],len(KEYS),source,{a:ALL0[a] for a in ('joint','heir','flex')})
    if stage=='grade':
        d=pd.read_csv(Path(dest)/'samples.csv')
    else:
        d=plan(source,KEYS,dest,6,16)
    results=score(d)
    save(results,Path(dest)/'pair_tests.csv')
    q=['key','arm','office','live','approval','paid','empty',
       'own_same_cash','diff_same_cash','diff_truth_cash','caused_same_cash']
    save(d[q],Path(dest)/'pair_units.csv')
    print(results.round(4).to_string(index=False))


ALL0={**BASE,**CHALLENGE}
if __name__=='__main__':
    run_test(sys.argv[1],sys.argv[2],sys.argv[3] if len(sys.argv)>3 else 'all')
