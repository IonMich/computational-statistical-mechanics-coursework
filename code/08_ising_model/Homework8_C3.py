# -*- coding: utf-8 -*-
"""
Created on Sun Apr 05 22:37:39 2015

@author: John
"""

import random, math

L = 32
N = L * L
nbr = {i : ((i // L) * L + (i + 1) % L, (i + L) % N,
            (i // L) * L + (i - 1) % L, (i - L) % N) \
                                    for i in range(N)}
T = 2.4
beta = 1.0 / T
nruns= 10
couplings=[]

for i in range(nruns):
    S0 = [1] * N
    S1 = [-1] * N
    step = 0
    while True:
        step += 1
        k = random.randint(0, N - 1)
        Upsilon = random.uniform(0.0, 1.0)
        h = sum(S0[nn] for nn in nbr[k])
        S0[k] = -1
        if Upsilon < 1.0 / (1.0 + math.exp(-2.0 * beta * h)):
            S0[k] = 1
        h = sum(S1[nn] for nn in nbr[k])
        S1[k] = -1
        if Upsilon < 1.0 / (1.0 + math.exp(-2.0 * beta * h)):
            S1[k] = 1
        if step % N == 0:
            n_diff = sum(abs(S0[i] - S1[i]) for i in range(N))
            if n_diff == 0:
                t_coup = step / N
                print 'coupling time:', t_coup
                couplings.append(t_coup)
                break
print 'mean coupling time for '+str(nruns)+' runs at T='+str(T)+' is around ', sum(couplings)/(1.0*nruns)