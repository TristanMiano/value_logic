"""Fresh unmodified Traffic learners before the accounting change. CPU only."""
from pathlib import Path
import sys
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from breed import torch, panel, cabinets

KEYS = np.arange(880301, 880421).reshape(40, 3)


def generate(dest):
    torch.set_num_threads(1)
    torch.use_deterministic_algorithms(True)
    item = {'partial': cabinets()['partial']}
    dest = Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    for ids in KEYS:
        saved = dest / ('family_%d.npy' % ids[0])
        if saved.exists():
            continue
        panel0, _ = panel(item, ids, generations=384, pop=48, n=192,
                          device='cpu', take=[0, 384])
        winners = panel0[384][0]
        assert winners.shape == (3, 52)
        np.save(saved, winners)
        print(int(ids[0]), flush=True)


if __name__ == '__main__':
    generate(sys.argv[1])
