# -*- coding: utf-8 -*-
"""
Created on Thu Mar 05 03:18:37 2015

@author: John
"""

import random, math

x, y, z = 0.0, 0.0, 0.0
delta = 1.0
n_trials = 10000000
n_hits = 0
for i in range(n_trials):
    alpha = random.uniform(-1.0, 1.0)
    del_x, del_y, del_z = random.uniform(-delta, delta),random.uniform(-delta, delta), random.uniform(-delta, delta)
    if (x + del_x)**2 +(y + del_y)**2 + (z + del_z)**2 < 1.0:
        x, y, z = x + del_x, y + del_y, z + del_z
    if x**2 + y**2 + z**2 + alpha**2 < 1.0: n_hits += 1
Q_4 = 2.0 * n_hits / float(n_trials)
dev= Q_4 - 3* math.pi/8
print 'Q_4 =', 2* n_hits / float(n_trials)
print 'The deviation of Q_4 from 3*π/8 is', dev