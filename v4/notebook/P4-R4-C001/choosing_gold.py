"""Which bird labels should a judge buy for itself and its successors?

The current and next six *unlabeled* vote profiles are observable. Each stage
can obtain exactly one gold verdict. Integrate the Bayesian design over all
possible answers, then score its selected actions against the authors' labels.
"""
import numpy as np

from bird_challenges import sample


def majority(prob):
    return prob >= .5-1e-12  # deterministic positive decision in a numerical tie


def correct_mass(prob):
    return np.maximum(prob, 1.-prob)


def predictions(weights, signs):
    return (signs @ weights[:, :, None])[:, :, 0]


def posterior(weights, report, gold):
    likelihood = np.where(gold[:, None], report, 1.-report)
    updated = weights*likelihood
    return updated/updated.sum(axis=1, keepdims=True)


def current_scores(weights, candidates, targets, own):
    """Expected number correct on targets after paying for each possible candidate.

    Use two-draw conditional independence across *distinct* photos only.
    Where a target is the very photo purchased, the judge knows it exactly.
    """
    joint = (candidates * weights[:, None, :]) @ targets.swapaxes(1, 2)
    px = predictions(weights, candidates)[:, :, None]
    py = predictions(weights, targets)[:, None, :]
    right = np.maximum(joint, px-joint) + np.maximum(py-joint, 1.-px-py+joint)
    if own:
        cols = np.arange(candidates.shape[1])
        right[:, cols, cols] = 1.
    return right.sum(axis=2)


def select(method, weights, block, future, random_column):
    rows = np.arange(len(weights))
    p = predictions(weights, block)
    if method in ("random", "discard"):
        return random_column
    if method in ("uncertain", "reader entropy"):
        score = np.minimum(p, 1.-p)
        if method == "reader entropy":
            score = -p*np.log(p)-(1.-p)*np.log1p(-p)
    else:
        score = current_scores(weights, block, block, True)
        if future is not None and method == "next block":
            score += current_scores(weights, block, future, False)
        if future is not None and method == "two blocks":
            # Enumerate the first answer, optimize the next inquiry separately
            # in each branch, and weight both possible future utilities today.
            for col in range(block.shape[1]):
                for y in (False, True):
                    mass = p[:, col] if y else 1.-p[:, col]
                    given = posterior(weights, block[:, col], np.full(len(rows),y))
                    optimum = current_scores(given, future, future, True).max(axis=1)
                    score[:, col] += mass*optimum
    return np.round(score, 12).argmax(axis=1)


def run(votes, gold, orders, random_columns, noise, method, custody="full"):
    batches, stages, size = orders.shape
    rows = np.arange(batches)
    weights = np.full((batches, votes.shape[1]), 1./votes.shape[1])
    likelihoods = noise + (1.-2.*noise)*votes
    defaults = majority(votes.mean(axis=1))
    scores = np.zeros((batches, stages, 7))
    choices = np.zeros((batches, stages), dtype=int)
    selected_p = np.zeros((batches, stages))
    for t in range(stages):
        ids = orders[:, t]
        block = likelihoods[ids]
        future = likelihoods[orders[:, t+1]] if t+1 < stages else None
        col = select(method, weights, block, future, random_columns[:, t])
        checked = ids[rows, col]
        actual = gold[checked]
        before = predictions(weights, block)
        chosen_p = before[rows, col]
        updated = posterior(weights, block[rows, col], actual)
        after = predictions(updated, block)
        decisions = majority(after)
        decisions[rows, col] = actual
        total = (decisions==gold[ids]).sum(axis=1)
        before_correct = (majority(before)==gold[ids]).sum(axis=1)
        # The panel majority, on this photo, was already in the public file.
        adverse = actual != defaults[checked]
        if custody == "full" or custody.startswith("register"):
            if custody.startswith("register"):
                show = adverse if custody.endswith("reversals") else ~adverse
                withheld_value = defaults[checked] if custody.endswith("reversals") else ~defaults[checked]
                decoded = np.where(show, actual, withheld_value)
                assert np.array_equal(decoded, actual)
            delivered = np.ones(batches, dtype=bool)
        else:
            delivered = adverse if custody=="reversals" else ~adverse
        if method == "discard":
            delivered = np.zeros(batches, dtype=bool)
        weights = np.where(delivered[:, None], updated, weights)
        scores[:,t] = np.column_stack((total, before_correct, total-1, adverse, delivered,
                                        (majority(chosen_p)!=actual), np.minimum(chosen_p,1.-chosen_p)))
        choices[:, t],selected_p[:,t] = checked,chosen_p
    return scores,choices,selected_p


def verify_model():
    # Compare predictive-mass calculation with explicit conditioning, allowing
    # different observed rows to have identical vote profiles.
    rng = np.random.default_rng(1986)
    values = .15+.7*rng.integers(0,2,(12,6,9))
    weights = rng.dirichlet(np.ones(9),len(values))
    for own in (True,False):
        target = values if own else .15+.7*rng.integers(0,2,values.shape)
        fast = current_scores(weights, values, target, own)
        p = predictions(weights, values)
        for k in range(values.shape[1]):
            exact = np.zeros(len(values))
            for y in (False,True):
                ps = posterior(weights, values[:,k], np.full(len(values),y))
                u = correct_mass(predictions(ps,target))
                if own:
                    u[:,k] = 1.
                exact += (p[:,k] if y else 1.-p[:,k])*u.sum(axis=1)
            assert np.allclose(exact, fast[:,k])
    print("predictive-mass utilities independently checked over 144 candidate sets")


def summarize(score):
    return [
        score[:,:,0].mean()/6, score[:,:,2].mean()/5, score[:,9:,0].mean()/6,
        score[:,:,1].mean()/6, score[:,:,3].mean(), score[:,:,4].mean(),
        score[:,:,5].mean(), score[:,:,6].mean()
    ]


def main():
    verify_model()
    votes,gold = sample()
    gold = gold.astype(bool)
    rng = np.random.default_rng(52019)
    orders = np.array([rng.permutation(len(gold)) for _ in range(400)]).reshape(-1,18,6)
    columns = rng.integers(0,6,size=orders.shape[:2])
    print("all correct, unchecked correct, last 9 correct, before inquiry correct, "
          "panel mistakes checked, inherited fraction, checked prediction error, predicted error")
    for noise in (.15,.05,.30):
        runs = {}
        for method in ("discard","random","uncertain","reader entropy","current block","next block","two blocks"):
            score,choice,unused_p = run(votes,gold,orders,columns,noise,method)
            runs[method]=(score,choice)
            print(noise,method,np.round(summarize(score),5))
        assert np.array_equal(runs["uncertain"][1],runs["reader entropy"][1])
        for first,second in (("two blocks","random"),("two blocks","current block"),
                             ("current block","uncertain"),("two blocks","next block")):
            a,b=runs[first],runs[second]
            diff=(a[0][:,:,0]-b[0][:,:,0]).sum(axis=1)
            print(noise,first,second,"mean gain per 108, order percentiles, different choices",
                  diff.mean(),np.quantile(diff,[.05,.95]),(a[1]!=b[1]).mean())
        if noise==.15:
            for semantics in ("confirmations","reversals","register confirmations","register reversals"):
                score,choice,_=run(votes,gold,orders,columns,noise,"two blocks",semantics)
                print(semantics,np.round(summarize(score),5))
                if semantics.startswith("register"):
                    assert np.array_equal(score,runs["two blocks"][0])
                    assert np.array_equal(choice,runs["two blocks"][1])


if __name__=="__main__":
    main()
