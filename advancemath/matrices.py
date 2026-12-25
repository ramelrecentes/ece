#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Dec  9 21:08:40 2026

@author: ramel
"""

#We an use numpy package to assign matrices
#import numpy
import numpy as np


#Use ndarray 

A=np.array([[1,2],[4,5]])

print(A)
print(type(A))

#multiply with ascalar
B=3*A
print(B) 

#now declare another two matrices


B=np.array([[1,2,-3],[-2,5,1],[1,4,2]])
C=np.array([[5,2,-1],[-4,3,2],[2,1,-3]])

print(B)
print(C)

#we add matrices
D1=B+C
print(D1)

#matrix subtraction 
D2=B-C
print(D2)


#matrix multiplication, using f string ,\n return key
M=np.matmul(B,C)
print(f"M= \n {M}")

# Checkpoint 1
# Try multilyng A and B
# Try this new Matrix

# A1=np.array([[1,2,-3],[4,5,1]])

# Try this
# M1=np.matmul(A1,B)

#print(M1)

#Solving the determinant 
det_B=np.linalg.det(B)
print(f"determinant of B= {det_B}")

# Checkpoint 2 
#Try getting the determinant of A1
# Why do you get the result? 

#Solving for the inverse
I=np.linalg.inv(B)
print(f"B^-1=\n {B}")

#Transpose of a Matrix
A1=np.transpose(A)
print(f"A^T= \n {A1}")

#eigenvalues and eigenvector
eigenvalues, eigenvectors = np.linalg.eig(A)
print("Eigenvalues of A :", eigenvalues)
print("Eigenvectors of A :\n", eigenvectors)

# Checkpoint 3 
#Present your all the results to your instructor 



