#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun May 17 12:13:55 2026

@author: ramel
"""
import numpy as np

Pt=150
r=1000

def calculate_em_fields(Pt,r):
    pd=Pt/(4*np.pi*r**2)
    e=(np.sqrt(30*Pt))/(r)
    
    return pd,e 
    
em_values=calculate_em_fields(Pt,r)

print(em_values[0], "W/m^2")


print(em_values[1], "V/m")
