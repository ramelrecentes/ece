#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun May 17 12:42:00 2026

@author: ramel
"""

import numpy as np

#frequency and distance 
f=5.6
d=2

#Transmit Power dBm 
Pt=20

#antenna gain
Gant=12

#cable and connector loss 
Lcable=1

#Sensitivity dBm 
Si=-90 

#Calculations 
FSL=92.45 + 20*np.log10(d)+20*np.log10(f)
EIRP=Pt+Gant-Lcable
IRL=EIRP-FSL 
RSL=IRL+Gant-Lcable
LM=RSL-Si

#Display results 
print("FSL=",np.round(FSL,2) ,"dB")
print("EIRP=",np.round(EIRP,2),"dBm")
print("IRL=",np.round(IRL,2),"dBm")
print("RSL=",np.round(RSL,2),"dBm")
print("Link Margin=",np.round(LM,2),"dB")