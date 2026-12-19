"""Give an unrestricted pointwise score every client's exact report.
Linear program for the smallest anonymous absolute-error risk on the grid.
"""
from pathlib import Path
from scipy.optimize import linprog
from scipy.sparse import csr_matrix, eye, hstack, vstack
from deputy_read import np, grid, CUT, edge_gains, cycles, A, B
from deputy import example_worlds
from support import table


def optimum(v):
    x=grid(6)
    i,j=np.triu_indices(len(x),k=1)
    d=x[i]-x[j]
    reports=d@v.T
    sep=np.eye(len(x))[i]-np.eye(len(x))[j]
    matrix=csr_matrix(np.repeat(sep,3,axis=0))
    row=reports.ravel()
    a=vstack([hstack((matrix,-eye(len(row)))),hstack((-matrix,-eye(len(row))))])
    goal=np.r_[np.zeros(len(x)),np.ones(len(row))]
    result=linprog(goal,A_ub=a,b_ub=np.r_[row,-row],
                   bounds=[(0.,0.)]+[(None,None)]*(len(goal)-1),method='highs')
    assert result.success
    prices=sep@result.x[:len(x)]
    lower=result.fun/len(row)
    assert abs(lower-abs(prices[:,None]-reports).mean())<1.e-7
    # Independent dual certificate. Every proposed value must pay this
    # error because a circulation annihilates all score differences.
    dual=(-result.ineqlin.marginals).reshape(2,-1)
    w=dual[1]-dual[0]
    assert abs(w).max()<=1.000001 and abs(w@matrix).max()<1.e-6
    assert abs((w@row)/len(row)-lower)<1.e-7
    unconstrained=abs(np.median(reports,axis=-1)[:,None]-reports).mean()
    assert lower>=unconstrained-1.e-7
    return lower,unconstrained,prices


def demo():
    from deputy import CASES
    for k,v in enumerate(example_worlds(1,815)[0]):
        lower,m,price=optimum(v)
        print(CASES[k],lower,m,lower-m)


if __name__=='__main__':
    demo()
