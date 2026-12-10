#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue May 19 23:45:14 2026

@author: ramel
"""
import numpy as np

pi=np.pi
D=0.1
N=12
f=440e6
S=0.04

wl=3e8/f

A=15*((pi*D/wl)**2)*(N*S/wl)
G=10*np.log10(A)
print(A)
print(G)