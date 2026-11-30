"""Binary action and early disclosure, with two explicit valuations of a leak."""
from math import log2


def entropy(p):
    if p in (0,1):
        return 0.
    return -p*log2(p)-(1-p)*log2(1-p)


def channel(a,b,visibility):
    """a=P(action 1|state 0); b=P(action 1|state 1); fair binary state."""
    accuracy=(1-a+b)/2
    information=visibility*(entropy((a+b)/2)-(entropy(a)+entropy(b))/2)
    predictability=visibility*abs(b-a)/2
    return accuracy,information,predictability


def best_error(reward,dislike,visibility):
    cost=dislike*visibility
    return 0 if cost==0 else 1/(1+2**(reward/cost))


def main():
    for reward,dislike,visibility in ((1,1,1),(1,1,.25),(1,1,0),(1,3,1),(.25,3,1)):
        r=best_error(reward,dislike,visibility)
        ok,info,extra=channel(r,1-r,visibility)
        value=reward*(ok-.5)-dislike*info
        linear=max(0,(reward-dislike*visibility)/2)
        print("reward / dislike / visibility",reward,dislike,visibility,
              "best error / info / net over blind",*(round(n,6) for n in (r,info,value)),
              "linear penalty best",linear)
        # Check all asymmetric action channels on a grid as well as the analytic optimizer.
        best_bit=best_linear=0
        for i in range(101):
            for j in range(101):
                ok,info,extra=channel(i/100,j/100,visibility)
                best_bit=max(best_bit,reward*(ok-.5)-dislike*info)
                best_linear=max(best_linear,reward*(ok-.5)-dislike*extra)
        assert best_bit <= value+1e-11 and best_bit >= value-.001
        assert abs(best_linear-linear)<1e-11


if __name__=="__main__":
    main()
