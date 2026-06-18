# -*- coding: utf-8 -*-
"""
Created on Sun Mar 22 00:22:38 2015

@author: John
"""

import math as m, random, pylab

def rho_free(x, y, beta):
    return m.exp(-(x - y) ** 2 / (2.0 * beta))

beta = 20.0
N = 80
dtau = beta / N
delta = 1.0
n_steps = 40000
x = [5.0] * N
data = []
for step in range(n_steps):
    k = random.randint(0, N - 1)
    knext, kprev = (k + 1) % N, (k - 1) % N
    x_new = x[k] + random.uniform(-delta, delta)
    old_weight  = (rho_free(x[knext], x[k], dtau) *
                   rho_free(x[k], x[kprev], dtau) *
                   m.exp(-0.5 * dtau * x[k] ** 2))
    new_weight  = (rho_free(x[knext], x_new, dtau) *
                   rho_free(x_new, x[kprev], dtau) *
                   m.exp(-0.5 * dtau * x_new ** 2))
    if random.uniform(0.0, 1.0) < new_weight / old_weight:
        x[k] = x_new
    if step % N == 0:
        k = random.randint(0, N - 1)
        data.append(x[k])

f = open('final_path_config_beta' + str(beta) + '.txt', 'w')
for j in range(N):
    f.write(str(j) + ' ' + str(x[j]) + '\n')
f.close()

pylab.hist(data, normed=True, bins=100, label='QMC')
list_x = [0.1 * a for a in range (-30, 31)]
list_y = [m.sqrt(m.tanh(beta / 2.0)) / m.sqrt(m.pi) * \
          m.exp(-xi ** 2 * m.tanh(beta / 2.0)) for xi in list_x]
pylab.plot(list_x, list_y, label='analytic')
pylab.legend()
pylab.xlabel('$x$')
pylab.ylabel('$\\pi(x)$ (normalized)')
pylab.title('naive_harmonic_path (beta=%s, N=%i)' % (beta, N))
pylab.xlim(-2, 2)
pylab.savefig('plot_B1_beta%s.png' % beta)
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
