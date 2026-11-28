"""Finite replays for W3's local sections and optional supplier tags."""

from functools import cache
from itertools import combinations, product


def subsets(values, *, nonempty=False):
    values = tuple(sorted(values))
    return [tuple(c) for n in range(int(nonempty), len(values) + 1)
            for c in combinations(values, n)]


def outputs(cases, supports):
    return tuple(sorted({o for x in cases for o in supports[x]}))


def tables(readings):
    return [dict(zip(readings, choices)) for choices in product((0, 1), repeat=len(readings))]


def signature(table, domains):
    return tuple(tuple(table[z] for z in row) for row in domains)


@cache
def check_cover(charts, supports):
    """Enumerate actual global tables first, then matching chart families."""
    domains = [outputs(chart, supports) for chart in charts]
    whole = outputs({x for chart in charts for x in chart}, supports)
    sections = {signature(table, domains) for table in tables(whole)}
    overlaps = {(i, j): outputs(set(charts[i]) & set(charts[j]), supports)
                for i, j in combinations(range(len(charts)), 2)}
    component_counts = {}
    for z in whole:
        remaining = {i for i, domain in enumerate(domains) if z in domain}
        count = 0
        while remaining:
            count += 1
            stack = [remaining.pop()]
            while stack:
                i = stack.pop()
                new = {j for j in remaining if z in overlaps[tuple(sorted((i, j)))]}
                remaining -= new
                stack.extend(new)
        component_counts[z] = count

    matching_count = 0
    for family in product(*(tables(row) for row in domains)):
        if any(family[i][z] != family[j][z] for (i, j), readings in overlaps.items()
               for z in readings):
            continue
        matching_count += 1
        key = tuple(tuple(rule[z] for z in domain) for rule, domain in zip(family, domains))
        common_values = all(len({rule[z] for rule in family if z in rule}) == 1 for z in whole)
        assert (key in sections) == common_values

    # Binary unrestricted rules give one independent bit per component, or one
    # bit per reading for tables actually executable on the whole workload.
    assert matching_count == 2 ** sum(component_counts.values())
    assert len(sections) == 2 ** len(whole)
    universal = matching_count == len(sections)
    assert universal == all(n == 1 for n in component_counts.values())
    return universal


def cover_census():
    cases = (0, 1, 2)
    all_charts = subsets(cases, nonempty=True)
    covers = [family for n in range(1, 4) for family in combinations(all_charts, n)
              if set().union(*family) == set(cases)]
    total = glues = hereditary_total = 0
    for supports in product(((0,), (1,), (0, 1)), repeat=3):
        for charts in covers:
            total += 1
            glues += check_cover(charts, supports)
            hereditary = all(check_cover(
                tuple(tuple(x for x in c if x in workload) for c in charts), supports
            ) for workload in subsets(cases))
            pair_cover = all(not set(supports[x]).intersection(supports[y]) or
                             any(x in chart and y in chart for chart in charts)
                             for x, y in combinations(cases, 2))
            assert hereditary == pair_cover
            hereditary_total += hereditary
    print(f"Three cases, two readings, up to three distinct charts: {total} settings; "
          f"{glues} glue all current rules; {hereditary_total} on all restrictions.")


def smallest_tags(jobs):
    """Check acceptability directly on tag/reading cells, returning a decoder."""
    for size in range(1, len(jobs) + 1):
        for tags in product(range(size), repeat=len(jobs)):
            if tags[0] or max(tags) != size - 1:
                continue
            cells = {}
            for job, tag in zip(jobs, tags):
                for reading, actions in job.items():
                    key = tag, reading
                    cells[key] = cells.get(key, actions) & actions
            if all(cells.values()):
                return size, tags, {k: min(v) for k, v in cells.items()}
    raise AssertionError("a tag naming each job must suffice for nonempty action sets")


def tag_examples():
    # Distinct actions on adjacent goals, with the edge revealed at the decoder.
    ring = [{(i - 1) % 5: {i}, i: {i}} for i in range(5)]
    size, tags, decoder = smallest_tags(ring)
    assert size == 3
    assert all(decoder[tags[i], z] == i for i, job in enumerate(ring) for z in job)

    # Forbid one distinct action per job. Each pair has a common action.
    triangle = [{"grey": {0, 1, 2} - {i}} for i in range(3)]
    assert all(smallest_tags(pair)[0] == 1 for pair in combinations(triangle, 2))
    assert smallest_tags(triangle)[0] == 2
    print("Ring supplier tags:", tags, " / three pairwise compatible licenses need two values.")


if __name__ == "__main__":
    cover_census()
    tag_examples()
