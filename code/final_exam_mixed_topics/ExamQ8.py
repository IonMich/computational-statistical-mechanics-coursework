# -*- coding: utf-8 -*-
"""
Created on Sat May 09 20:16:51 2015

@author: John
"""

import math, random

L = 100
V = [math.sin((site + 1) * 0.2) / math.sqrt((site + 1) * 0.2) for site in range(L)]

gamma = 0.05
beta = 0.01
beta_max = 1000000000
site = 0
step = 0
while beta < beta_max:
    site_new = (site + random.choice([-1, 1])) % L
    if random.uniform(0.0, 1.0) < math.exp(-beta * (V[site_new] - V[site])):
        site = site_new
    step += 1
    if step % 100 == 0:
        beta *= (1.0 + gamma)
print site, V[site]

