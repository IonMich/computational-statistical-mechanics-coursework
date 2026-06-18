# -*- coding: utf-8 -*-
"""
Created on Sun Mar 22 04:27:39 2015

@author: John
"""

import math as m, random, pylab

def V(x, cubic, quartic):
    pot = x ** 2 / 2.0 + cubic * x ** 3 + quartic * x ** 4
    return pot

def levy_free_path(xstart, xend, dtau, N):
    x = [xstart]
    for k in range(1, N):
        dtau_prime = (N - k) * dtau
        x_mean = (dtau_prime * x[k - 1] + dtau * xend) / \
                 (dtau + dtau_prime)
        sigma = m.sqrt(1.0 / (1.0 / dtau + 1.0 / dtau_prime))
        x.append(random.gauss(x_mean, sigma))
    return x
    
def Trotter_weight(x,cubic,quartic):
    return m.exp(sum(-V(a, cubic, quartic) * dtau for a in x))

#def rho_free(x, y, beta):
#    return m.exp(-(x - y) ** 2 / (2.0 * beta))
#
#def levy_harmonic_path(xstart, xend, dtau, N):
#    x = [xstart]
#    for k in range(1, N):
#        dtau_prime = (N - k) * dtau
#        Ups1 = 1.0 / m.tanh(dtau) + \
#               1.0 / m.tanh(dtau_prime)
#        Ups2 = x[k - 1] / m.sinh(dtau) + \
#               xend / m.sinh(dtau_prime)
#        x.append(random.gauss(Ups2 / Ups1, \
#               1.0 / m.sqrt(Ups1)))
#    return x


quartic=1.0
cubic=-quartic
beta = 20.0
N = 100
Ncut = N/(5 + 3*int(quartic)) +int(quartic)        #it remains integer even if N is odd
dtau = beta / N
delta = 1.0
n_steps = 300000
x = [2.0]*N
data = []
weight_old= Trotter_weight(x,cubic,quartic)
acc=0.0

for step in range(n_steps):
    x_new = levy_free_path(x[0], x[Ncut], dtau, Ncut) + x[Ncut:]
    weight_new= Trotter_weight(x_new,cubic,quartic)
    if random.uniform(0.0, 1.0) < weight_new / weight_old:
        x = x_new[:]
        weight_old=weight_new 
        acc+=1
    x = x[1:] + x[:1]
    k = random.randint(0, N - 1)
    data.append(x[k])
 

pylab.hist(data, normed=True, bins=100, label='QLevy')
list_x = [0.1 * a for a in range (-30, 31)]
#list_y = [m.sqrt(m.tanh(beta / 2.0)) / m.sqrt(m.pi) * \
#          m.exp(-xi ** 2 * m.tanh(beta / 2.0)) for xi in list_x]
#pylab.plot(list_x, list_y, label='analytic')
pylab.plot(list_x, [V(a,cubic,quartic) for a in list_x], c='red', linewidth=5.0, label='Anharmonic \n Potential')
pylab.legend(loc='best')
pylab.xlabel('$x$')
pylab.ylabel('$\\pi(x)$ (normalized)')
pylab.title('Levy Constraction_anharmonic_potential \n (beta=%s, N=%i, n_steps= %i, quartic= %s)' % (beta, N,n_steps,quartic))
pylab.xlim(-2.0, 2.0)
pylab.ylim(0.0,0.8)
pylab.savefig('plot_C1_beta%s.png' % beta)
pylab.show()

print 'the acceptance rate is', acc/n_steps