# -*- coding: utf-8 -*-
"""
Created on Sat Mar 21 23:21:42 2015

@author: John
"""

import random, math as m, pylab

def gauss_cut():
    while True:
        x = random.gauss(0.0, 1.0)
        if abs(x) <= 1.0:
            return x

def weight(x,y,alpha):
    return m.exp(- alpha * (x**4 +y**4) )

alpha = -1.0
nsteps = 10000000
samples_x = []
samples_y = []
x, y = 0.0, 0.0

for step in range(nsteps):
    xnew,ynew = gauss_cut(),gauss_cut()
    weight_new = weight(xnew,ynew,alpha)
    weight_old = weight(x,y,alpha)
    if random.uniform(0.0, 1.0) < weight_new/weight_old:
        x = xnew
        y = ynew
    samples_x.append(x)
    samples_y.append(y)

pylab.hexbin(samples_x, samples_y, gridsize=50, bins=1000)
pylab.axis([-1.0, 1.0, -1.0, 1.0])
pylab.axis('scaled')
cb = pylab.colorbar()
pylab.xlabel('x')
pylab.ylabel('y')
pylab.suptitle('Partial Freezing+Markov Chain , Proposed Gaussian')
pylab.title('alpha={}, {:,} data points '.format(alpha,nsteps) )
pylab.savefig('plot_A3_2.png')
pylab.show()