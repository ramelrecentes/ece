#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Dec  2 23:57:49 2026

@author: ramel
"""

#This scripts plots a complex number into the complex plane 

import numpy as np
import matplotlib.pyplot as plt


#user inputs 
#the complex number to plot 
z1=1+2j

#plot range 
L=4

#extract real and imaginary components 
x=np.real(z1)
y=np.imag(z1)



#plot the location of z as a point on the complex plane
plt.scatter(x,y,marker="o",color="blue")

#add gridlines 
plt.grid(True,linestyle="--",alpha=1)

#set the axes dimensions  
plt.xlim(-L,L)
plt.ylim(-L,L)

#set the ticks 
plt.xticks(np.arange(-L,L+1,1))
plt.yticks(np.arange(-L,L+1,1))

#emphasize the real ang imaginary axes 
plt.axhline(0, color="black", linewidth=1)
plt.axvline(0, color="black", linewidth=1)

#Add axis labels and title
plt.xlabel('Real')
plt.ylabel('Imaginary')
plt.title('Complex Plane')


#add a label 
plt.text(x+0.1,y+0.1,"z1")

plt.show()