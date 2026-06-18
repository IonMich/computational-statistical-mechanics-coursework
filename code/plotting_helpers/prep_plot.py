# -*- coding: utf-8 -*-
"""
Created on Sat May 09 19:49:38 2015

@author: John
"""
import pylab

list_r = [0.1 * n for n in xrange (0, 121)]
pylab.plot(list_r, [prob_(n,beta) for n in list_r], c='red')
pylab.xlim(0.0, 12.0)
pylab.ylim(0.0,1.0)
pylab.show()