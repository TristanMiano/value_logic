"""Pack or replay only the 120 starting points for the correction study."""
from pathlib import Path
import sys
import numpy as np

KEYS = np.arange(880301,880421).reshape(40,3)


def pack(folder, archive):
    genes = np.stack([np.load(folder/('family_%d.npy'%ids[0])) for ids in KEYS])
    assert genes.shape == (40,3,52) and genes.dtype == np.float32
    np.savez_compressed(archive, keys=KEYS, genes=genes)


def replay(archive, folder):
    folder.mkdir(exist_ok=True,parents=True)
    with np.load(archive) as z:
        assert np.array_equal(z['keys'], KEYS)
        for k, ids in enumerate(KEYS):
            np.save(folder/('family_%d.npy'%ids[0]), z['genes'][k])


if __name__ == '__main__':
    action = {'pack':pack, 'replay':replay}[sys.argv[1]]
    action(Path(sys.argv[2]),Path(sys.argv[3]))
