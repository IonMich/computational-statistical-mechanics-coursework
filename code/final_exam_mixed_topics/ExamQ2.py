# -*- coding: utf-8 -*-
"""
Created on Sat May 09 20:13:40 2015

@author: John
"""

import random

L = 4
t_max = 1000
site = [0, 0]
epsilon = 0.1
for t in range(t_max):
    if random.uniform(0.0, 1.0) > epsilon:
        delta = random.choice([[1, 0], [0, 1], [-1, 0], [0, -1]])
        site[0] = (site[0] + delta[0]) % L
        site[1] = (site[1] + delta[1]) % L
print site