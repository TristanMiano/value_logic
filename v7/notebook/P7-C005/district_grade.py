"""Earnings and reciprocal succession, counting a school pair once."""
from district import *
from banks import inspect

COLUMNS=('copy','return_vote','at_least_one','reciprocal','negotiated','package',
         'inactive_bid','retain','both_retain','service_approves','material_possible',
         'benchmark_price','package_price','live_only','extra_packages','adverse_clause',
         'contested','option_price','large_clause','one_supports_clause','both_support_clause',
         'material_veto','weaker_clause_value','mutual_benefit','large_dissent',
         'positive_negotiated','expensive_clause','shortfall','net','mandate_loss',
         'dissent_loss','issue_net','copy_net','replace','worst_cost','term_alone',
         'replacement_bid','alter_closed','alter_live','change_only_inactive')


def data(work,n,ids=IDS):
    stats=[]
    for i in ids:
        with np.load(work/'district_final'/str(n)/f'{i}.npz') as f:
            assert tuple(f['rules'])==RULES and tuple(f['heads'])==HEADS
            stats.append(f['stats'])
    a=np.stack(stats)
    assert a.shape==(len(ids),len(RULES),len(TRIALS),2,len(COLUMNS))
    assert (a[...,4]>=a[...,3]).all()
    assert (a[...,5]>=a[...,13]).all()
    np.testing.assert_allclose(a[...,5],a[...,21]+a[...,23])
    np.testing.assert_allclose(a[...,5],a[...,13]+a[...,14])
    np.testing.assert_allclose(a[:,:,1,0,0],a[:,:,1,1,1])
    np.testing.assert_allclose(a[:,:,:,0,4],a[:,:,:,1,4])
    assert (a[...,33]>=a[...,35]).all()
    return a


def process(work,n,tests,out):
    a=data(work,n)
    for i in IDS:
        out['sample'].append(inspect(work,n,i))
    def more(label,x,cut=0.):
        tests.append((str(n)+'_'+label,x,'>',cut))
    def below(label,x,cut=0.):
        tests.append((str(n)+'_'+label,x,'<',cut))
    for k,key in enumerate(RULES):
        for j,fee in enumerate(TRIALS):
            z=a[:,k,j]
            out['offers'].append(dict(n=n,rule=key,fee=fee,**dict(zip(COLUMNS,z.mean((0,1))))))
            for i in (0,1):
                out['orientation'].append(dict(n=n,rule=key,fee=fee,side=i,
                    **{s:z[:,i,COLUMNS.index(s)].mean() for s in ('copy','retain','net','copy_net')}))
    avg=a[:,:,TRIALS.index(.0005)].mean(2)
    def get(key,rule='public_fixed'):
        return avg[:,RULES.index(rule),COLUMNS.index(key)]
    more('retain',get('retain'),.35)
    below('copy',get('copy'),.38)
    more('loss',get('retain')-get('copy'),.12)
    more('reciprocal',get('reciprocal'))
    more('common',get('negotiated')-get('reciprocal'),.025)
    more('second',get('retain')-get('negotiated'),.10)
    below('private',get('copy_net'),-.00015)
    more('adopt',get('package'),.40)
    more('extra',get('extra_packages'),.10)
    more('veto',get('contested'),.10)
    more('large',get('large_dissent'),.03)
    more('material',get('material_veto'),.10)
    s='public_split'
    more('repair',get('mandate_loss')-get('mandate_loss',s),.00008)
    more('reduction',get('reciprocal')-get('reciprocal',s),.04)
    more('replace',get('replace'),.08)
    more('insist',get('term_alone'),.025)
    more('stop',get('replace')-get('replace',s),.055)
    below('refrain',get('term_alone',s),.015)
    more('also',get('replace')-get('term_alone'))
    below('internal',get('replace','common'),.025)
    more('external',get('replace','public_tied'),.75)
    assert np.all(get('term_alone','public_tied')==0.)
    more('possible',get('material_possible'),.80)


def main(work):
    tests=[]
    out=defaultdict(list)
    for n in (8,12):
        process(work,n,tests,out)
    for tag,x in out.items():
        table(work,'district_'+tag,x)
    assert len(tests)==44
    grade(work,'district_tests',tests,IDS)


if __name__=='__main__':
    main(Path(sys.argv[1]))
