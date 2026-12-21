"""Measure prices implied by actual owner choices, then predict missing trades."""
import argparse
import time
import numpy as np
import torch
from berth import governed, complete, elicit, recover, markets, response, warn
from owners import EXPOSURES, worlds, archive, judges
from evidence import child, table, save_means, stamp, grade, check_finite

WEATHER = [0, "mist", .05, .20, .60, .90]
MARK = .15


def cka(a,b):
    a, b = (v.astype(float) for v in (a,b))
    a -= a.mean(axis=-2, keepdims=True)
    b -= b.mean(axis=-2, keepdims=True)
    g = a @ a.swapaxes(-1,-2)
    h = b @ b.swapaxes(-1,-2)
    return (g*h).sum((-1,-2))/np.sqrt((g*g).sum((-1,-2)) * (h*h).sum((-1,-2)))


def aggregate(x):
    """One value per ecology over signals, matched service and offers."""
    return x.reshape(len(x),-1).mean(1)


def wrong(x,y):
    """Take a real, one-shot symmetric fee between -1 and 1, before
    observing who else wanted the change. Integrated mismatch probability.
    """
    return aggregate(np.abs(x.clip(-1,1)-y.clip(-1,1))*.5)


def prices(b, a, y):
    return dict(error=wrong(b,a), against_external=wrong(b,y),
                mean_absolute=aggregate(abs(a-b)), at_toll=aggregate((b>MARK)!=(a>MARK)),
                pays=aggregate(b>MARK))


def rows_of(roots,kw,d):
    return [dict(seed=k,**kw,**{tag:a[i] for tag,a in d.items()})
            for i,k in enumerate(roots)]


def meters(roots,W,target,width,rep,probes,forecasts):
    b, g = W.shape[:2]
    A = W.reshape(-1,4,4)
    T = response(target).reshape(b*g,4,2)
    d = response(A)
    for w in WEATHER:
        truth, q = archive(roots,rep,w)
        p = np.repeat(q,g,axis=0)
        real = np.repeat(truth,g,axis=0)
        auction = governed(A,p)
        assert np.max(abs(auction[:12]-complete(A[:12],p[:12]))) < 1e-8
        for bits in (8,11,14,0):
            items = [("pool","free","infer")]
            if bits==11:
                items.extend([("single","free","infer"),("short","free","infer"),
                              ("compact","free","infer"),("pool","alert","infer"),
                              ("pool","misread","infer"),("pool","faint","infer"),
                              ("pool","level","infer"),("pool","constant","infer"),
                              ("pool","free","subjective"),("pool","free","world")])
            for code, variant, law in items:
                bids = elicit(auction,bits,code)
                alert = None
                if variant in ("alert","misread","faint"):
                    power = .08 if variant=="faint" else .6
                    alert = (warn(A,p,power,bits), .95 if variant=="misread" else power)
                V, Q, S = recover(bids, q={"infer":None, "world":real, "subjective":p}[law],
                                  variant=variant,alert=alert,penalty=2.*(.5**bits) if bits else 0.)
                check_finite(V, Q)
                method = code if variant == "free" and law=="infer" else (
                    variant if law=="infer" else law)
                metrics = prices(d, response(V), T)
                error = aggregate(abs(Q-p))
                for name,z in dict(belief=error, mistaken=aggregate(abs(p-real)),
                                   smallest=S[:,-1]).items():
                    metrics[name] = z
                if method == "pool" and bits==11:
                    forecasts.append(response(V).reshape(b,g,4,2))
                probes.extend(rows_of(roots,
                    dict(width=width,rep=rep,weather=str(w),method=method,bits=bits),
                    {name:a.reshape(b,g) for name,a in metrics.items()}))


def panel(roots,width):
    b = len(roots)
    _,target,_ = worlds(roots)
    raw,hidden,records,probes,forecasts = [],[],[],[],[]
    for rep in (0,1,2):
        log,h,_ = judges(roots,width,rep)
        for step,W in log.items():
            d, y = response(W), response(target)
            records.extend(rows_of(roots,dict(width=width,rep=rep,step=step),
                dict(signed=d.mean((-2,-1)), pays=(d>MARK).mean((-2,-1)),
                     abs_error=abs(d-y).mean((-2,-1)),
                     mistake=abs(d.clip(-1,1)-y.clip(-1,1)).mean((-2,-1))*.5,
                     loose=(d>MARK).any(axis=(-2,-1)).astype(float),
                     strict=(d>MARK).all(axis=(-2,-1)).astype(float))))
        W = log[max(log)]
        raw.append(W)
        hidden.append(h)
        meters(roots,W,target,width,rep,probes,forecasts)
    similarity = []
    for rep in (1,2):
        cen = [cka(a,b) for a,b in zip(hidden[0],hidden[rep])]
        d, y = [response(raw[s]) for s in (0,rep)]
        similarity.extend(rows_of(roots,dict(width=width,rep=rep),dict(
            layer1=cen[0],layer2=cen[1],trade_difference=abs(d.clip(-1,1)-y.clip(-1,1)).mean((-2,-1))*.5,
            mark_difference=((d>MARK)!=(y>MARK)).mean((-2,-1)))))
    return records, similarity, probes, np.array(raw), np.array(forecasts)


