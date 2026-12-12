#--------------------------------------------------#
# Structure-1: Creating a Simple 3D Wireframe Plot
#--------------------------------------------------#

import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(-5, 5, 50)
y = np.linspace(-5, 5, 50)

X, Y = np.meshgrid(x, y)

Z = X**2 + Y**2

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.plot_wireframe(X, Y, Z)

ax.set_title('Creating a Simple 3D Wireframe Plot')

plt.show()



#--------------------------------------------------#
# Structure-2: Controlling Grid Density

# The rstride and cstride Parameters are used to control the number of Grid Lines in a Wireframe Plot.
# They determine the sampling intervals for Rows and Columns, respectively.
    
#- rstride=5 selects grid lines at every 5-row interval.
#- cstride=5 selects grid lines at every 5-column interval.
#--------------------------------------------------#

import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(-5, 5, 50)
y = np.linspace(-5, 5, 50)

X, Y = np.meshgrid(x, y)

Z = X**2 + Y**2

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.plot_wireframe(
    X, Y, Z,
    color='green',
    linewidth=1,
    rstride=5,
    cstride=5
)

ax.set_title('Controlling Grid Density')

plt.show()



#--------------------------------------------------#
# Structure-3: Complete 3D Wireframe Plot

# The ax.view_init() function is used to view 3D graphs from different angles in Matplotlib.
# ax.view_init(elev=None, azim=None, roll=None)

# elev	  Controls the vertical viewing angle.	            0, 30, 90
# azim	  Controls the horizontal viewing angle.	        0, 45, 90, 180
# roll	  Rotates the view around the viewing direction.  	0, 45, 90
#--------------------------------------------------#

import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(-5, 5, 50)
y = np.linspace(-5, 5, 50)

X, Y = np.meshgrid(x, y)

Z = X**2 + Y**2

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.plot_wireframe(
    X, Y, Z,
    color='blue',
    linewidth=1,
    rstride=2,
    cstride=2
)

ax.set_xlabel('X-axis')
ax.set_ylabel('Y-axis')
ax.set_zlabel('Z-axis')

ax.set_title('3D Wireframe Plot')

ax.view_init(elev=30, azim=45)

plt.show()











