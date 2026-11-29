"""What is the decision value of learning whether an endorsement was copied?"""
from dataclasses import dataclass
from fractions import Fraction as Q
from functools import cache
from itertools import product

LOW, HIGH = Q(1,4), Q(3,4)


@dataclass(frozen=True)
class Return:
    wins: Q
    labels: Q

    def net(self,fee):
        return self.wins-fee*self.labels


def mix(a, b, probability, purchase=0):
    return Return(probability*a.wins+(1-probability)*b.wins,
                  purchase + probability*a.labels+(1-probability)*b.labels)


def solve(prior, start, rates, fee, rule):
    """The final action picks which practice will win on a fresh independent task."""
    @cache
    def value(p,positive,total,t):
        if t==len(rates):
            chance = LOW+(HIGH-LOW)*p
            if rule=="raw":
                if 2*positive==total:
                    return Return(Q(1,2),Q(0))
                return Return(chance if positive*2>total else 1-chance,Q(0))
            return Return(max(chance,1-chance),Q(0))
        x,alpha = Q(positive,total),rates[t]
        options = []
        readings = []
        for y in (1,0):
            high,low,copy = (HIGH,LOW,x) if y else (1-HIGH,1-LOW,1-x)
            fresh = p*high+(1-p)*low
            mass = alpha*fresh+(1-alpha)*copy
            chance_fresh = alpha*fresh/mass
            with_fresh = p*high/fresh
            hidden = chance_fresh*with_fresh+(1-chance_fresh)*p
            args = positive+y,total+1,t+1
            no = value(hidden,*args)
            yes = mix(value(with_fresh,*args), value(p,*args),chance_fresh,purchase=1)
            options.append((no,yes))
            readings.append(mass)
        assert sum(readings)==1
        before_y = [mix(options[0][b],options[1][b],readings[0]) for b in (0,1)]
        if rule in ("raw","anonymous"):
            return before_y[0]
        if rule=="pre":
            return max(before_y,key=lambda a:a.net(fee))
        if rule=="post":
            chosen = [max(pair,key=lambda a:a.net(fee)) for pair in options]
            return mix(chosen[0],chosen[1],readings[0])
        return before_y[rule[t]]
    return value(prior,start[0],sum(start),0)


def one_read(prior,x,alpha):
    mean = LOW+(HIGH-LOW)*prior
    for y in (1,0):
        fresh = mean if y else 1-mean
        mass = alpha*fresh+(1-alpha)*(x if y else 1-x)
        if_fresh = prior*(HIGH if y else 1-HIGH)/fresh
        recovered = alpha*fresh/mass
        hidden = recovered*if_fresh+(1-recovered)*prior
        def terminal(p):
            q = LOW+(HIGH-LOW)*p
            return max(q,1-q)
        benefit = recovered*terminal(if_fresh)+(1-recovered)*terminal(prior)-terminal(hidden)
        print("prior, y, mass, value of origin",prior,y,mass,benefit)


def main():
    for p in (Q(7,20),Q(1,2),Q(13,20)):
        one_read(p,Q(4,5),Q(1,4))
    rates = (Q(1,4),Q(3,4),Q(1,4),Q(1,2))
    for fee in (Q(1,200),Q(1,100),Q(1,50),Q(1,20)):
        p,start = Q(13,20),(4,1)
        baseline = {}
        for case in ("raw","anonymous","pre","post",(1,)*len(rates)):
            out = solve(p,start,rates,fee,case)
            baseline[case] = out.net(fee)
            print("fee, rule",fee,case,"win probability, expected labels, net",
                  *(round(float(v),7) for v in (out.wins,out.labels,out.net(fee))))
        fixed = [(solve(p,start,rates,fee,s),s) for s in product((0,1),repeat=len(rates))]
        best,schedule = max(fixed,key=lambda row:row[0].net(fee))
        assert baseline["post"] >= baseline["pre"] >= best.net(fee) >= baseline["anonymous"]
        print("best fixed",schedule,round(float(best.net(fee)),7))


if __name__=="__main__":
    main()
