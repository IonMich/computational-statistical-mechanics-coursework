# -*- coding: utf-8 -*-
"""
Created on Sun Mar 15 19:06:45 2015

@author: John
"""
import math, random, pylab

def rho_free(x, y, beta):    # free off-diagonal density matrix
    return math.exp(-(x - y) ** 2 / (2.0 * beta)) 
def read_file(filename):
    list_x = []
    list_y = []
    with open(filename) as f:
        for line in f:
            x, y = line.split()
            list_x.append(float(x))
            list_y.append(float(y))
    f.close()
    return list_x, list_y
def pi_quant(x): 
    return math.sqrt( math.tanh(beta/2.0) / math.pi)* math.exp(- x**2 * math.tanh(beta/2.0))
beta = 4.0
N = 10                                            # number of slices
dtau = beta / N
delta = 1.0                                       # maximum displacement on one slice
n_steps = 1000000                                  # number of Monte Carlo steps
x = [0.0] * N                                     # initial path
data=[]
for step in range(n_steps):
    k = random.randint(0, N - 1)                  # random slice
    knext, kprev = (k + 1) % N, (k - 1) % N       # next/previous slices
    x_new = x[k] + random.uniform(-delta, delta)  # new position at slice k
    old_weight  = (rho_free(x[knext], x[k], dtau) *
                   rho_free(x[k], x[kprev], dtau) *
                   math.exp(-0.5 * dtau * x[k] ** 2))
    new_weight  = (rho_free(x[knext], x_new, dtau) *
                   rho_free(x_new, x[kprev], dtau) *
                   math.exp(-0.5 * dtau * x_new ** 2))
    if random.uniform(0.0, 1.0) < new_weight / old_weight:
        x[k] = x_new
    if step % 10 == 0:
        data.append(x[0])
    
print x

x_r,y_r = read_file('data_harm_matrixsquaring_beta' + str(beta) + '.txt')

pylab.hist(data, 50, normed = 'True',label='Path Data')
x = [a / 10.0 for a in range(-100, 101)]
y_1 = [pi_quant(a) for a in x]
pylab.plot(x, y_1, c='red', linewidth=8.0, label='Exact Quantum')
pylab.plot(x_r,y_r, c='black', linewidth=3.0, label='Matrix Squaring')
pylab.legend(fontsize=11,loc='best')
pylab.title('Position Distribution for the Harmonic Potential \n and x[0] histogram for '+str(len(data))+' samples. T='+str(1/beta)+'', fontsize = 11)
pylab.xlabel('$x$', fontsize = 18)
pylab.ylabel('$\pi(x)$', fontsize = 18)
pylab.xlim(-2.0, 2.0)
pylab.savefig('plot_harmonic_quantum_classical.png')
pylab.show()
