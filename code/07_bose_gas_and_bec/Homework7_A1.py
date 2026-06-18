# -*- coding: utf-8 -*-
"""
Created on Sat Mar 28 18:31:41 2015

@author: John
"""

import math, random, pylab

def levy_harmonic_path(k):
    x = [random.gauss(0.0, 1.0 / math.sqrt(2.0 * math.tanh(k * beta / 2.0)))]
    if k == 2:
        Ups1 = 2.0 / math.tanh(beta)
        Ups2 = 2.0 * x[0] / math.sinh(beta)
        x.append(random.gauss(Ups2 / Ups1, 1.0 / math.sqrt(Ups1)))
    return x[:]

def pi_x(x, beta):
    sigma = 1.0 / math.sqrt(2.0 * math.tanh(beta / 2.0))
    return math.exp(-x ** 2 / (2.0 * sigma ** 2)) / math.sqrt(2.0 * math.pi) / sigma

beta = 2.0
nsteps = 1000000
low = levy_harmonic_path(2)
high = low[:]
data = []
data0= []
data1= []
for step in xrange(nsteps):
    k = random.choice([0, 1])
    low[k] = levy_harmonic_path(1)[0]
    high[k] = low[k]
    data.append(low[k])
    if k==0:
        data0.append(low[k])
    else:
        data1.append(low[k])
    
pylab.hist([data,data0,data1], normed=True, bins=50, label=['Combined','Particle 0','Particle 1'])
list_x = [0.1 * a for a in range (-30, 31)]
pylab.plot(list_x, [pi_x(a,beta) for a in list_x], c='red', linewidth=1.0, label='$\pi(x)$')
pylab.legend(loc='best')
pylab.xlabel('$x$')
pylab.ylabel('$\\pi(x)$ (normalized)')
pylab.title('Position Histogram , Two Distinguishable Particles \n 1D Harmonic (beta=%s, nsteps= %i)' % (beta,nsteps))
pylab.xlim(-2.0, 2.0)
pylab.ylim(0.0,0.6)
pylab.savefig('plot_7A1_beta%s.png' % beta)
pylab.show()