# -*- coding: utf-8 -*-
"""
Created on Sat Mar 28 19:35:57 2015

@author: John
"""

# -*- coding: utf-8 -*-
"""
Created on Sat Mar 28 18:31:41 2015

@author: John
"""

import math, random, pylab

def levy_harmonic_path(k):
    x = [random.gauss(0.0, 1.0 / math.sqrt(2.0 * math.tanh(k * beta / 2.0)))]
    if k == 2:
        Ups1 = 2.0 / math.tanh(beta)
        Ups2 = 2.0 * x[0] / math.sinh(beta)
        x.append(random.gauss(Ups2 / Ups1, 1.0 / math.sqrt(Ups1)))
    return x[:]

def rho_harm_1d(x, xp, beta):
    Upsilon_1 = (x + xp) ** 2 / 4.0 * math.tanh(beta / 2.0)
    Upsilon_2 = (x - xp) ** 2 / 4.0 / math.tanh(beta / 2.0)
    return math.exp(- Upsilon_1 - Upsilon_2)
    
def z(beta):
    return 1.0 / (1.0 - math.exp(- beta))

def pi_two_bosons(x, beta):
    pi_x_1 = math.sqrt(math.tanh(beta / 2.0)) / math.sqrt(math.pi) *\
             math.exp(-x ** 2 * math.tanh(beta / 2.0))
    pi_x_2 = math.sqrt(math.tanh(beta)) / math.sqrt(math.pi) *\
             math.exp(-x ** 2 * math.tanh(beta))
    weight_1 = z(beta) ** 2 / (z(beta) ** 2 + z(2.0 * beta))
    weight_2 = z(2.0 * beta) / (z(beta) ** 2 + z(2.0 * beta))
    pi_x = pi_x_1 * weight_1 + pi_x_2 * weight_2
    return pi_x

list_beta = [0.1*(i+1.0) for i in range(50)]
nsteps = 1000
prob_two_cycle=[]
prob_one_cycle=[]

for beta in list_beta:
    low = levy_harmonic_path(2)
    high = low[:]
    data = []
    N_one=0
    N_two=0
    for step in xrange(nsteps):
        # move 1
        if low[0] == high[0]:
            k = random.choice([0, 1])
            low[k] = levy_harmonic_path(1)[0]
            high[k] = low[k]
            N_two +=1
        else:
            low[0], low[1] = levy_harmonic_path(2)
            high[1] = low[0]
            high[0] = low[1]
            N_one +=1
        data += low[:]
        # move 2
        weight_old = (rho_harm_1d(low[0], high[0], beta) *
                      rho_harm_1d(low[1], high[1], beta))
        weight_new = (rho_harm_1d(low[0], high[1], beta) *
                      rho_harm_1d(low[1], high[0], beta))
        if random.uniform(0.0, 1.0) < weight_new / weight_old:
            high[0], high[1] = high[1], high[0]
    prob_one_cycle.append(N_one/(1.0*nsteps))
    prob_two_cycle.append(N_two/(1.0*nsteps))
    
pylab.hist(data, normed=True, bins=20, label='Combined')
list_x = [0.1 * a for a in range (-30, 31)]
pylab.plot(list_x, [pi_two_bosons(a,beta) for a in list_x], c='red', linewidth=1.0, label='$\pi(x)$')
pylab.legend(loc='best')
pylab.xlabel('$x$')
pylab.ylabel('$\\pi(x)$ (normalized)')
pylab.title('Position Histogram , Two Bosons \n 1D Harmonic (beta=%s, nsteps= %i)' % (beta,nsteps))
pylab.xlim(-2.0, 2.0)
pylab.ylim(0.0,0.6)
pylab.savefig('plot_7A2_beta%s.png' % beta)
pylab.show()

fract_two_cycle = [z(beta) ** 2 / (z(beta) ** 2 + z(2.0 * beta)) for beta in list_beta]
fract_one_cycle = [z(2.0 * beta) / (z(beta) ** 2 + z(2.0 * beta)) for beta in list_beta]

pylab.plot(list_beta,fract_two_cycle,'b',linewidth=2.0,label='Two Cycles-Exact')
pylab.plot(list_beta,prob_two_cycle,'c*',markersize=6.0,linestyle='None',label='Two Cycles-Data')
pylab.plot(list_beta,fract_one_cycle,'r',linewidth=2.0,label='One Cycle-Exact')
pylab.plot(list_beta,prob_one_cycle,'m*',markersize=6.0,linestyle='None',label='One Cycle-Data')
pylab.legend(loc='best')
pylab.xlabel('$x$')
pylab.ylabel('$\\pi(x)$ (normalized)')
pylab.title('Two Bosonic Particles , nsteps= '+str(nsteps)+' \n 1D Harmonic Potential , No interactions')
pylab.xlim(0.0, 5.0)
pylab.ylim(0.0,1.0)
pylab.savefig('plot_7A2_cycles.png')
pylab.show()