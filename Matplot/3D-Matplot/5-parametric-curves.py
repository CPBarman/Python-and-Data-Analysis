

#--------------------------------------------------#
# Structure-1: Creating a 3D Parametric Curve
#--------------------------------------------------#

import matplotlib.pyplot as plt
import numpy as np

t = np.linspace(0, 2*np.pi, 100)

x = np.cos(t)
y = np.sin(t)
z = t

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
ax.plot(x, y, z)

ax.set_xlabel('X-axis')
ax.set_ylabel('Y-axis')
ax.set_zlabel('Z-axis')
ax.set_title('3D Parametric Curve')

plt.show()

#--------------------------------------------------#
# Structure-2: Creating a 3D Helix
#--------------------------------------------------#

import matplotlib.pyplot as plt
import numpy as np

t = np.linspace(0, 10*np.pi, 500)
r = 1

x = r * np.cos(t)
y = r * np.sin(t)
z = t

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.plot(
    x, y, z,
    color='blue',
    linewidth=2
)

ax.set_xlabel('X-axis')
ax.set_ylabel('Y-axis')
ax.set_zlabel('Z-axis')
ax.set_title('3D Helix')

plt.show()



#--------------------------------------------------#
# Structure-3: Creating a 3D Spiral
#--------------------------------------------------#

import matplotlib.pyplot as plt
import numpy as np

t = np.linspace(0, 10*np.pi, 500)

x = t * np.cos(t)
y = t * np.sin(t)
z = t

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.plot(
    x, y, z,
    color='red',
    linewidth=2
)

ax.set_xlabel('X-axis')
ax.set_ylabel('Y-axis')
ax.set_zlabel('Z-axis')
ax.set_title('3D Spiral')

plt.show()



#--------------------------------------------------#
# Structure-4: Creating a 3D Circular Path
#--------------------------------------------------#

import matplotlib.pyplot as plt
import numpy as np

t = np.linspace(0, 2*np.pi, 300)
r = 5

x = r * np.cos(t)
y = r * np.sin(t)

z = np.zeros_like(t)
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.plot(
    x, y, z,
    color='green',
    linewidth=2
)

ax.set_xlabel('X-axis')
ax.set_ylabel('Y-axis')
ax.set_zlabel('Z-axis')
ax.set_title('3D Circular Motion')

plt.show()




#--------------------------------------------------#
# Structure-5: Creating a 3D Lissajous Curve
#--------------------------------------------------#

import matplotlib.pyplot as plt
import numpy as np

t = np.linspace(0, 2*np.pi, 2000)

A = 1
B = 1
C = 1

a = 3
b = 4
c = 5

x = A * np.sin(a*t)
y = B * np.sin(b*t)
z = C * np.sin(c*t)

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.plot(
    x, y, z,
    color='purple',
    linewidth=1.5
)

ax.set_xlabel('X-axis')
ax.set_ylabel('Y-axis')
ax.set_zlabel('Z-axis')
ax.set_title('3D Lissajous Curve')

plt.show()



#--------------------------------------------------#
# Structure-6: Creating a 3D Periodic Curve
#--------------------------------------------------#

import matplotlib.pyplot as plt
import numpy as np

t = np.linspace(0, 2*np.pi, 2000)

x = np.sin(t)
y = np.cos(2*t)
z = np.sin(3*t)

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.plot(
    x, y, z,
    color='orange',
    linewidth=1.5
)

ax.set_xlabel('X-axis')
ax.set_ylabel('Y-axis')
ax.set_zlabel('Z-axis')
ax.set_title('3D Periodic Curve')

plt.show()



#--------------------------------------------------#
# Structure-7: Visualizing 3D Periodic Motion
#--------------------------------------------------#

import matplotlib.pyplot as plt
import numpy as np

t = np.linspace(0, 4*np.pi, 1000)
A = 2
B = 3
w = 1

x = A * np.cos(w*t)
y = A * np.sin(w*t)
z = B * np.sin(w*t)

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.plot(
    x, y, z,
    color='blue',
    linewidth=2
)

ax.set_xlabel('X-axis')
ax.set_ylabel('Y-axis')
ax.set_zlabel('Z-axis')
ax.set_title('3D Periodic Motion')

plt.show()



#--------------------------------------------------#
# Structure-8: Complete 3D Parametric Curve
#--------------------------------------------------#

import matplotlib.pyplot as plt
import numpy as np

t = np.linspace(0, 10*np.pi, 1000)
x = np.cos(t)
y = np.sin(t)
z = t

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.plot(
    x, y, z,
    color='blue',
    linewidth=2
)

ax.set_xlabel('X-axis')
ax.set_ylabel('Y-axis')
ax.set_zlabel('Z-axis')
ax.set_title('3D Parametric Helix')
ax.view_init(elev=30, azim=45)

plt.show()


