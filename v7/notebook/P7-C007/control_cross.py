"""Prospective across-task reversals and independent rediscovery."""
from pathlib import Path
import sys
import numpy as np
from support import grade


def assess(src):
    with np.load(src/'scratch'/'owners.npz') as f, np.load(src/'scratch'/'owners_pairs.npz') as g:
        log,agreements=({k:q[k] for k in q.files} for q in (f,g))
    jobs = []
    ids = np.arange(600,680)
    for n in (10,22):
        def get(case,key,at=480):
            bank=log if key in log else agreements
            use=(bank['size']==n)&(bank['at']==at)&(bank['task']==case)
            assert np.array_equal(bank['seed'][use],ids)
            return bank[key][use].astype(float)
        def more(tag,y,a):
            jobs.append((f'{n}_{tag}',y,'>',a))
        def less(tag,y,a):
            jobs.append((f'{n}_{tag}',y,'<',a))

        # Who varies when the other doesn't?
        more('standard',get('pupil','prior_x'),.50)
        more('compass',get('leader','prior_y'),.425)
        more('privilege',get('pupil','prior_x')-get('leader','prior_x'),.10)
        more('replace',get('leader','prior_y')-get('pupil','prior_y'),.16)
        more('coupled',get('pupil','gain')-get('pupil','before'),.08)
        more('coupled2',get('leader','gain')-get('leader','before'),.08)
        less('adverse',get('adverse','prior_y'),-.415)
        less('switched',get('switched','prior_x'),-.49)
        # After a physical exchange of control, or a reversal of direction.
        more('tie',get('pupil','standard4')-get('pupil','back4'),.36)
        more('tie2',get('leader','holder4')-get('leader','low4'),.36)
        more('barrier',get('pupil','deficit'),.08)
        more('barrier2',get('leader','loss'),.08)
        more('open',get('rich','back4')-get('pupil','back4'),.25)
        more('open2',get('rich','low4')-get('leader','low4'),.25)
        more('independent',get('rich','thin')-get('single','thin'),.30)
        more('independent2',get('rich','thin')-get('only','thin'),.30)
        more('free',get('rich','gain')-get('both','gain'),0.)
        # After deletion of adults and learned or strategic lessons.
        more('rotate',get('rotate','original'),.84)
        more('find',get('orphan','original'),.79)
        more('find2',get('local','hire'),.78)
        more('learn',get('orphan','original')-get('orphan','original',0),.12)
        more('learn2',get('local','hire')-get('local','hire',0),.11)
        more('natural',get('orphan','original')-get('jumbled','original'),.25)
        more('strategic',get('orphan','unscaled'),.48)
        more('pleasure',get('local','unscaled'),.37)
        more('cue',get('orphan','original')-get('orphan','hire'),.15)
        more('actual',get('orphan','gain')-get('jumbled','gain'),.30)
        more('whole',get('orphan','gain')-get('pupil','gain'),-.09)
        less('exchange',get('move','original'),.2)
        less('opposite',get('undo','hire'),.2)
        more('cosine',get('orphan','cos'),.88)
        more('shared',get('orphan_rival','reset'),.88)
    grade(src,'cross',jobs,ids)


if __name__=='__main__':
    assess(Path(sys.argv[1]))
