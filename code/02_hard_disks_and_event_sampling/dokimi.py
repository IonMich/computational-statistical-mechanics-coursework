# -*- coding: utf-8 -*-
"""
Created on Sun Mar 01 16:39:51 2015

@author: John
"""

import pylab

def show_conf(L, sigma, title, fname):
    pylab.axes()
    for [x, y] in L:
        for ix in range(-1, 2):
            for iy in range(-1, 2):
                cir = pylab.Circle((x + ix, y + iy), radius=sigma,  fc='r')
                pylab.gca().add_patch(cir)
    pylab.axis('scaled')
    pylab.title(title)
    pylab.axis([-2.0, 3.0, -2.0, 3.0])
    pylab.savefig(fname)
    pylab.show()
    pylab.close()

L = [[0.19, 0.19]]
sigma = 0.4
show_conf(L, sigma, 'noononkk', 'one_disk.png')