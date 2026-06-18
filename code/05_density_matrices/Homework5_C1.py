# -*- coding: utf-8 -*-
"""
Created on Sun Mar 15 20:19:34 2015

@author: John
"""

import math, numpy, pylab

# Free off-diagonal density matrix
def rho_free(x, xp, beta):
    return (math.exp(-(x - xp) ** 2 / (2.0 * beta)) /
            math.sqrt(2.0 * math.pi * beta))
# Harmonic density matrix in the Trotter approximation (returns the full matrix)
def rho_anharmonic_trotter(grid, beta,cubic,quartic):
    def V(x,cubic,quartic):
        return x ** 2 / 2.0 + cubic * x ** 3 + quartic * x ** 4
    return numpy.array([[rho_free(x, xp, beta) * \
                         numpy.exp(-0.5 * beta * (V(x, cubic, quartic) + V(xp, cubic, quartic))) \
                         for x in grid] for xp in grid])

def pi_quant(x): 
    return math.sqrt( math.tanh(beta/2.0) / math.pi)* math.exp(- x**2 * math.tanh(beta/2.0))


x_max = 5.0                              # the x range is [-x_max,+x_max]
nx = 500
dx = 2.0 * x_max / (nx - 1)
x = [i * dx for i in range(-(nx - 1) / 2, nx / 2 + 1)]
beta_tmp = 2.0 ** (-8)                   # initial value of beta (power of 2)
beta     = 2.0 ** 2                     # actual value of beta (power of 2)
quartic= 1.0
cubic=-quartic
rho = rho_anharmonic_trotter(x, beta_tmp,cubic,quartic)  # density matrix at initial beta
#convolution
while beta_tmp < beta:
    rho = numpy.dot(rho, rho)
    rho *= dx
    beta_tmp *= 2.0
    print 'beta: %s -> %s' % (beta_tmp / 2.0, beta_tmp)
    
# pi of x
Z = sum(rho[j, j] for j in range(nx + 1)) * dx
pi_of_x = [rho[j, j] / Z for j in range(nx + 1)]
f = open('data_anharm_matrixsquaring_beta' + str(beta) + '.txt', 'w')
for j in range(nx + 1):
    f.write(str(x[j]) + ' ' + str(rho[j, j] / Z) + '\n')
f.close()
# plot
y_1 = [pi_quant(a) for a in x]
pylab.plot(x, y_1, c='red', linewidth=8.0, label='Harmonic Curve')
pylab.plot(x, pi_of_x, c='black', linewidth=3.0, label='Matrix Squaring \n Anharmonic')
pylab.plot(x, [a ** 2 / 2.0 + cubic * a ** 3 + quartic * a ** 4 for a in x], c='blue', linewidth=3.0, label='Potential')
pylab.legend(fontsize=11,loc='best')
pylab.title('Position Distribution for the Anharmonic Potential. \n T='+str(1/beta)+'  beta='+str(beta)+' Quartic Term='+str(quartic)+'', fontsize = 13)
pylab.xlabel('$x$', fontsize = 18)
pylab.ylabel('$\pi(x)$', fontsize = 18)
pylab.xlim(-2.0,2.0)
pylab.ylim(0.0, 1.0)
pylab.savefig('plot_harmonic_quantum_matrix.png')
pylab.show()