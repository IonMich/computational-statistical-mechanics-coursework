# -*- coding: utf-8 -*-
"""
Created on Sat May 09 19:49:37 2015

@author: John
"""
#hexbin

import pylab


pylab.hexbin(samples_x, samples_y, gridsize=50, bins=100)
pylab.axis([-1.0, 1.0, -1.0, 1.0])
pylab.axis('scaled')
cb = pylab.colorbar()
pylab.xlabel('x')
pylab.ylabel('y')
pylab.title('title')
pylab.show()