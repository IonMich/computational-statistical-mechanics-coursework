# -*- coding: utf-8 -*-
"""
Created on Sat May 09 19:49:37 2015

@author: John
"""

#histogram

import pylab

pylab.hist(data_r, normed=True, bins=120, label='Boson Distances')
pylab.xlim(0.0, 12.0)
pylab.ylim(0.0,1.0)
pylab.show()