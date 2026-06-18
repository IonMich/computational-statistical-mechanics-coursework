# -*- coding: utf-8 -*-
"""
Created on Sat May 09 20:14:07 2015

@author: John
"""

import random

N = 52
nsteps = 1
miden=[]
midenika=0.0
L = range(N)
nruns=1000
for run in xrange(nruns):
    for step in range(nsteps):
        i = random.randint(0, N - 1)
        j = random.randint(0, N - 1)
        L[i], L[j] = L[j], L[i]
        miden.append(L[0])
        if L[0]==0:
            midenika+=1
print midenika/float(nruns) , 1.0 -2.0*(51.0)/52.0**2
