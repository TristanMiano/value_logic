"""What is it worth to reopen one corroborated judgment on a known reviewer ring?"""
from functools import cache

import numpy as np

from bird_challenges import sample
from editing_a_gate import terminal


class FutureOpinions:
    def __init__(self, votes, truth, prior_weight, empirical):
        n = len(truth)
        self.votes = votes.astype(bool)
        self.truth = truth
        self.width = votes.shape[1]
        self.class_prob = (np.bincount(truth.astype(int), minlength=2)+1)/(n+2)
        self.pos = np.stack([(1+votes[truth==y].sum(axis=0))/(2+sum(truth==y)) for y in (0,1)])
        self.weight = prior_weight
        self.empirical = empirical

    @cache
    def masses(self, prefix):
        length = len(prefix)
        seen = np.array(prefix, dtype=bool)
        likelihood = np.where(seen,self.pos[:,:length],1-self.pos[:,:length]).prod(axis=1)
        model = self.weight*self.class_prob*likelihood
        if self.empirical:
            match = np.all(self.votes[:,:length] == seen,axis=1)
            model += np.bincount(self.truth[match].astype(int), minlength=2)
        return model

    def ruling(self, old, prefix, advisory):
        if not advisory or prefix[-1] == old:
            return prefix[-1]
        masses = self.masses(prefix)
        if masses[0] == masses[1]:
            return old
        return int(masses[1] > masses[0])

    @cache
    def extension(self, prefix, advisory):
        """Mass over each possible next-corroboration file, divided by prefix mass."""
        old = prefix[-1]
        if len(prefix) == self.width:
            return 0., 0.
        seen = prefix
        gain = reads = probability = 0.
        while len(seen) < self.width:
            final = [seen+(seen[-1],)]
            other = seen+(1-seen[-1],)
            if len(other) == self.width:
                final.append(other)
            for outcome in final:
                mass = self.masses(outcome)
                new = self.ruling(old,outcome,advisory)
                gain += mass[new]-mass[old]
                reads += mass.sum()*(len(outcome)-len(prefix))
                probability += mass.sum()
            seen = other
        assert np.isclose(probability, self.masses(prefix).sum(),rtol=1e-9,atol=1e-14)
        return gain/probability, reads/probability


def assess(training, target, votes, truth, weight, empirical, fee):
    pos = np.stack([(1+votes[training & (truth==y)].sum(axis=0))/(2+sum(training & (truth==y)))
                    for y in (0,1)])
    order = np.argsort(-(pos[1]+1-pos[0]),kind="stable")
    ordered = votes[:,order].astype(int)
    model = FutureOpinions(ordered[training],truth[training],weight,empirical)
    rows = {}
    for advisory in (False,True):
        # The unconditional comparator calibrates the same model on the other
        # fold's observable prefixes; no new-image labels are involved.
        training_value = []
        for v in ordered[training]:
            _,length = terminal(v,0)
            gain,reads = model.extension(tuple(v[:length]),advisory)
            training_value.append(gain-fee*reads)
        global_buy = np.mean(training_value)>0
        for v,t in zip(ordered[target],truth[target]):
            old,length = terminal(v,0)
            _,extended = terminal(v,1)
            before = tuple(v[:length])
            after = tuple(v[:extended])
            est,reads = model.extension(before,advisory)
            pick = model.ruling(old,after,advisory)
            delta = int(pick == t)-int(old == t)
            change = delta-fee*(extended-length)
            choices = {"never":False,"always":True,"unconditional":global_buy,
                       "conditional":est>fee*reads,"oracle":change>0}
            for name,permit in choices.items():
                selected = bool(permit and extended>length)
                answer = pick if selected else old
                cost = extended-length if selected else 0
                rows.setdefault((advisory,name),[]).append(
                    [selected,answer==t,cost,int(answer==t)-fee*cost,answer!=old])
    return rows


def main():
    votes,truth = sample()
    for weight,empirical in [(5,True),(20,True),(1,False)]:
        merged = {}
        for fold in (0,1):
            target = np.arange(len(truth))%2==fold
            results = assess(~target,target,votes,truth,weight,empirical,.01)
            for key,x in results.items():
                merged.setdefault(key,[]).extend(x)
        for key,x in merged.items():
            print("empirical, weight, advisory, policy, buy fraction, accuracy, extra reads, net, changes",
                  empirical,weight,*key,*np.mean(x,axis=0).round(6))


if __name__ == "__main__":
    main()
