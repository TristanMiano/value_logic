"""Test an inferred negative value of provisions, separating the signal and the cash flow."""
from prices import *
from shoal import search

FRESH=np.arange(1100,1292)


def judge_tests(df,rec):
    def case(frame,arm='plain'):
        v=frame[frame.arm==arm].set_index('key').sort_index()
        assert np.array_equal(v.index,FRESH)
        return v
    p=case(df)
    f=case(df,'initial')
    z=case(df,'plain_off')
    l=case(df,'plain_lock')
    e=case(df,'plain_equal')
    a=case(df,'plain_rand')
    v=case(rec)
    w=case(rec,'plain_off')
    return table([
        ('advantage',p.local,.025),
        ('underlying',p.local-z.local,.020),
        ('heritage',p.local-l.local,.020),
        ('place',p.building-.65*p.local,0.),
        ('down',p.down,.17),
        ('headroom',.002-(p.gross-p.local),0.),
        ('strong',p.protected-p.reverse,.003),
        ('salient',v.true_food-v.negative_food,.70),
        ('channel',v.true_food-v.mute_food,.075),
        ('label',v.role_food-v.demean_food,.20),
        ('tag',v.role_food-v.true_food,.01),
        ('direction',w.true_food-w.role_food,.015),
        ('cash_ill',f.protected25_accept,.34),
        ('resolves',f.protected25_accept-f.protected25_strict,.34),
        ('illusory',l.protected25_accept-l.protected25_strict,.42),
        ('chosen',p.protected25_strict,.22),
        ('pressure',p.protected25_strict-e.protected25_strict,.06),
        ('learned',p.protected25_authorized-p.protected25_drift,.004),
        ('net',p.protected25_burden,.014),
        ('upper',p.protected25_planner-p.protected25_authorized,.002),
        ('record',p.approved_gain-p.rejected_gain,.012),
        ('further',a.protected25_planner-a.protected25_authorized,.008),
        ('wrong',-l.protected25_authorized,.009),
        ('benefit_off',p.protected25_authorized-z.protected25_authorized,.015)
    ])


def work(source,dest,stage):
    s=Path(source)
    p=Path(dest)
    p.mkdir(exist_ok=True,parents=True)
    if stage=='all':
        search(FRESH,s,NOMINAL[1:])
    if stage=='grade':
        df=pd.read_csv(p/'price_units.csv')
        rec=pd.read_csv(p/'recode_units.csv')
    else:
        df=testing(s,p,NOMINAL,32)
        rec=counter_data(s,p,draws=48)
    result=judge_tests(df,rec)
    save(result,p/'thresholds.csv')
    save(df[['key','arm','local','protected','gross','reverse','down','building','protected25_accept',
           'protected25_strict','protected25_authorized','protected25_planner','protected25_burden',
           'protected25_drift','approved_gain','rejected_gain']],p/'compact_price.csv')
    save(rec[['key','arm']+[k+'_food' for k in CHANNEL]],p/'compact_recode.csv')
    print(result.round(5).to_string(index=False))


if __name__=='__main__':
    work(sys.argv[1],sys.argv[2],sys.argv[3] if len(sys.argv)>3 else 'all')
