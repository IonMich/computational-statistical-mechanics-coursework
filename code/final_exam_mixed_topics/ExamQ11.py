# -*- coding: utf-8 -*-
"""
Created on Sat May 09 22:35:09 2015

@author: John
"""

import random, math

def energy(S):
    E = S[0] * S[1] - S[1] * S[2] + S[2] * S[3] + S[3] * S[4] - S[4] * S[0]
    return E

L = 5
S = [1] * L
beta = 150.0
nsteps = 100000
n_acc=0.0
gs1=0
gs2=0
gs3=0
gs4=0
gs5=0
gs6=0
gs7=0
gs8=0
gs9=0
gs10=0

for step in range(nsteps):
    k = random.randint(0, L - 1)
    S_new = S[:k] + [-S[k]] + S[k + 1:]
    delta_E = energy(S_new) - energy(S)
    if random.uniform(0.0, 1.0) < math.exp(-beta * delta_E):
        S = S_new[:]
    if S == [-1, -1, -1, 1, -1]:
        gs1+=1
    elif S == [-1, 1, -1, 1, -1]:
        gs2+=1
    elif S == [-1, 1, 1, -1, -1]:
        gs3+=1           
    elif S == [-1, 1, 1, -1, 1]: 
        gs4+=1
    elif S == [-1, 1, 1, 1, -1]: 
        gs5+=1
    elif S == [1, -1, -1, -1, 1]:
        gs6+=1
    elif S == [1, -1, -1, 1, -1]:
        gs7+=1
    elif S == [1, -1, -1, 1, 1]:
        gs8+=1
    elif S == [1, -1, 1, -1, 1]:
        gs9+=1
    elif S == [1, 1, 1, -1, 1]:
        gs10+=1
            
print gs1/float(nsteps) 
print gs2/float(nsteps)
print gs3/float(nsteps) 
print gs4/float(nsteps)
print gs5/float(nsteps) 
print gs6/float(nsteps)
print gs7/float(nsteps)
print gs8/float(nsteps)
print gs9/float(nsteps)
print gs10/float(nsteps)
    
