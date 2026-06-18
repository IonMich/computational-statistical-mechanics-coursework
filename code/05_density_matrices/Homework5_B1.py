# -*- coding: utf-8 -*-
"""
Created on Sun Mar 15 17:02:13 2015

@author: John
"""

import math, numpy, pylab

# Free off-diagonal density matrix
def rho_free(x, xp, beta):
    return (math.exp(-(x - xp) ** 2 / (2.0 * beta)) /
            math.sqrt(2.0 * math.pi * beta))

# Harmonic density matrix in the Trotter approximation (returns the full matrix)
def rho_harmonic_trotter(grid, beta):
    return numpy.array([[rho_free(x, xp, beta) * \
                         numpy.exp(-0.5 * beta * 0.5 * (x ** 2 + xp ** 2)) \
                         for x in grid] for xp in grid])

def pi_quant(x): 
    return math.sqrt( math.tanh(beta/2.0) / math.pi)* math.exp(- x**2 * math.tanh(beta/2.0))


x_max = 5.0                              # the x range is [-x_max,+x_max]
nx = 500
dx = 2.0 * x_max / (nx - 1)
x = [i * dx for i in range(-(nx - 1) / 2, nx / 2 + 1)]
beta_tmp = 2.0 ** (-8)                   # initial value of beta (power of 2)
beta     = 2.0 ** 2                     # actual value of beta (power of 2)
rho = rho_harmonic_trotter(x, beta_tmp)  # density matrix at initial beta
#convolution
while beta_tmp < beta:
    rho = numpy.dot(rho, rho)
    rho *= dx
    beta_tmp *= 2.0
    print 'beta: %s -> %s' % (beta_tmp / 2.0, beta_tmp)
    
# pi of x
Z = sum(rho[j, j] for j in range(nx + 1)) * dx
pi_of_x = [rho[j, j] / Z for j in range(nx + 1)]
f = open('data_harm_matrixsquaring_beta' + str(beta) + '.txt', 'w')
for j in range(nx + 1):
    f.write(str(x[j]) + ' ' + str(rho[j, j] / Z) + '\n')
f.close()
# plot
y_1 = [pi_quant(a) for a in x]
pylab.plot(x, y_1, c='red', linewidth=8.0, label='Exact Curve')
pylab.plot(x, pi_of_x, c='black', linewidth=3.0, label='Matrix Squaring')
pylab.legend(fontsize=11,loc='best')
pylab.title('Position Distribution for theHarmonic Potential. \n T='+str(1/beta)+'  beta='+str(beta)+'', fontsize = 13)
pylab.xlabel('$x$', fontsize = 18)
pylab.ylabel('$\pi(x)$', fontsize = 18)
pylab.savefig('plot_harmonic_quantum_matrix.png')
pylab.show()