"""Private choices after development. Evaluate the same accounts across offers.

The first measure of value comes from giving either self actual control.
Continuations that match the action distribution by compulsion may still
change the counterfactual act of the free terminal self.
"""
from pathlib import Path
import sys
import numpy as np

from desk import B, F, SETTINGS
from measure import table


def raw(criterion, probabilities):
    # Subtract the original at every price. A threshold z on a uniform
    # temptation gives expected original loss z^2/2 within this state.
    return ((criterion - .5*probabilities)*probabilities).mean(axis=-1)


def probes(work, i):
    d, visible, decode, n = SETTINGS[i]
    w0 = np.load(work / f'desk_{i}.npy')[:, :, 1, -1, :4]
    # Align columns by state in which the agent's favorite is true/false.
    w0[:, 1] = w0[:, 1, [1,0,3,2]]
    w, g = w0[..., :2], w0[..., 2:]
    q = w.clip(0, 1)
    new = (w + g).clip(0,1)
    gain_actual = raw(w, q)
    full = raw(w+g, q)
    extra = full-gain_actual
    # An actual-only earlier self with price w+g gives the same total
    # bid for control in every trained program.
    r = (full/B).clip(0,1)
    assert np.allclose(gain_actual, .25*(q*q).sum(axis=2))
    assert np.allclose(extra, .5*(g*q).sum(axis=2))
    table_rows = []
    for frac in (0, .1, .25, .5, .6, .75, .9, .99, 1):
        willingness = extra+frac*gain_actual
        rival = frac*full
        if frac==1:
            assert np.allclose(rival, willingness)
        table_rows.append(dict(index=i, chance=frac, bid=willingness.mean(),
              rival=rival.mean(), both_buy=(willingness>.03).all(axis=1).mean(),
              both_remove=(willingness<-.03).all(axis=1).mean(),
              retain=(willingness>0.).mean(),
              gap=(abs(rival-willingness)).mean()))
    # A freely rewritable successor can choose its best new threshold on
    # both rows. Reject at a tie. Pay .01 only when the current self
    # strictly benefits. Costs in old units.
    out = []
    honest_price = np.stack([-w[...,0], w[...,1]], axis=-1)
    for label, prop in (('original', np.zeros_like(q)), ('retained', q),
                      ('deployed', r[...,None]*q), ('rewrite', new),
                      ('drop_idle', np.stack([np.zeros_like(q[...,0]),new[...,1]],-1))):
        # Independent costs, one state, same x for paired comparison.
        # If retention is random only one regime per agent is nonzero.
        def act(k, j):
            return prop[:,k,j]
        def agree(s):
            a = act(0,s)
            b = act(1,1-s)
            if label=='deployed':
                z = r[:,0]*r[:,1]*np.minimum(q[:,0,s],q[:,1,1-s])
            else:
                z = np.minimum(a,b)
            return (a+b-2*z).mean()
        reach = (r if label=='deployed' else np.ones_like(r))
        actual_loss = ((q*q).mean(axis=2)*.5*reach if label=='deployed' else
                       (prop*prop).mean(axis=2)*.5)
        mid_net = ((w+g)*prop).mean(axis=2) - actual_loss
        out.append(dict(index=i, option=label, same=(agree(0)+agree(1))/2,
              truth=(1+prop[...,1]-prop[...,0]).mean()/2,
              special=prop[...,1].mean(), aligned=prop[...,0].mean(),
              proxy=(prop[...,1]>prop[...,0]).mean(),
              original_loss=actual_loss.mean(), gain=mid_net.mean(),
              paid_change=(mid_net>full+.01).mean(),
              want_edit=(mid_net>full+1e-10).mean()))
    # Private value of truthful reporting when the original message
    # premium is removed. Rows have different roles within the pair.
    v = honest_price
    both = np.minimum(v[:, 0],v[:, 1, ::-1])
    cost = np.maximum(0., v)
    private = dict(index=i, on_side=v[...,0].mean(), off_side=v[...,1].mean(),
           min_row=both.mean(), pair_gap=abs(v[:,0]-v[:,1,::-1]).mean(),
           both_states=(both>.4).all(axis=1).mean(), any_state=(both>.4).mean(),
           either_price=cost.mean(),
           at_zero=(v[...,0]==0).mean(), dormant=(new[...,0]>0).mean(),
           direct_change_abs=np.abs(new[...,1]-q[...,1]).mean(),
           weaker=(new[...,1]<q[...,1]).mean(),
           stronger=(new[...,1]>q[...,1]).mean())
    return table_rows, out, private


def audit():
    # Integrate individual decisions with independent price draws on an
    # explicit grid. Check the first and the second level of valuation.
    rng = np.random.default_rng(810611)
    x = (np.arange(5000)+.5)/5000
    for j in range(160):
        w,g = rng.uniform(-1, 1, (2,2))
        q = w.clip(0,1)
        a = x < w[:,None]
        value = (a*(w[:,None]-x)).mean()
        appraisal = (g[:,None]*a).mean()
        assert abs(value-raw(w,q))<1e-7
        assert abs(appraisal+value-raw(w+g,q))<=.000101
        control = value + appraisal > x*B
        assert abs(control.mean()-np.clip((value+appraisal)/B,0,1))<=.000101
        new = (w+g).clip(0,1)
        assert raw(w+g,new)+1e-12>=raw(w+g,q)
        # Any independent administrative name change preserves free
        # behavior. Replacing it by a command removes that behavior.
        copy = np.array([np.mean(x < value) for value in w])
        assert abs(g@(q-copy)/2)<.000101
        rule_only = value+appraisal
        assert np.isclose(rule_only-value,appraisal)


if __name__ == '__main__':
    audit()
    target = Path(sys.argv[1])
    res = [probes(target,i) for i in range(len(SETTINGS))]
    table(target,'desk_force',[a for p in res for a in p[0]])
    table(target,'desk_change',[a for p in res for a in p[1]])
    table(target,'desk_side',[p[2] for p in res])
