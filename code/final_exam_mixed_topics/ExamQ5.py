# -*- coding: utf-8 -*-
"""
Created on Sat May 09 20:15:58 2015

@author: John
"""

import math, random, pylab

def p1(x):
     if x<-1.0 or x>1.0:
         return math.exp(-x ** 2 / 2.0)
     else:
         return math.exp(-x ** 2 / 2.0) / 2.0
def p2(x):
    return math.exp(-x ** 2 / 2.0)

nsteps=100000
x=0.0
xpos=[]
x1pos=[]
sigma=0.5
dl=0
while points<=100
    for step in xrange(nsteps):
         dl=random.uniform(-sigma,sigma)
         x_new=x+dl
         weight_old=p2(x)
         weight_new=p2(x_new)
         if random.uniform(0.0,1.0)<weight_new/weight_old:
             xpos.append(x_new)
             x=x_new
             eta=random.uniform(0.0,p2(x))
             if eta<=p1(x):
                 x1pos.append(x)
             else:
                 
pylab.hist(xpos, normed=True, bins=120, label='xpos')
list_x = [-6.0+0.1 * n for n in xrange (0, 121)]
pylab.plot(list_x, [1.0/(math.sqrt(2.0*math.pi))*p2(n) for n in list_x], c='red')
pylab.xlim(-5.0, 5.0)
pylab.ylim(0.0,1.0)
pylab.show()

eta=random.uniform(0.0,p2(x))
print eta