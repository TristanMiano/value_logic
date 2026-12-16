"""Descriptive price and decision stability curves on matched CPU fits."""
from pathlib import Path
import sys
import numpy as np
from summary import table, interval
from reader import NAMES, REG


def load(work, age=512):
    return np.stack([[np.load(work/'basic'/str(n)/str(k)/f'reader{age}.npy')
                      for n in (6, 8, 10)] for k in range(10, 34)])


def report(work):
    bank = load(work)
    # block, size, width, teacher, layer, penalty, A,B, match, df1,df2
    out, test = [], []
    for i, name in enumerate(NAMES):
        for j in range(3):
            z = bank[:, :, :, i, j]
            for k, reg in enumerate(REG):
                fee = z[:, :, :, k, :2].mean((1, 3))
                agreement = z[:, :, :, k, 2].mean(1)
                df = z[:, :, :, k, 3:].mean((1, 3))
                for m, d in enumerate((32, 128)):
                    out.append(dict(teacher=name, layer=j+1, penalty=reg,
                                    width=d, **interval(fee[:, m]),
                                    agree=agreement[:, m].mean(), df=df[:, m].mean()))
                test.append(dict(teacher=name, layer=j+1, penalty=reg,
                                 **interval(fee[:, 1]-fee[:, 0]),
                                 agreement_gap=(agreement[:, 1]-agreement[:, 0]).mean()))
    table(work, 'reader', out)
    table(work, 'read_width', test)


if __name__ == '__main__':
    report(Path(sys.argv[1]))
