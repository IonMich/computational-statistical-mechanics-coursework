# -*- coding: utf-8 -*-
"""
Created on Sun Apr 12 17:27:33 2015

@author: John
"""

import math, random, pylab

def V(x, y):
    pot  = -4.0 * x ** 2 - x ** 3 + 4.0 * x ** 4
    pot += -4.0 * y ** 2 - y ** 3 + 4.0 * y ** 4
    return pot


xmin, ymin = 0.807044513157, 0.807044513157
gammadel = [0.6 - 0.02*a for a in xrange(26) ] +[0.075,0.05,0.02, 0.0025]
rate=[]
for gamma in gammadel:
    n_success = 0
    if gamma>0.3:
        n_runs=200
    elif gamma>0.1:
        nruns =100
    else:
        nruns =7
    for run in range(n_runs):
        T = 4.0
        x, y = 0.0, 0.0
        delta = 0.1
        step = 0
        acc = 0
        while T > 0.00001:
            step += 1
            if step == 100:
                T *= (1.0 - gamma)
                if acc < 30:
                   delta /= 1.2
                elif acc > 70:
                   delta *= 1.2
                step = 0
                acc = 0
            xnew = x + random.uniform(-delta, delta)
            ynew = y + random.uniform(-delta, delta)
            if abs(xnew) < 1.0 and abs(ynew) < 1.0 and \
               random.uniform(0.0, 1.0) < math.exp(- (V(xnew, ynew) - V(x, y)) / T):
                x = xnew
                y = ynew
                acc += 1
        if math.sqrt((x - xmin) ** 2 + (y - ymin) ** 2) < 0.1:
            n_success += 1
    rate.append(n_success/float(n_runs))        
    print gamma, '\t', n_success / float(n_runs)
    
pylab.plot(gammadel,rate,'r*',linestyle='None')
pylab.title('Success Rate vs Gamma')
pylab.ylabel('Success Rate')
pylab.xlabel('gamma')
pylab.ylim(0.0,1.0)
pylab.savefig('plotHW9A2.png')
pylab.show()