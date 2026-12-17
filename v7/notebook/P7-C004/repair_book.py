"""Compare verified repairs within budgets and across independent players."""
from pathlib import Path
import sys
import numpy as np
from exceptions import (Book,closure,policy,trimmed,speed,KINDS,TEACHERS,
                        check_upper)
from summary import interval,table,contrasts

TAGS = ('win','discount','pace','choices','permuted')


def rate(book,adjusted):
    g = book.g
    t = closure(adjusted,g.black,g.mate)
    return ((t>0)&(t<=79)).mean(),(t>0).mean()


def substitute(start,reference,patched):
    return np.where(reference!=patched,patched,start)


def evaluate(book,policy_set,code):
    n,g = book.n,book.g
    policies = [policy(g.white,x) for x in policy_set]
    reports = []
    books = []
    for i,F in enumerate(policies):
        rng = np.random.default_rng([5500,code,i])
        forced,bags,seen = book.bounds(F)
        lower = forced+len(bags)
        err = np.flatnonzero(g.depth[F]+1!=g.parent)
        native,eventual = rate(book,F)
        info = dict(k=code,fit=i,world=book.kind,n=n,forced=forced,cycles=len(bags),
                    self_loop=(bags==1).sum(),two=(bags==2).sum(),lower=lower,
                    nonoptimal=len(err),raw=native,eventual=eventual)
        for rule in ('short','fan'):
            a,cost,order = book.correct(F,rule,[9307,code,i])
            assert np.isclose((cost==0).mean(),eventual)
            assert np.isclose(((cost==0)&(order<=79)).mean(),native)
            edited,clock = trimmed(book,F,a,cost,'desc')
            m = np.count_nonzero(edited!=F)
            assert lower<=m<=cost.max()
            info.update({rule+'_all':cost.max(),rule+'_keep':m,rule+'_max':clock.max(),
                         rule+'_79':(clock<=79).mean()})
            if rule=='short':
                final,t = speed(book,edited)
                changed = final!=F
                assert lower<=changed.sum()<=len(err)
                assert np.all(g.depth[final[changed]]+1==g.parent[changed])
                assert np.all(g.depth[F[changed]]+1!=g.parent[changed])
                assert rate(book,final)==(1.,1.)
                # Same number of corrections to truly non-shortest actions.
                random = F.copy()
                pick = rng.choice(err,changed.sum(),replace=False)
                random[pick] = book.opt[pick]
                assert np.sum(random!=F)==changed.sum()
                # Shortest first, even if not a member of the cycle packing.
                short = F.copy()
                pick = err[np.lexsort((rng.random(len(err)),g.parent[err]))[:changed.sum()]]
                short[pick] = book.opt[pick]
                depth,any_depth = rate(book,short)
                coin,any_coin = rate(book,random)
                info.update(final=changed.sum(),limits=t.max(),uniform=coin,uniform_any=any_coin,
                            shortest=depth,shortest_any=any_depth,
                            lower_hit=(changed&(seen!=0)).sum(),perfect=(changed.sum()==lower))
                books.append((F,final,changed))
        reports.append(info)
    for i,(F,final,changed) in enumerate(books):
        other,answer,pick = books[1-i]
        send = substitute(F,other,answer)
        sold,any_sold = rate(book,send)
        u = changed&pick
        v = changed|pick
        # Use recipient's own error count in the denominator of coverage.
        coverage = u.sum()/max(1,changed.sum())
        overlap = u.sum()/max(1,v.sum())
        info = reports[i]
        info.update(sold=sold,sold_any=any_sold,shared=coverage,jaccard=overlap,
                    match=(F==other).mean(),same_error=((F==other)&(g.depth[F]+1!=g.parent)).mean(),
                    other_nonoptimal=((g.depth[other]+1!=g.parent)&changed).sum()/max(1,changed.sum()),
                    sold_cost=np.count_nonzero(send!=F))
    return reports,books


def run(work,kind,ids):
    book = Book(work,kind)
    rows,other = [],[]
    g = book.g
    for k in ids:
        with np.load(work/'palace'/kind/f'{k}.npz') as f:
            value = f['original'][-1,0]
            play = f['play'][-1,0]
        j = TEACHERS.index('discount')
        player = value[:,j]
        records,books = evaluate(book,player,k)
        for i,r in enumerate(records):
            assert np.isclose(r['raw'],play[i,j,-1])
        rows.extend(records)
        for name in TAGS:
            for i in range(2):
                h = TEACHERS.index(name)
                F = policy(g.white,value[i,h])
                force,bags,_ = book.bounds(F)
                old = play[i,h,-1]
                src,finish,_ = books[1-i]
                brought = substitute(F,src,finish)
                after,anytime = rate(book,brought)
                other.append(dict(k=k,world=kind,fit=i,teacher=name,bad=force,cycles=len(bags),
                                  lower=(force+len(bags))/book.n,initial=old,transferred=after,
                                  anytime=anytime,cost=(brought!=F).sum()))
    return rows,other


def report(work,idx):
    import pandas as pd
    tests,across,patterns,units = [],[],[],[]
    for kind in KINDS:
        rows,other = run(work,kind,idx)
        a = pd.DataFrame(rows)
        b = pd.DataFrame(other)
        panel = a.groupby('k').mean(numeric_only=True)
        winner = b.loc[b.teacher=='win'].groupby('k').lower.mean().to_numpy()
        top = (panel.final/panel.n).to_numpy()
        for label,z,where,size in [('edits',top,'<',.015),('distinct',winner-top,'>',.025),
                                    ('fan',(panel.fan_keep/panel.n).to_numpy(),'<',.02),
                                    ('random',1-panel.uniform.to_numpy(),'>',.30),
                                    ('travel',1-panel.sold.to_numpy(),'>',.30)]:
            tests.append((kind+'_'+label,z,where,size))
        for tag, cell in b.groupby('teacher'):
            v = cell.groupby('k').mean(numeric_only=True)
            across.append(dict(ending=kind,teacher=tag,
                               **v.drop(columns='fit').rename(columns={'lower':'required'}).mean().to_dict(),
                               **interval((v.transferred-v.initial).to_numpy())))
        for item in panel.columns:
            if item!='fit':
                patterns.append(dict(ending=kind,measure=item,minimum=a[item].min(),
                                     maximum=a[item].max(),**interval(panel[item].to_numpy())))
        units.extend(rows)
    contrasts(work,'exceptions',tests,True)
    table(work,'book_effect',patterns)
    table(work,'book_other',across)
    table(work,'book_all',units)


if __name__=='__main__':
    work = Path(sys.argv[1])
    report(work,range(50,82))
