
#-------------------------------------------------------------------------------------------------#
# 
# \[ f(x) =\int_0^3 x^2 dx \]
# Output:
# The integral result is:  9.0
# The estimated error is:  1.0e-13
#-------------------------------------------------------------------------------------------------#

import numpy as np
from scipy import integrate

def f(x):
    return x**2

result, error = integrate.quad(f, 0,3)

print("The integral result is: ", result)
print("The estimated error is: ", error)


# Alternative method using lambda function

import numpy as np
from scipy import integrate

result, error = integrate.quad(lambda x: x**2, 0, 3)

print("The integral result is: ", result)
print("The estimated error is: ", error)


#-------------------------------------------------------------------------------------------------#
# 
# \[ f(x) = \int_0^{\pi} \sin(x) dx \]
# Output:
# The integral result is:  2.0
# The estimated error is:  2.2e-14
#-------------------------------------------------------------------------------------------------#

import numpy as np
from scipy import integrate

def f(x):
    return np.sin(x)

result, error = integrate.quad(f, 0, np.pi)

print("The integral result is: ", result)
print("The estimated error is: ", error)


# Alternative method using lambda function

import numpy as np
from scipy import integrate

result, error = integrate.quad(lambda x: np.sin(x), 0, np.pi)

print("The integral result is: ", result)
print("The estimated error is: ", error)


#-------------------------------------------------------------------------------------------------#
# 
# \[ f(x) = \int_0^{\infty} e^{-x} dx \]
# Output:
# The integral result is:  1.0
# The estimated error is:  1.1e-14
#-------------------------------------------------------------------------------------------------#

import numpy as np
from scipy import integrate 

def f(x):
    return np.exp(-x)
result, error = integrate.quad(f, 0, np.inf)

print("The integral result is: ", result)
print("The estimated error is: ", error)

# Alternative method using lambda function

import numpy as np 
from scipy import integrate

result, error = integrate.quad(lambda x: np.exp(-x), 0, np.inf)

print("The integral result is: ", result)
print("The estimated error is: ", error)



