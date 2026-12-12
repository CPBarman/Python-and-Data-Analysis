#--------------------------------------------------#
# Structure-1: Visualizing Different Vector Directions
#--------------------------------------------------#

import matplotlib.pyplot as plt
import numpy as np

X = np.zeros(6)
Y = np.zeros(6)
Z = np.zeros(6)

U = np.array([1, 0, 0, -1, 1, 1])
V = np.array([0, 1, 0, 0, 1, -1])
W = np.array([0, 0, 1, 0, 1, 1])

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.quiver(
    X, Y, Z,
    U, V, W,
    color='blue',
    length=2
)

ax.set_xlabel('X-axis')
ax.set_ylabel('Y-axis')
ax.set_zlabel('Z-axis')
ax.set_title('Different Vector Directions')

plt.show()


#--------------------------------------------------#
# Structure-2: 3D Electric Field Visualization
#--------------------------------------------------#

import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(-2, 2, 5)
y = np.linspace(-2, 2, 5)
z = np.linspace(-2, 2, 5)

X, Y, Z = np.meshgrid(x, y, z)

R = np.sqrt(X**2 + Y**2 + Z**2)

R[R == 0] = np.inf

U = X / R**3
V = Y / R**3
W = Z / R**3

fig = plt.figure()

ax = fig.add_subplot(111, projection='3d')

ax.quiver(
    X, Y, Z,
    U, V, W,
    color='red',
    length=0.4,
    normalize=True
)

ax.scatter(
    [0], [0], [0],
    color='black',
    s=100
)

ax.set_xlabel('X-axis')
ax.set_ylabel('Y-axis')
ax.set_zlabel('Z-axis')

ax.set_title('Electric Field of a Positive Charge')

plt.show()



#--------------------------------------------------#
# Structure-3: 3D Magnetic Dipole Field
#--------------------------------------------------#

import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(-2, 2, 7)
y = np.linspace(-2, 2, 7)
z = np.linspace(-2, 2, 7)

X, Y, Z = np.meshgrid(x, y, z)

R = np.sqrt(X**2 + Y**2 + Z**2)

R[R == 0] = np.inf

R5 = R**5

U = 3*X*Z / R5
V = 3*Y*Z / R5
W = (3*Z**2 - R**2) / R5

fig = plt.figure()

ax = fig.add_subplot(111, projection='3d')

ax.quiver(
    X, Y, Z,
    U, V, W,
    color='blue',
    length=0.5,
    normalize=True
)

ax.set_xlabel('X-axis')
ax.set_ylabel('Y-axis')
ax.set_zlabel('Z-axis')
ax.set_title('Magnetic Dipole Field')

plt.show()



#--------------------------------------------------#
# Structure-8: Creating an Attractive Force Field
#--------------------------------------------------#

import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(-2, 2, 5)
y = np.linspace(-2, 2, 5)
z = np.linspace(-2, 2, 5)

X, Y, Z = np.meshgrid(x, y, z)

U = -X
V = -Y
W = -Z

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.quiver(
    X, Y, Z,
    U, V, W,
    color='green',
    length=0.4,
    normalize=True
)

ax.set_xlabel('X-axis')
ax.set_ylabel('Y-axis')
ax.set_zlabel('Z-axis')
ax.set_title('Attractive Radial Force Field')

plt.show()



#--------------------------------------------------#
# Structure-9: Complete 3D Vector Field
#--------------------------------------------------#

import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(-2, 2, 5)
y = np.linspace(-2, 2, 5)
z = np.linspace(-2, 2, 5)

X, Y, Z = np.meshgrid(x, y, z)

U = -X
V = -Y
W = -Z

magnitude = np.sqrt(U**2 + V**2 + W**2)

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.quiver(
    X, Y, Z,
    U, V, W,
    length=0.4,
    normalize=True,
    color='blue'
)

ax.set_xlabel('X-axis')
ax.set_ylabel('Y-axis')
ax.set_zlabel('Z-axis')
ax.set_title('Complete 3D Vector Field')
ax.view_init(elev=30, azim=45)

plt.show()