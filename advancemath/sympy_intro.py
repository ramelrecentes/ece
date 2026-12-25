
import sympy as sp 

x = sp.Symbol('x')


#polynomial expansion 
y=(x+1)*(x+2)*(x+3) 
y_expanded=sp.expand(y)

print(f"y={y}")
print(f"y_expanded={y_expanded}")


#factoring 
y1=x**2+3*x+2
y_factored=sp.factor(y1)
print(f"y={y1}")
print(f"y_factored={y_factored}")



#simplification 
y2=(x**2+3*x+2)/(x+1)
y_simplified=sp.simplify(y2)

print(f"y={y2}")
print(f"y_simplified = {y_simplified}")


#assign more than one symbol 
[x,t]= sp.symbols('x t')
y3=2*x + (3*t)
print(f"y={y3}") 



