from datetime import timedelta
from random import choices
from math import comb
from functools import reduce

ALPHA = 1
COTATIONS_RANGE=5
calc_range = lambda l: reduce(lambda x, y : x+y, [float(cot) for cot in l])

def calc_probability(change:float, n:int, s:int):
    assert s > n
    alpha = 1 if change > 0 else 0
    prob_plus = sum([comb(s-n, i) for i in range(1, s-n+1)])/sum([comb(s, i) for i in range(1, s+1)])
    prob_minus = 1 - prob_plus

    return choices([alpha, 1 if alpha == 0 else 0], weights=[prob_plus, prob_minus])[0]

def fit(cotations_rng:list):
    global ALPHA
    change = calc_range(cotations_rng)
    ALPHA = calc_probability(change, len(cotations_rng)-2, len(cotations_rng))

def predict():
    return ALPHA      
