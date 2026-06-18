# -*- coding: utf-8 -*-
"""
Created on Sun Apr 12 01:38:22 2015

@author: John
"""

import random, math, pylab

def prob(x,x0_1,x0_2):
    s1 = math.exp(-(x -x0_1) ** 2 / 0.72)
    s2 = math.exp(-(x -x0_2) ** 2 / 0.08)
    return (s1 + 2.0 * s2)

deltapol = [1.0,1.015,1.03,1.04,1.05,1.06,1.07,1.09,1.585]
nsteps = 2000000

for delta in deltapol:
    acc_tot = 0
    acc_tmp=0
    x = 0.5
    x01 = 0.0
    x02 = 1.5
    x_av = 0.0
    data2=[]
    deldata=[]
    for step in xrange(nsteps):
        xnew = x + random.uniform(-delta, delta)
        if random.uniform(0.0, 1.0) < prob(xnew,x01,x02) / prob(x,x01,x02):
            x = xnew
            acc_tot += 1
            acc_tmp += 1
        if (step+1) % 100 == 0:
            if acc_tmp > 60:
                delta *=1.1
            elif acc_tmp < 40:
                delta /=1.1
            deldata.append(delta)
            acc_tmp=0
        data2.append(x)
        x_av += x
    print 'global acceptance ratio:', acc_tot / float(nsteps)
    print '<x> =', x_av / float(nsteps)
    pylab.figure(1)
    pylab.hist(deldata,normed=True,bins=2000)

pylab.xlim(0.5,1.8)
pylab.ylabel('frequency')
pylab.xlabel('delta')
pylab.savefig('deltas'+str(len(deltapol))+'_'+str(x01)+'_'+str(x02)+'.png')  
pylab.title('Distribution of delta') 
pylab.show()


pylab.figure(2)
xs=[-5.0+a*0.01 for a in range(2000) ]
exact=[prob(k,x01,x02)/math.sqrt(2.0 * math.pi) for k in xs]
pylab.hist(data2,bins=100,normed='True',label='data')
pylab.plot(xs,exact,'r',linewidth=3.0, label='exact')
pylab.xlim(-3.0,2.5)
pylab.ylabel('$\pi(x)$',fontsize=14)
pylab.xlabel('$x$', fontsize=14)
pylab.legend(loc='best')
pylab.title('Histogram - Exact Distribution')
pylab.savefig('plotHW9A1'+str(x01)+'.png')
pylab.show()
