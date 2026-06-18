# -*- coding: utf-8 -*-
"""
Created on Sat Mar 21 21:44:53 2015

@author: John
"""

import random, math as m, pylab

def gauss_cut():
    while True:
        x = random.gauss(0.0, 1.0)
        if abs(x) <= 1.0:
            return x

def weight(w,alpha):
    return m.exp(- alpha * w ** 4 )
    
alpha = 0.5
nsteps = 1000000
samples_x = []
samples_y = []
x, y = 0.0,0.0

if alpha<0:
    ymax= weight(1,alpha)
else:
    ymax= 1.0

for step in range(nsteps):
    if step % 2 == 0:
        while True:
            x = gauss_cut()
            p = weight(x,alpha)
            if random.uniform(0.0, ymax) < p:
                break
    else:
        while True:
            y = gauss_cut()
            p = weight(y,alpha)
            if random.uniform(0.0, ymax) < p:
                break
    samples_x.append(x)
    samples_y.append(y)

pylab.hexbin(samples_x, samples_y, gridsize=50, bins=1000)
pylab.axis([-1.0, 1.0, -1.0, 1.0])
pylab.axis('scaled')
cb = pylab.colorbar()
pylab.xlabel('x')
pylab.ylabel('y')
pylab.suptitle('Partial Freezing+Direct Sampling , Proposed Gaussian')
pylab.title('alpha={}, {:,} data points '.format(alpha,nsteps) )
pylab.savefig('plot_A2_2.png')
pylab.show()