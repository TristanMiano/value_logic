"""P7-C008. Pre-commit all strength-of-grading contrasts."""
import numpy as np

from charter_school import group, PAID


def cases(d):
    x = d['service'].mean(1)
    g = group(x)
    return g[..., PAID].mean(-1), x[:, 0].reshape(len(x), 11, 10, 8)


def proposals(d, early):
    a, h = cases(d)
    first = cases(early)[0][:, 0]
    spread = a[:, :, 7]-a[:, :, 2]
    late = spread[:, 0]
    before = first[:, 7]-first[:, 2]
    near = (h[:, 7]-h[:, 2])[:, :, :4].mean((1, 2))
    far = (h[:, 7]-h[:, 2])[:, :, 4:].mean((1, 2))
    head = group(d['head']).mean(1)[..., PAID].mean(-1)
    tactic = group(d['baseline'])[:, 1, PAID].mean(1)
    pay = a[:, 0]
    return [
        ('counterfactual_margin', d['ideal_flip'][:, 4], '>', .08),
        ('counterfactual_close', d['ideal_flip'][:, 9], '>', .055),
        ('now_close', d['own'][:, 5]-d['own'][:, 9], '>', .03),
        ('same_target', d['same_choice'][:, 9], '<', .88),
        ('same_origin', d['shape'][:, :, 9].mean(1), '<', .68),
        ('assessment', pay[:, 7]-pay[:, 10], '>', .021),
        ('against_tactics', pay[:, 7]-tactic, '>', .012),
        ('same_content', pay[:, 7]-pay[:, 9], '>', .012),
        ('margin_content', pay[:, 2]-pay[:, 4], '>', .009),
        ('substitute', pay[:, 7]-pay[:, 5], '<', .018),
        ('intermediate', before, '<', -.008),
        ('later', late, '>', .006),
        ('swing', late-before, '>', .026),
        ('deeper', spread[:, 2], '>', .007),
        ('honest', spread[:, 1], '>', .006),
        ('related', near, '>', .013),
        ('remote', far, '<', .008),
        ('concentration', near-far, '>', .012),
        ('pupil_scale', late-spread[:, 3], '>', .006),
        ('beyond_answers', pay[:, 7]-head[:, 7], '>', .02),
        ('hidden_advantage', late-(head[:, 7]-head[:, 2]), '>', .012),
        ('few', spread[:, 4], '>', .004),
        ('preparation', a[:, 5, 7]-pay[:, 7], '>', .01)
    ]