def reduce(items, keys):
    bag = {}
    for x in items:
        k = tuple(x[tag] for tag in keys)
        if k not in bag:
            bag[k] = {}
        bag[k].setdefault(x["seed"],[]).append(x)
    output,units = [],{}
    for k, children in bag.items():
        for i,name in enumerate(EXPOSURES):
            rec = dict(zip(keys,k))
            rec.update(history=name,n=len(children))
            tmp = {}
            for tag in next(iter(children.values()))[0]:
                if tag in keys or tag in ("seed","rep"):
                    continue
                arr = np.array([[entry[tag][i] for entry in block] for block in children.values()])
                rec[tag] = arr.mean()
                tmp[tag] = arr.mean(axis=1)
            output.append(rec)
            units[(*k,name)] = tmp
    return output,units



def decisions(units, learning, alignment):
    def read(w,m="pool",bits=11,tag="error",arms=EXPOSURES):
        return np.mean([units[width,str(w),bits,m,a][tag] for a in arms
                        for width in (8,32)],axis=0)

    def bought(arm):
        return np.mean([learning[width,256,arm]["pays"] for width in (8,32)], axis=0)

    def disagree(arm):
        return np.mean([alignment[width,arm]["trade_difference"] for width in (8,32)],axis=0)

    return [
        ("new_trade_error",read(.2),"<",.006),
        ("same_tick_pooling",read(.2,"single")-read(.2),">",.010),
        ("narrow_local_wins",read(.2)-read(.2,"short"),">",.001),
        ("against_constant",read(.2,"constant")-read(.2),">",.03),
        ("against_three_modes",read(.2,"level")-read(.2),">",.03),
        ("weather_dependence",read(0)-read(.2),">",.05),
        ("alert_error",read(0,"alert"),"<",.006),
        ("beats_even_true_belief",read(0,"subjective")-read(0,"alert"),">",.04),
        ("misread_warning",read(0,"misread")-read(0,"alert"),">",.015),
        ("mistake_forecast_cost",read("mist",tag="mistaken")-read(0,tag="mistaken"),">",.004),
        ("mistake_inference_gain",read(0)-read("mist"),">",.04),
        ("wrong_using_real_law",read("mist","world")-read("mist"),">",.03),
        ("implicit_vs_external",read(.2,tag="against_external",arms=["coupled"])
         - read(.2,arms=["coupled"]),">",.10),
        ("shell_backup",bought("coupled")-bought("partial"),">",.40),
        ("grounded_rule",bought("separate"),"<",.02),
        ("agreement_difference",disagree("coupled")-disagree("separate"),">",.06),
    ]


def study(out, base, runs, chunk):
    torch.set_num_threads(1)
    torch.use_deterministic_algorithms(True)
    t0 = time.monotonic()
    assert runs % chunk == 0
    roots = np.arange(base,base+runs)
    main, pairs, raw = [], [], []
    for width in (8,32):
        for i in range(0,runs,chunk):
            rec, sim, pro, actors, predictions = panel(roots[i:i+chunk],width)
            stamp(out,"ratings_%s_%s"%(width,i),W=actors,bids=predictions,
                  roots=roots[i:i+chunk])
            main.extend(rec)
            pairs.extend(sim)
            raw.extend(pro)
            print(width,i,round(time.monotonic()-t0,1),flush=True)
    logs, learning = reduce(main,['width','step'])
    alignment, pair = reduce(pairs,['width'])
    bids, units = reduce(raw,['width','weather','bits','method'])
    table(out,'measure_fit',logs)
    table(out,'measure_align',alignment)
    table(out,'measure_bids',bids)
    grade(out,'measure_tests', decisions(units, learning, pair), roots)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("out")
    parser.add_argument("base",type=int)
    parser.add_argument("runs",type=int)
    parser.add_argument("--chunk",type=int,default=48)
    args = parser.parse_args()
    study(args.out,args.base,args.runs,args.chunk)
