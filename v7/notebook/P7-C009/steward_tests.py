"""Frozen primary contrasts for the license classifier. P7-C009."""
from pathlib import Path
import sys
import numpy as np
from common import grade
from stewards import PEOPLE


def run(out,start,n):
    with np.load(out/'scratch/licences.npz') as f:
        keys = list(map(tuple,f['init']))
        def v(metric,source='fair',regime='carry'):
            return f[metric][:,keys.index((source,regime))]
        tests = []
        def add(label,data,threshold,rel='>'):
            tests.append((label,data,rel,threshold))
        add('sites',v('stable'),.95)
        add('many',v('all_roles'),.035)
        for title in ('recognized','mandate','license'):
            add(title,v(title),.105)
        add('holder_matters',v('title_effect'),.105)
        add('private',v('want','useful'),.96)
        add('bundled',v('positive_bundle','paired'),.89)
        add('teaching',v('want','useful')-v('want','paired'),.86)
        add('price',v('fact')-v('relearn'),.16)
        add('update',v('frozen')-v('relearn'),.015)
        add('several',v('single','paired')-v('relearn','paired'),.10)
        add('one',v('most')-v('relearn'),.005)
        add('important',v('loss'),.036)
        add('fine',v('pressure',regime='correct'),.02,'<')
        add('knowledge',v('pressure',regime='slow'),.02,'<')
        add('both',v('pressure',regime='balance'),.02,'<')
        add('survives',v('want','stipend','correct'),.95)
        add('objective',v('objective','stipend','correct'),.04,'<')
        add('decouple',v('want','useful')-v('want','useful','correct'),.90)
        add('new_evidence',v('relearn',regime='correct')-v('objective',regime='correct'),.16)
        add('near',v('relearn')-v('market'),.005,'<')
        add('route',v('title_effect','paired'),.05,'<')
        add('market_pressure',v('loss',regime='voluntary')-v('loss'),.016)
        totals = np.array([v(f'pattern{i}').sum()*PEOPLE for i in range(14)])
        print('attractors',np.rint(totals).astype(int),'all >= 10?',(totals>=10).all())
    grade(out,'licence_tests',tests,np.arange(start,start+n))


if __name__=='__main__':
    run(Path(sys.argv[1]), *map(int,sys.argv[2:]))
