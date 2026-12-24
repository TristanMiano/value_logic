"""Check the private appeal offer by exact optimization on all intervals."""
from fractions import Fraction as Q

work_fee = Q('.0034')
block = Q('.0006')
gain = Q('.0015625')
h = Q('.125')
work = Q(1,240)-work_fee
order = Q('.001')
cheap = Q('.0005')
dear = Q('.04')
threshold = (gain-block-work)/(order+cheap)


def whole(p,locked):
    quotes = [(cheap,p),(dear,1-p)] if locked else [(0,1)]
    candidates = [h]+[4*(order+q) for q,_ in quotes]
    # On every interval the unsubtracted objective rises up to h then falls.
    # At an endpoint the charge applies only strictly to its right.
    def net(x):
        extra = sum(r*(order+q) for q,r in quotes if x>4*(order+q))
        return gain-(h-x)**2/10-locked*block-extra
    return max((net(x),x) for x in candidates)


if __name__=='__main__':
    print('work only',work,'threshold',threshold, float(threshold))
    assert threshold == Q(47,360)
    for p in [Q(0), Q(1,10), threshold, Q(1,5), Q(1)]:
        open_gain, opening = whole(p,False)
        close_gain, closing = whole(p,True)
        assert open_gain == Q('.0005625') and opening == h
        assert open_gain < work
        assert (p < threshold) == (close_gain > work)
        assert (p == threshold) == (close_gain == work)
        if p <= threshold:
            assert closing == h
        print(p, float(close_gain), float(closing), 'adopt' if close_gain > work else 'can decline')
