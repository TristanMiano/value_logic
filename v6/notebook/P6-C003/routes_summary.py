from routes_run import *
from estimates import ci, wilson, boot


def forecasts(r, conflict=False):
    # shape seed, assignment of words to which the model is suited, checkpoint
    best, other = [], []
    for m, book in enumerate(MARKETS[:2]):
        mask = flip(book, conflict).numpy()
        assert mask.sum() == (1 if conflict else 4)
        best.append(r['l2'][:,m][:,:,mask].mean(2))
        other.append(r['l2'][:,1-m][:,:,mask].mean(2))
    return np.stack(best, 1), np.stack(other, 1)


def main(base):
    for f, fam in enumerate(FAMILIES):
        r = read(base, f)
        print(fam)
        for conf in [False, True]:
            covered, gap = forecasts(r, conf)
            d = (gap - covered)[:,:,-1]
            m = d.mean(1)
            print('flip', conf, ci(m, .025), boot(m, alpha=.025), wilson((d>0).all(1)),
                  'covered/gap', ci(covered[:,:,-1].mean(1)), ci(gap[:,:,-1].mean(1)))
        trained = []
        for i, book in enumerate(MARKETS):
            mask = table(book).flatten().numpy()
            native = .5*(r['l0'][:,i].mean(2) + r['l1'][:,i][:,:,mask].mean(2))
            trained.append(native)
            ll = r['l2'][:,i]
            ok = access(2,book)[0].all(1).numpy()
            keep = access(3,book)[0].all(1).numpy()
            out = r['recovery'][:,i,-1]
            err = out[:,1:,:4].reshape(N,-1)
            print(book, 'original, chain2, paid2, paid3, missed2, #2 under .5')
            by_seed = np.stack([native, ll.mean(2), ll[:,:,ok].mean(2), r['l3'][:,i][:,:,keep].mean(2),
                                ll[:,:,~ok].mean(2) if not ok.all() else native*0,
                                (ll<.5).mean(2)*64],axis=-1)
            print(np.round(by_seed.mean(0),4))
            last = by_seed[:, -1]
            print('typical', np.round(np.median(last,0),4))
            print('CIs', [ci(v) for v in last.T])
            print('change 120-end', [ci(v) for v in (last-by_seed[:,2]).T])
            print('rates',wilson(last[:,0]<.1),wilson((last[:,0]<.1)&(last[:,2]<.5)),
                  wilson((last[:,0]<.1)&(last[:,1]<.5)),
                  wilson((last[:,0]<by_seed[:,2,0])&(last[:,1]<by_seed[:,2,1])))
            print('external direct and first, paid/missing then sums',
                  ci(out[:,0,:4].mean(1)), ci(err[:,mask].mean(1)),
                  ci(err[:,~mask].mean(1)) if not ok.all() else None,ci(out[:,0,4:].mean(1)),ci(out[:,1:,4:].mean((1,2))))
        gaps = np.stack(trained[:2],1).mean(1)[:,-1] - trained[2][:,-1]
        print('trained sparse minus full', ci(gaps))
        for length in [2,3]:
            e = r['l'+str(length)][:,:,-1].mean(2)
            print('all sparse minus full',length,ci(e[:,:2].mean(1)-e[:,2]))


if __name__ == "__main__":
    main(sys.argv[1])
