# -*- coding: utf-8 -*-
"""
Created on Sun Mar 15 03:17:23 2015

@author: John
"""

import random, math, pylab


def psi_n_square(x, n):
    if n == -1:
        return 0.0
    else:
        psi = [math.exp(-x ** 2 / 2.0) / math.pi ** 0.25]
        psi.append(math.sqrt(2.0) * x * psi[0])
        for k in range(2, n + 1):
            psi.append(math.sqrt(2.0 / k) * x * psi[k - 1] -
                       math.sqrt((k - 1.0) / k) * psi[k - 2])
        return psi[n] ** 2

def pi_quant(x): 
    return math.sqrt( math.tanh(beta/2.0) / math.pi)* math.exp(- x**2 * math.tanh(beta/2.0))
x = 0.01
delta = 1.0
add=[-1,0,1]
data = []
n=1
beta=1.0
for k in range(50000):
    x_new = x + random.uniform(-delta, delta)
    if random.uniform(0.0, 1.0) <  \
         (psi_n_square(x_new,n)/psi_n_square(x,n)): 
        x = x_new 
    data.append(x)
    m=n+random.choice(add)
    if random.uniform(0.0, 1.0) <  \
        psi_n_square(x,m) / psi_n_square(x,n) * math.exp(-beta*(m-n)): 
        n=m

pylab.hist(data, 50, normed = 'True',label='Markov Chain Data')
x = [a / 10.0 for a in range(-100, 101)]
y_1 = [pi_quant(a) for a in x]
y_2 = [math.sqrt(beta/ (2.0* math.pi))* math.exp(- beta* a**2/ 2.0) for a in x]
pylab.plot(x, y_1, c='red', linewidth=3.0, label='Quantum Curve')
pylab.plot(x, y_2, c='black', linewidth=1.5, label='Classical Curve')
pylab.legend(fontsize=11,loc='best')
pylab.title('Position Distribution for the Harmonic Potential \n and histogram for '+str(len(data))+' samples. T='+str(1/beta)+'', fontsize = 11)
pylab.xlabel('$x$', fontsize = 18)
pylab.ylabel('$\pi(x)$', fontsize = 18)
pylab.savefig('plot_harmonic_quantum_classical.png')
pylab.show()