"""Post-test: who pays for the exercise of the mandate?"""
import sys
from pathlib import Path
import numpy as np
from next_dose import (update, assignment, train, cards, gap, table, feedback, FEE,
                       COUNT, POP, PAY, torch)


def run(out,start,n):
    torch.backends.cuda.matmul.allow_tf32 = False
    torch.use_deterministic_algorithms(True)
    torch.set_num_threads(1)
    saved = []
    for lo in range(start,start+n,COUNT):
        keys = np.arange(lo,min(lo+COUNT,start+n))
        r,t,uniform = assignment(keys)
        params = train(keys,16)
        c = cards(len(keys))
        results = []
        for label in POP[:-1]:
            shock = feedback(np.zeros_like(t),t,r,label)
            p1 = update(params,c,0,shock[:,0])
            p2 = update(p1,c,1,shock[:,1])
            incumbent = gap(p1,c)[:,0].cpu().numpy()>FEE
            gross = gap(p2,c)[:,1].cpu().numpy()
            sign = 2.*incumbent-1
            results.append(np.stack([sign, gross, t.prod(1)],1))
        saved.append(np.stack(results,1))
    inputs = np.concatenate(saved)
    rows = []
    for j,name in enumerate(POP[:-1]):
        sign, gross, direction = inputs[:,j].T
        for charge in (0., FEE):
            edit = sign*(gross-charge) < -PAY
            against = sign*(gross-FEE+charge) < -PAY
            for kind in (0, 1, -1):
                take = direction==kind if kind else np.ones(len(direction),bool)
                row = dict(population=name,bill=charge,direction=kind,n=int(take.sum()),
                           edit=edit[take].mean(),change=(edit!=against)[take].mean(),
                           to_order=(edit&(sign<0))[take].mean(),to_decline=(edit&(sign>0))[take].mean(),
                           extra=(-.8*edit*sign)[take].mean())
                rows.append(row)
    table(out,'linked_bill',rows)


if __name__ == '__main__':
    run(Path(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]))
