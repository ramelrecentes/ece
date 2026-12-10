#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri May 22 18:33:35 2026

@author: ramel
"""

import numpy as np 

pi=np.pi
NA=0.244
wl=1320e-9
a=15e-6 

V=(2*pi*a*NA)/wl 

M=np.round(0.5*(V**2),0)

print("V number=",V)
print("modes=",M)