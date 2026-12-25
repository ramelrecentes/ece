

import sympy as sp

k,v=sp.symbols('k v')

A=sp.Matrix([[2,3,k],[1,-1,4],[v,3,5]])

print(A)

#determinant 
det_A=sp.Matrix.det(A)
print(f"Determinant of A = {det_A}")

#alternative 
a1=A.det()
print(f"Determinant of A = {a1}")
             
#matrix transpose 
A_t=A.transpose()
print(f"Transpose of A = {A_t}")


#matrix inverse 
inv_A=A.inv()
print(f"Inverse of A = {inv_A}")

