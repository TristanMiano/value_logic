"""Explore price sensitivity and distinguish a service from its extra information."""
from renew import *


def classify(bank, ix, price):
    fee = np.full(18, price)
    fee[[0, 6]] = 0.
    raw = bank - fee[None, None, None, :, None]
    prior = [i for i in ix if i < 6]
    before = raw[:, :, :, prior].mean(2).max(2)
    after = raw[:, :, :, ix].max(3)
    a, b = before[:, 0], before[:, 1]
    x, y = after[:, 0], after[:, 1]
    net = b-FEE-np.maximum(a, np.maximum(x, y-FEE).mean(1)-QUOTE)
    shed = x-y-FEE
    return (net[:, None, :] > EPS) & (shed > EPS)


def main(root):
    bank = np.concatenate([np.load(root/('services_%05d.npy' % i))
                           for i in range(0, len(KEYS)*128, 1024)])
    base = classify(bank, [0, 6], .18)
    assert base.sum() == len(pd.read_csv(HERE/'tables'/'events.csv'))
    rows = []
    subsets = {'prefix': [0, 1, 2, 6, 7, 8],
               'planner_hidden': [0, 3, 6, 9],
               'planner': [0, 3, 6, 9, 12, 15],
               'combined_hidden': list(range(12)),
               'combined': list(range(18))}
    for price in (.18, .72, .90, 1.80):
        for name, ix in subsets.items():
            qualified = classify(bank, ix, price)
            overlap = qualified & base
            rows.append(dict(price=price, menu=name, total=qualified.sum(),
                             created=(qualified & ~base).sum(),
                             income_kept=overlap[..., 0].sum(), office_kept=overlap[..., 1].sum()))
    data = pd.DataFrame(rows)
    print(data.to_string(index=False))
    data.to_csv(HERE/'tables'/'price.csv', index=False, lineterminator='\n')


if __name__ == '__main__':
    main(Path(sys.argv[1]))
