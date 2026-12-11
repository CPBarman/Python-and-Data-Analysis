#-------------------------------------------------------------------------------------------------#
# 
#-------------------------------------------------------------------------------------------------#

import numpy as np
from scipy import differentiate

def f(x):
    return x**2

result = differentiate.derivative(f, 3.0)

print("The derivative result is:", result.df)


#-------------------------------------------------------------------------------------------------#
# 
#-------------------------------------------------------------------------------------------------#

import numpy as np
from scipy import differentiate

def f(x):
    return x**3 + 2*x**2 + 5*x + 1

result = differentiate.derivative(f, 2.0)

print("The derivative result is:", result.df)
print("The estimated error is:", result.error)
print("Success:", result.success)


#-------------------------------------------------------------------------------------------------#
# 
#-------------------------------------------------------------------------------------------------#

import numpy as np
from scipy import differentiate

def f(x):
    return np.sin(x)
x = np.pi / 4

result = differentiate.derivative(f, x)

print("The derivative result is:", result.df)


