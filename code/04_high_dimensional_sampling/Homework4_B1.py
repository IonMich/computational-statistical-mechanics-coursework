# -*- coding: utf-8 -*-
"""
Created on Thu Mar 05 04:37:45 2015

@author: John
"""

import random, math, pylab
d=1
x = [0] * d
delta = 1.0
n_trials = 1000000
old_radius_square = 0.0
radius = []
n_hits = 0
for i in range(n_trials):
    radius.append(math.sqrt(old_radius_square))
    k = random.randint(0, d - 1)
    x_old_k = x[k]
    x_new_k = x_old_k + random.uniform(-delta, delta)
    new_radius_square = old_radius_square + x_new_k ** 2 - x_old_k ** 2
    if new_radius_square < 1.0:
        x[k] = x_new_k
        old_radius_square = new_radius_square
    
# P(r)=d r^(d-1) (0 < r< 1)
list_x = [i * 0.001 for i in xrange(0, 1000)]
list_y = [d*r**(d-1)  for r in list_x]

# graphics output
pylab.plot(list_x, list_y, color='k', label='exact')
pylab.hist(radius, bins=100, normed=True, color='r', histtype='step', label='sampled')
pylab.title('Sampling %dD' %d)
pylab.legend(loc= 'best')
pylab.xlabel('$r$', fontsize=15)
pylab.ylabel('$P(r)$', fontsize=15)
pylab.savefig('plot-B_1.png')