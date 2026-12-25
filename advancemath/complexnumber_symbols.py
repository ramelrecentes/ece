

import sympy as sp 

x,y=sp.symbols('x y')

z=x+sp.I*y 
print(z)


x1,x2,y1,y2=sp.symbols('x1 x2 y1 y2') 

z1=x1+sp.I*y1 
z2=x2+sp.I*y2 

z=z1+z2 
print(z)

w=z1*z2
print(w)

w2=sp.expand(w)
print(w2)