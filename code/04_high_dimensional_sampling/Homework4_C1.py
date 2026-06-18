# -*- coding: utf-8 -*-
"""
Created on Thu Mar 05 07:39:04 2015

@author: John
"""

import random, math, pylab
def V_sph(dim):
    return math.pi ** (dim / 2.0) / math.gamma(dim / 2.0 + 1.0)
def Q_sph(dim):
    return V_sph(dim)/V_sph(dim-1)
d_max= 5
delta = 1.0
n_trials = 10000
V_1 = 2.0
Q_product =V_1
data=[V_1]
for d in range(1,d_max+1):
    x = [0] * d
    n_hits = 0
    old_radius_square = 0.0
    for i in range(n_trials):
        k = random.randint(0, d - 1)
        x_old_k = x[k]
        x_new_k = x_old_k + random.uniform(-delta, delta)
        new_radius_square = old_radius_square + x_new_k ** 2 - x_old_k ** 2
        if new_radius_square < 1.0:
            x[k] = x_new_k
            old_radius_square = new_radius_square
        alpha = random.uniform(-1.0, 1.0)
        if old_radius_square + alpha**2 < 1.0: n_hits += 1
    Q_dplus1 = 2*n_hits/float(n_trials)
    Q_product *= Q_dplus1
    data.append(Q_product)
V_dmax = Q_product

print '\nThe volume of the %d-sphere is estimated to be' %(d_max+1), V_dmax
print 'The true volume of the %d-sphere is' %(d_max+1), V_sph(d_max+1)


list_x = [i for i in range(1, d_max+2)]
list_y = [V_sph(dim)  for dim in list_x]

pylab.plot(list_x, list_y, color='k', label='exact')
pylab.plot(list_x, data, color='r', label='sample')
pylab.yscale('log')
pylab.title('Volume of d-spheres')
pylab.legend(loc= 'best')
pylab.xlabel('$d$', fontsize=15)
pylab.ylabel('$V(d)$', fontsize=15)
pylab.savefig('plot-C_1.png')