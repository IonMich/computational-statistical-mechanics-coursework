# -*- coding: utf-8 -*-
"""
Created on Sun Mar 15 22:22:19 2015

@author: John
"""

import math, numpy

def Energy_pert(n, cubic, quartic):
    return n + 0.5 - 15.0 / 4.0 * cubic **2 * (n ** 2 + n + 11.0 / 30.0) \
         + 3.0 / 2.0 * quartic * (n ** 2 + n + 1.0 / 2.0)

def Z_pert(cubic, quartic, beta, n_max):
    Z = sum(math.exp(-beta * Energy_pert(n, cubic, quartic)) for n in range(n_max + 1))
    return Z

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


for quartic in [0.001,0.01,0.1,0.2,0.3,0.4,0.5]:
    x_max = 5.0                              # the x range is [-x_max,+x_max]
    nx = 500
    dx = 2.0 * x_max / (nx - 1)
    x = [i * dx for i in range(-(nx - 1) / 2, nx / 2 + 1)]
    beta_tmp = 2.0 ** (-8)                   # initial value of beta (power of 2)
    beta     = 2.0 ** 1                     # actual value of beta (power of 2)
    cubic=-quartic
    rho = rho_anharmonic_trotter(x, beta_tmp,cubic,quartic)  # density matrix at initial beta
    #convolution
    while beta_tmp < beta:
        rho = numpy.dot(rho, rho)
        rho *= dx
        beta_tmp *= 2.0
    Z = sum(rho[j, j] for j in range(nx + 1)) * dx
    Z_per= Z_pert(cubic,quartic,beta,30)
    print quartic, Z , Z_per 