"""Buy evidence about a source's sign convention or about the target interpreted through it."""
from functools import cache
from math import comb, log, tanh


def bias(k, s):
    return tanh(k*log(s/(1-s))/2)


def accuracy(k, j, sx, sj):
    return (1+bias(k,sx)*bias(j,sj))/2


def moves(k, s):
    advance = (1+(2*s-1)*bias(k,s))/2
    return ((advance, k+1), (1-advance, abs(k-1)))


def adaptive(n, sx, sj, fee, policy):
    @cache
    def value(k, j, left):
        stop = accuracy(k,j,sx,sj)
        if not left:
            return stop, 0.
        options = []
        myopic = []
        for idx, (level, rate) in enumerate(((k,sx),(j,sj))):
            utility, work, immediate = -fee, 1., -fee
            for chance, step in moves(level, rate):
                state = (step,j) if idx == 0 else (k,step)
                future, expense = value(*state,left-1)
                utility += chance*future
                work += chance*expense
                immediate += chance*accuracy(*state,sx,sj)
            options.append((utility,work))
            myopic.append(immediate)
        if policy == "weaker":
            idx = int(bias(k,sx) > bias(j,sj)+1e-12)
            # This heuristic commits to using the full budget.
            return options[idx]
        if policy == "one step":
            idx = max(range(2),key=lambda i:myopic[i])
            return options[idx] if myopic[idx] > stop+1e-12 else (stop,0.)
        if policy != "optimal":
            raise ValueError(policy)
        return max([(stop,0.), *options],key=lambda pair:(round(pair[0],14),-pair[1]))
    ans = value(0,0,n)
    value.cache_clear()
    return ans


@cache
def mean_bias(n,s):
    correct = sum(comb(n,i)*s**i*(1-s)**(n-i)*(1 if 2*i>n else .5)
                  for i in range((n+1)//2,n+1))
    return 2*correct-1


def fixed(n, sx, sj, fee):
    plans = [((1+mean_bias(k,sx)*mean_bias(j,sj))/2-fee*(k+j),k,j)
             for k in range(n+1) for j in range(n+1-k)]
    return max(plans,key=lambda row:(round(row[0],14),-row[1]-row[2]))


def main():
    for sx,sj in ((.75,.75),(.75,.65)):
        for fee in (0.,.02):
            for n in (8,16,32):
                static = fixed(n,sx,sj,fee)
                result = [adaptive(n,sx,sj,fee,kind) for kind in ("optimal","weaker","one step")]
                assert result[0][0] >= max(static[0],result[1][0],result[2][0])-1e-11
                print(sx,sj,fee,n,"fixed net/alloc",static,
                      "optimal, less certain, one-step (net, work)",
                      [(round(u,8),round(w,5)) for u,w in result])
    for k in range(8):
        for s in (.65,.75,.9):
            assert abs(sum(p*bias(j,s) for p,j in moves(k,s))-max(bias(k,s),2*s-1))<1e-12


if __name__ == "__main__":
    main()
