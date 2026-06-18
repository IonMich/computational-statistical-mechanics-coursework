# -*- coding: utf-8 -*-
"""
Created on Thu Mar 05 07:39:04 2015

@author: John
"""

import random, math
def V_sph(dim):
    return math.pi ** (dim / 2.0) / math.gamma(dim / 2.0 + 1.0)
def Q_sph(dim):
    return V_sph(dim)/V_sph(dim-1)
d_max= 19
delta = 1.0
n_runs =10
V_1 = 2.0
for ek in range(1,4):
    n_trials= 10**ek
    print 'n_trials', n_trials
    Sum_V20 = 0.0
    Sum_V20_sq = 0.0
    for i in range(n_runs):
        Q_product =V_1
        for d in range(1,d_max+1):
            x = [0] * d
            n_hits = 0
            old_radius_square = 0.0
            for i in range(n_trials):
                k = random.randint(0, d - 1)
                x_old_k = x[k]
                x_new_k = x_old_k + random.uniform(-delta, delta)
                new_radius_square = old_radius_square + x_new_k ** 2 - x_old_k ** 2
                if new_radius_square < 1.0:
                    x[k] = x_new_k
                    old_radius_square = new_radius_square
                alpha = random.uniform(-1.0, 1.0)
                if old_radius_square + alpha**2 < 1.0: n_hits += 1
            Q_dplus1 = 2*n_hits/float(n_trials)
            Q_product *= Q_dplus1
        V_20 = Q_product
        V_20_sq = V_20 **2
        Sum_V20 += V_20
        Sum_V20_sq += V_20_sq
    Mean_V20 = Sum_V20/n_runs
    Mean_V20_sq = Sum_V20_sq / n_runs
    error = math.sqrt(Mean_V20_sq - Mean_V20**2)/math.sqrt(n_runs)
    diff = Mean_V20 - V_sph(20)
    print '\nThe volume of the %d-sphere is estimated to be on average' %(d+1), Mean_V20
    print 'The true volume of the %d-sphere is' %(d+1), V_sph(d+1)
    print 'The error is', error
    print 'The dfference is', diff, '\n'
