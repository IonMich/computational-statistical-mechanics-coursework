# -*- coding: utf-8 -*-
"""
Created on Sun Mar 15 21:27:15 2015

@author: John
"""

import math, random, pylab

# potential
def V(x,cubic,quartic):
        return x ** 2 / 2.0 + cubic * x ** 3 + quartic * x ** 4
        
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

beta = 4.0
N = 16                                       # number of slices
dtau = beta / N
delta = 1.0                                  # maximum displacement on one slice
n_steps = 5000000                             # number of Monte Carlo steps
x = [0.0] * N                                # initial path
data=[]
quartic = 1.0
cubic = -quartic

for step in range(n_steps):
    k = random.randint(0, N - 1)                  # random slice
    knext, kprev = (k + 1) % N, (k - 1) % N       # next/previous slices
    x_new = x[k] + random.uniform(-delta, delta)  # new position at slice k
    old_weight  = (rho_free(x[knext], x[k], dtau) *
                   rho_free(x[k], x[kprev], dtau) *
                   math.exp(- dtau * V(x[k],cubic,quartic)))
    new_weight  = (rho_free(x[knext], x_new, dtau) *
                   rho_free(x_new, x[kprev], dtau) *
                   math.exp(- dtau * V(x_new,cubic,quartic)))
    if random.uniform(0.0, 1.0) < new_weight / old_weight:
        x[k] = x_new
    if step % 16 == 0:                       #each slice at a different step
        data.append(x[0])
    if step % 16 == 1:
        data.append(x[1])
    if step % 16 == 2:
        data.append(x[2])
    if step % 16 == 3:
        data.append(x[3])
    if step % 16 == 4:
        data.append(x[4])
    if step % 16 == 5:
        data.append(x[5])
    if step % 16 == 6:
        data.append(x[6])
    if step % 16 == 7:
        data.append(x[7])
    if step % 16 == 8:
        data.append(x[8])
    if step % 16 == 9:
        data.append(x[9])
    if step % 16 == 10:
        data.append(x[10])
    if step % 16 == 11:
        data.append(x[11])
    if step % 16 == 12:
        data.append(x[12])
    if step % 16 == 13:
        data.append(x[13])
    if step % 16 == 14:
        data.append(x[14])
    if step % 16 == 15:
        data.append(x[15])
    
print x

x_r,y_r = read_file('data_anharm_matrixsquaring_beta' + str(beta) + '.txt')

pylab.hist(data, 50, normed = 'True',label='Path Data')
x = [a / 10.0 for a in range(-100, 101)]
pylab.plot(x, [V(a,cubic,quartic) for a in x], c='red', linewidth=5.0, label='Potential')
pylab.plot(x_r,y_r, c='black', linewidth=3.0, label='Matrix Squaring')
pylab.legend(fontsize=11,loc='best')
pylab.title('Anarmonic Potential - Histogram for '+str(len(data))+' samples \n T='+str(1/beta)+' beta='+str(beta)+' cubic='+str(cubic)+' quartic='+str(quartic)+'', fontsize = 11)
pylab.xlabel('$x$', fontsize = 18)
pylab.ylabel('$\pi(x)$', fontsize = 18)
pylab.xlim(-1.8, 1.8)
pylab.ylim(0.0,0.8)
pylab.savefig('plot_harmonic_quantum_classical.png')
pylab.show()