# -*- coding: utf-8 -*-
"""
Created on Sat May 09 20:44:53 2015

@author: John
"""

import random

N = 8
nsteps = 6
for step in range(nsteps):
    tmp = range(N)
    L = []
    while tmp != []:
        element = random.choice(tmp)
        tmp.remove(element)
        L.append(element)
    print L[0]