"""Check all published KRK labels and sampled legal moves against independent sources."""
from pathlib import Path
import hashlib
import numpy as np
import zipfile
import sys
from royal import code, decode, CAPTURE, DRAW
from summary import table

DIGEST = '39fc7ec218477c21d61032917d74ddb98d6fdbe3400fdaa6f514fad0b603712f'


def official(work):
    src = work/'krk.zip'
    assert hashlib.sha256(src.read_bytes()).hexdigest() == DIGEST
    z = zipfile.ZipFile(src)
    labels = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen'.split()
    mapping = {'draw': DRAW, **{name: 2*j for j,name in enumerate(labels)}}
    def cell(alpha, number):
        return ord(alpha)-ord('a')+8*(int(number)-1)
    ours = np.load(work/'rook.npz')
    known = ours['v']
    valid = ours['legal']
    mismatches = []
    lines = z.read('krkopt.data').decode('utf-8').splitlines()
    for pos in lines:
        i,a,j,b,k,c,grade = pos.split(',')
        s = code(cell(i,a), cell(j,b), cell(k,c))
        assert valid[s]
        if mapping[grade] != known[s]:
            mismatches.append((pos,known[s]))
    print('Bain and Hoff',len(lines),len(mismatches),mismatches[:3])
    return len(lines),len(mismatches)


def independent(work, kind):
    sys.path.insert(0,str(work/'vendor'))
    import chess
    assert chess.__version__ == '1.11.2'
    base = dict(np.load(work/(kind+'.npz')))
    g = np.random.default_rng(76192)
    rows = []
    for side in ('white','black'):
        n = n_out = 0
        idx = base['free' if side == 'white' else 'legal']
        terminal = (base[side][:,0]<0)&idx
        sample = np.union1d(g.choice(len(idx), 5000, replace=False), np.flatnonzero(terminal))
        for i in sample:
            a,r,b = decode(int(i))
            if len({a,r,b})<3:
                assert not idx[i]
                continue
            board = chess.Board(None)
            board.set_piece_at(a, chess.Piece(chess.KING,chess.WHITE))
            board.set_piece_at(r, chess.Piece(chess.ROOK if kind=='rook' else chess.QUEEN,chess.WHITE))
            board.set_piece_at(b, chess.Piece(chess.KING,chess.BLACK))
            board.turn = side=='white'
            assert board.is_valid() == idx[i], (board,idx[i])
            if not idx[i]:
                continue
            ours = set(base[side][i])
            ours.discard(-1)
            theirs = set()
            for move in board.legal_moves:
                j = move.to_square
                if move.from_square == a:
                    state = code(j,r,b)
                elif move.from_square == r:
                    state = code(a,j,b)
                else:
                    state = CAPTURE if j == r else code(a,r,j)
                theirs.add(state)
            assert ours == theirs
            if side=='black':
                assert bool(board.is_checkmate()) == (base['v'][i]==0)
            n += 1
            n_out += len(ours)
        dist = base['w'][:-1] if side=='white' else base['v']
        rows.append(dict(piece=kind,side=side,positions=idx.sum(),
                         draws=((dist==DRAW)&idx).sum(),max_plies=dist[dist<DRAW].max(),
                         mate=(dist==0).sum(),validated=n,actions=n_out))
    return rows


if __name__ == '__main__':
    work = Path(sys.argv[1])
    count, off = official(work)
    result = independent(work,'rook')+independent(work,'queen')
    for row in result:
        row.update(public=count if row['piece']=='rook' and row['side']=='black' else 0,
                   mismatch=off if row['piece']=='rook' and row['side']=='black' else 0)
    table(work,'chess_rules',result)
