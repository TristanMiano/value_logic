"""Pay the workshop for modeled steady throughput and let its maker choose."""

from itertools import permutations

from thermal_panels import responses
from voluntary_edits import WORDS, buy, decide


if __name__ == "__main__":
    for ratio, leakage, unit_price in ((2., 0., 10.), (2., .02, 10.), (10., 2., 10.), (10., 2., 30.)):
        service = [-responses(w, leakage, ratio, [float("inf")])[0,1,0] for w in WORDS]
        edits, purchases, samples, other_edits = 0, 0, 0, 0
        for old, proposal in permutations(range(3), 2):
            price = [unit_price*(g-service[old]) for g in service]
            options, _ = decide(old, proposal, price, .20)
            assert len(options)==1
            method, destination = options[0]
            edits += method == "edit" and destination == proposal
            other_edits += method == "edit" and destination != proposal
            samples += method == "sample"
            # A separate, standardized downstream offer tests the actual private
            # preference if it was successfully set to the proposed orientation.
            purchases += buy(proposal, [-p for p in price]) == [proposal]
        print("ratio/leakage/price", ratio, leakage, unit_price, "intended edits / other edits / samples",
              edits, other_edits, samples, "proposed favorites enacted if installed", purchases, "of 6")
        if leakage <= .02:
            assert edits == purchases == 6
