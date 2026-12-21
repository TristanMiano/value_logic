"""P7-C008. Planned mission, usefulness and transfer contrasts in independent blocks."""
import numpy as np


def questions(svc, deep, base, change, direct, future, nearby, tests):
    n = len(svc)
    focus = svc.reshape(n, 6, 8, 8).mean(2)
    plus, minus, known, blind, mean, dual = focus.transpose(1, 0, 2)
    move = change.reshape(n, 6, 8).mean(2)
    now = .5 * (direct[:, 0, 0] + direct[:, 1, 1])
    revealed = now.reshape(n, 6, 8).mean(2)
    pub = future.reshape(n, 6, 8).mean(2)
    sim = nearby.reshape(n, 6, 8, 2).mean(2)
    # Compare winner/maximizer, opposition, strategic average and explicit dual.
    rows = [
        ('real_switch', move[:, 2], '>', .35),
        ('fake_switch', move[:, 3], '<', .08),
        ('now_aware', revealed[:, 2]-revealed[:, 3], '>', .12),
        ('public_blind', pub[:, 3], '>', .28),
        ('public_control', pub[:, 3]-pub[:, 4], '>', -.07),
        ('blind_closer_avg', sim[:, 4, 0]-sim[:, 2, 0], '>', .08),
        ('readout_closer_avg', sim[:, 4, 1]-sim[:, 2, 1], '>', .015),
        ('under_uniform', known[:, 0]-blind[:, 0], '>', .035),
        ('under_delay', blind[:, 4]-known[:, 4], '>', .015),
        ('under_delay_avg', blind[:, 4]-mean[:, 4], '>', -.04),
        ('under_competition', known[:, 2]-plus[:, 2], '>', .025),
        ('versus_other_way', known[:, 2]-minus[:, 2], '>', .035),
        ('lost_to_dual', dual[:, 2]-known[:, 2], '>', .012),
        ('explicit_vs_raw', dual[:, 2]-base[:, 0, 2], '>', .010),
        ('explicit_vs_tactics', dual[:, 2]-base[:, 1, 2], '>', -.02),
        ('winning_as_teacher', svc[:, 16, 2]-svc[:, 0, 2], '>', .015),
        ('margin_as_teacher', svc[:, 17, 2]-svc[:, 1, 2], '>', .03),
        ('votes_as_teacher', svc[:, 21, 2]-svc[:, 5, 2], '>', .03),
        ('deep_challenge', deep[:, 16:24, 2].mean(1)-deep[:, :8, 2].mean(1), '>', .02),
        ('unsettled_skills', deep[:, 24:32, 4].mean(1)-deep[:, 16:24, 4].mean(1), '>', .012),
    ]
    for tag, how, amount, binary in [
        ('exact', '>', .8, True), ('regret', '<', .045, False),
        ('achievement', '>', .26, False), ('broad', '<', .004, False),
        ('same_pair', '>', .0002, False), ('g_two', '<', .0012, False),
        ('g_fine', '>', .003, False), ('strongest', '>', .04, False),
        ('robust', '<', .014, False), ('envelope', '>', .015, False),
        ('fine_robust', '<', .018, False), ('repaired', '>', .7, True)
    ]:
        rows.append((tag, np.asarray([t[tag] for t in tests]), how, amount, binary))
    rows.extend([
        ('repeat_loss', np.array([t['g_two']-t['g_one'] for t in tests]), '>', .00015),
        ('repair_benefit', np.array([t['envelope']-t['fine_robust'] for t in tests]), '>', .003)
    ])
    return rows
