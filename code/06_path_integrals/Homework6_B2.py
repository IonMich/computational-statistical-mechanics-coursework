# -*- coding: utf-8 -*-
"""
Created on Sun Mar 22 02:06:13 2015

@author: John
"""

import math as m, random, pylab

def rho_free(x, y, beta):
    return m.exp(-(x - y) ** 2 / (2.0 * beta))

def levy_harmonic_path(xstart, xend, dtau, N):
    x = [xstart]
    for k in range(1, N):
        dtau_prime = (N - k) * dtau
        Ups1 = 1.0 / m.tanh(dtau) + \
               1.0 / m.tanh(dtau_prime)
        Ups2 = x[k - 1] / m.sinh(dtau) + \
               xend / m.sinh(dtau_prime)
        x.append(random.gauss(Ups2 / Ups1, \
               1.0 / m.sqrt(Ups1)))
    return x

beta = 20.0
N = 80
Ncut = N/2           #it remains integer even if N is odd
dtau = beta / N
delta = 1.0
n_steps = 1000000
x = [5.0] * N
data = []

for step in range(n_steps):
    x = levy_harmonic_path(x[0], x[0], dtau, N)
    x = x[Ncut:] + x[:Ncut]
    k = random.randint(0, N - 1)
    data.append(x[k])

f = open('final_path_config_beta' + str(beta) + '.txt', 'w')
for j in range(N):
    f.write(str(j) + ' ' + str(x[j]) + '\n')
f.close()

pylab.hist(data, normed=True, bins=100, label='QLevy')
list_x = [0.1 * a for a in range (-30, 31)]
list_y = [m.sqrt(m.tanh(beta / 2.0)) / m.sqrt(m.pi) * \
          m.exp(-xi ** 2 * m.tanh(beta / 2.0)) for xi in list_x]
pylab.plot(list_x, list_y, label='analytic')
pylab.legend()
pylab.xlabel('$x$')
pylab.ylabel('$\\pi(x)$ (normalized)')
pylab.title('levy_harmonic_path \n (beta=%s, N=%i, n_steps= %i)' % (beta, N,n_steps))
pylab.xlim(-2, 2)
pylab.savefig('plot_B2_beta%s.png' % beta)
pylab.show()

im_time=[ i * beta/N for i in range(N)]
pylab.plot(x , im_time, label='final path')
pylab.legend(loc='best')
pylab.xlabel('x')
pylab.ylabel('Imaginary Time')
pylab.title('Final Path Configuration')
pylab.xlim( min(x)-1, max(x)+1)
pylab.savefig('final_path_harmonic.png')
pylab.show()