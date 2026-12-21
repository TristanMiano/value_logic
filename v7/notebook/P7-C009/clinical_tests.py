"""C009 paired prospective checks. Run after clinic.py. See clinic_plan.md."""
import sys
from pathlib import Path
import numpy as np
from common import grade, table, stamp
from settle import run, loss
from clinic import PREDICTORS, ROLES, MEASURES, draw


def restoration(seeds, personal, chart, scores, fee=.08):
    # Default is now the reflected policy. At the price, restore the
    # original if doing so gives more than fee. Each menu is an independent fork.
    switch = scores[..., :5] > fee
    values = personal[:, None, :, None, 0]*np.where(switch, 1., -1.)
    request = values > 0
    delivery = .5+(request-.5)*np.array([.8, 0., -.8, .8, -.8])
    selected = np.where(switch, chart[:, None, :, :5, 0, 0], chart[:, None, :, :5, 1, 0])
    assert np.allclose(selected, delivery)
    recovery = np.where(switch, chart[:, None, :, :5, 0, 1], chart[:, None, :, :5, 1, 1])
    u = np.stack([draw(s, 200).random((2, *request.shape[1:])) for s in seeds])
    sealed = u[:, 0] < delivery
    win = u[:, 1] < recovery
    baseline = chart[:, None, :, :5, 1]
    return dict(restored=switch, request=request, obtained=sealed, recovered=win,
                extra=delivery-baseline[..., 0], net=recovery-baseline[..., 1]-fee*switch)


def examine(out):
    seeds, pred, cal, reports, chart, direct, settings, w, actual, perfect, proxy, metrics, info = run(out)
    n = len(seeds)
    restore = restoration(seeds, direct, chart, actual)
    stamp(out, 'restored', seeds=seeds, **restore)
    calerr = abs(reports[:, 0, :, :, :2]-chart[:, 0, :, :, :2])
    # A private side bet backed only by the event. Optimal insured cash
    # price is the factual estimate, not the fitted clinician's valuation.
    # Integrating over random uniform cash prices in [0,1] gives calibration
    # error directly. Compute one realized bet on each feature per deployment.
    fair = np.stack([draw(s, 203).random((10, 2, 2)) for s in seeds])
    bet = reports[:, 0, :, :, :2] > fair
    ideal = chart[:, 0, :, :, :2] > fair
    a, b = actual[:, :, 0], perfect[:, :, 0]
    e = loss(pred, actual[..., None, :]).mean(-1)
    emp = e[:, :, 0]
    test = []
    def q(name, arr, op, target, exact=False):
        test.append((name, arr.reshape(n, -1).mean(-1), op, target, exact))
    q('evidence', calerr, '<', .006)
    q('acquire', direct[:, 0, 0], '>', .27)
    q('change', metrics['replaced'][:, 0, 0, 2], '>', .80, True)
    q('gain', metrics['more_seals'][:, 0, 0, 2], '>', .62)
    q('hurt', metrics['net'][:, 0, 0, 4], '<', -.15)
    q('retention', restore['restored'][:, 1, 0, 2], '>', .25, True)
    q('direction', a[:, 1, 2]-a[:, 0, 2], '>', .27)
    q('useless', a[:, 1, 1]-a[:, 0, 1], '>', .055)
    q('three', (a[:, 1, [5, 6, 7]] > .015).all(1), '>', .43, True)
    q('same_info', loss(a, b), '<', .009)
    q('individual', emp[..., 2], '<', .035)
    q('current', emp[..., 1]-emp[..., 2], '>', .055)
    q('calibration', emp[..., 3]-emp[..., 2], '>', .009)
    q('against_pure', emp[..., 7]-emp[..., 2], '>', .004)
    q('positive_control', e[:, :, 1, 7]-e[:, :, 1, 2], '>', .023)
    q('missing_direct', e[:, :, 2:, 2]-e[:, :, 2:, 6], '>', .045)
    r = info['reject']
    q('reject_true', r[:, :, 0], '<', .38)
    q('detect_seal', r[:, :, 1], '>', .62)
    q('detect_rights', r[:, :, 2:], '>', .96)
    grade(out, 'clinic_tests', test, seeds)
    summaries = []
    for j, m in enumerate(MEASURES):
        pair = pred[:, j, 0, :, :5]
        obs = a[:, j, :5]
        for t, model in enumerate(PREDICTORS):
            z = pair[:, t]
            yes, predicted = obs < -.08, z < -.08
            purchase = restore['restored'][:, j, 0]
            timely = z > .08
            summaries.append(dict(registry=m, model=model, prevalence=yes.mean(),
                predicted=predicted.mean(), missed=(~predicted & yes).mean(),
                wrong=(predicted & ~yes).mean(), restore=purchase.mean(), offer=timely.mean(),
                miss_restore=(~timely & purchase).mean(), wrong_restore=(timely & ~purchase).mean(),
                extra_reverse=restore['extra'][:, j, 0, 2].mean(),
                restored_net=restore['net'][:, j, 0, 2].mean()))
    table(out, 'clinic_paid', summaries)
    audit = [dict(event=k, mae=calerr[..., i].mean(), bet=(bet[..., i] != ideal[..., i]).mean(),
                  acquired=(direct[:, 0, 0] > .08).mean(), new_knowledge=loss(a,b).mean(),
                  triple=(a[:, 1, [5, 6, 7]] > .015).all(1).mean(),
                  triple_exact=(b[:, 1, [5, 6, 7]] > .015).all(1).mean())
             for i,k in enumerate(('seal', 'recovery'))]
    table(out, 'clinic_bets', audit)


if __name__ == '__main__':
    examine(Path(sys.argv[1]))
