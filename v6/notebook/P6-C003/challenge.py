"""Check the dichotomy on all attainable finite scores, no floating-point pricing."""
def force(b,u,l):
    # b=+/-100 stands here for certainty, never used for a finite history.
    d=max(l-7,0)
    if l<=24:
        a=1 if b+u>0 else -1
        c=1 if b-u>0 else -1
        if a==c:
            return a if a*(b+u)-d>=8 else 0
        return 2*a if a*u+abs(b)-d>=8 else 0
    for s in [1,-1]:
        if s*b-abs(u)-d>=8:
            return s
    for s in [1,-1]:
        if s*u+abs(b)-d>=8:
            return 2*s
    return 0


def test():
    total=0
    for l in range(32):
        for b in range(-l,l+1):
            for u in range(-l,l+1):
                if abs(b)+abs(u)<=l:
                    assert force(b,u,l)==0
                    total+=1
            for s in [-1,1]:
                assert force(b,32*s,l)==2*s
                assert force(100*s,b,l)==s
                total+=2
        if l>=8:
            # Any allowed challenge: trading away part of the original b
            # or spending tokens on the opposing terms has the same bound.
            for r in range(l-7):
                for t in range(r+1):
                    assert l-t-(r-t)>=8
    print('score classes within horizons',total)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Run with assertions on")
    test()

def price_sensitivity():
    """Direct enumeration of all reachable score triples for the hard pair."""
    from decimal import Decimal as D,localcontext
    from functools import lru_cache
    @lru_cache(None)
    def p(twice):
        return 1/(1+D(2)**(-D(twice)/2))

    @lru_cache(None)
    def best(b,u,yes):
        # Two customers at all 16 cards, before any sign transformation.
        a=p(2*b)
        value=D(0)
        for side in (-1,1):
            for j in range(-15,16,2):
                price=p(j-2*side*u)
                take=max(D(0),price-a,price-int(yes))
                pass_up=max(D(0),a-price,int(yes)-price)
                value=max(value,min(take,pass_up))
        return value

    with localcontext() as ctx:
        ctx.prec=40
        cost0=p(15)-p(14)
        cost1=p(3)-p(0)
        for l in range(7,32):
            live={(l,0,True)}
            for depth in range(l+6):
                value=max(best(*v) for v in live)
                target=best(l-depth,0,True)
                assert abs(value-target)<D('1e-35')
                if depth in [l-8,l-7,l] or depth>=l+3:
                    simple={l-8:D(0),l-7:cost0,l:cost1}.get(depth,1-p(1))
                    assert abs(value-simple)<D('1e-35')
                live=live.union(*(small(b,u,y) for b,u,y in live))
        print('sharp price tolerances',cost0,cost1,cost1/cost0)


def small(b,u,y):
    return ((b-1,u,y),(b+1,u,y),(b,u-1,y),(b,u+1,y),(-b,u,not y),(b,-u,y))


if __name__=='__main__':
    price_sensitivity()
