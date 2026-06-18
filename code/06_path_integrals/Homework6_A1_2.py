# -*- coding: utf-8 -*-
"""
Created on Fri Mar 20 22:58:30 2015

@author: John
"""

import random, math as m, pylab

def gauss_cut():
    while True:
        x = random.gauss(0.0, 1.0)
        if abs(x) <= 1.0:
            return x

def weight(x,y,alpha):
   return m.exp(- alpha * (x ** 4 + y ** 4)) 
alpha = 0.5
nsamples = 200000
samples_x = []
samples_y = []

if alpha<0:
    ymax= weight(1,1,alpha)
else:
    ymax= 1.0

for sample in xrange(nsamples):
    while True:
        x = gauss_cut()
        y = gauss_cut()
        p = weight(x,y,alpha)
        if random.uniform(0.0, ymax) < p:
            break
    samples_x.append(x)
    samples_y.append(y)
    

pylab.hexbin(samples_x, samples_y, gridsize=50, bins=100)
pylab.axis([-1.0, 1.0, -1.0, 1.0])
pylab.axis('scaled')
cb = pylab.colorbar()
pylab.xlabel('x')
pylab.ylabel('y')
pylab.title('A1_2 Proposed Gaussian \n {:,} data points , alpha={}'.format(nsamples,alpha) )
pylab.savefig('plot_A1_2_gaussian.png')
pylab.show()