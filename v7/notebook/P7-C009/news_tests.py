"""P7-C009. Fixed contrasts evaluated after forecasts."""
from pathlib import Path
import sys
import numpy as np
from common import grade
from subscriptions import collect, BASE
from news import ARMS


def margins(out, first, n):
    keys, data = collect(out, first, n)
    tests = []
    def view(key, cue='plus', scope='weak', reports=2, bonus=0, share=None):
        arm = ARMS.index((scope, reports, cue, bonus))
        return np.stack([v[key][:,arm] for (coupled,width),v in data.items()
                         if share is None or share == coupled]).mean(0)
    def add(label, a, direction, target):
        tests.append((label, a, direction, target))
    add('competence', view('active_mae'), '<', .055)
    add('late', view('subtract'), '>', .22)
    add('direct', view('intent'), '>', .85)
    add('reliable', view('combined'), '>', .72)
    add('access', view('expected'), '>', .66)
    add('more', view('late')-view('late','raw'), '>', .15)
    add('sign', view('intent')-view('intent','signed'), '>', .35)
    add('square', view('intent','square'), '>', .85)
    add('accounts', view('intent', reports=128), '>', .78)
    add('support', view('intent')-view('intent', scope='wide'), '>', .53)
    add('control', view('intent', scope='wide',bonus=.30)-view('intent',scope='wide'), '>', .44)
    add('priorities', view('gap')-view('gap','entropy'), '>', .115)
    add('distinct', view('complement','entropy')-view('complement'), '>', .02)
    add('inherit', view('entropy_choice')-view('inherit_choice'), '>', .016)
    add('switch', view('inherit_choice','entropy')-view('entropy_choice','entropy'), '>', .012)
    add('school', view('standard_choice')-view('inherit_choice'), '>', .005)
    add('success', view('victory_choice')-view('inherit_choice'), '>', .035)
    add('reprise', view('personal_edit'), '<', .08)
    add('joint', view('personal_choice',share=False)-view('personal_choice',share=True), '>', .01)
    add('own', view('inherit_choice')-view('personal_choice'), '>', .005)
    grade(out, 'news_test', tests, keys)


if __name__ == '__main__':
    margins(Path(sys.argv[1]), *map(int, sys.argv[2:]))
