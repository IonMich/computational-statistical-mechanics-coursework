# -*- coding: utf-8 -*-
"""
Created on Sat Mar 21 00:56:25 2015

@author: John
"""

import random, math as m, pylab

def weight(x,y,alpha):
   return m.exp(-0.5 * (x ** 2 + y ** 2) - alpha * (x ** 4 + y ** 4))

alpha = -2.0
nsamples = 1000000
samples_x = []
samples_y = []

if alpha<-0.5:
    ymax= weight(1,1,alpha)
else:
    ymax= 1.0

for sample in xrange(nsamples):
    while True:
        x = random.uniform(-1.0, 1.0)
        y = random.uniform(-1.0, 1.0)
        p = weight(x,y,alpha)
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
pylab.title('A1_1 Uniformly Proposed \n {:,} data points , alpha={}'.format(nsamples,alpha) )
pylab.savefig('plot_A1_1_uniform.png')
pylab.show()