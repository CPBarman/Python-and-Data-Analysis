
#--------------------------------------------------#
# Structure-1: Creating a Simple 3D Surface Plot
#--------------------------------------------------#

import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(-5, 5, 100)
y = np.linspace(-5, 5, 100)

X, Y = np.meshgrid(x, y)

Z = X**2 + Y**2

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.plot_surface(X, Y, Z)

ax.set_title('Creating a Simple 3D Surface Plot')

plt.show()



#--------------------------------------------------#
# Structure-2: Changing Surface Color
#--------------------------------------------------#

import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(-5, 5, 100)
y = np.linspace(-5, 5, 100)

X, Y = np.meshgrid(x, y)

Z = X**2 + Y**2

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.plot_surface(
    X, Y, Z,
    color='red'
)

ax.set_title('Changing Surface Color')

plt.show()



#--------------------------------------------------#
# Structure-3: Using Colormap

# 'viridis'  	Purple to Yellow
# 'plasma'  	Purple to Yellow
# 'inferno'  	Black to Yellow
# 'magma'	    Black to Light Yellow
# 'coolwarm'	Blue to Red
# 'jet'     	Blue to Red
#--------------------------------------------------#

import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(-5, 5, 100)

y = np.linspace(-5, 5, 100)

X, Y = np.meshgrid(x, y)

Z = X**2 + Y**2

fig = plt.figure()

ax = fig.add_subplot(111, projection='3d')

ax.plot_surface(
    X, Y, Z,
    cmap='viridis'
)

ax.set_title('Using Colormap')

plt.show()


#--------------------------------------------------#
# Structure-7: Adding Colorbar
#--------------------------------------------------#

import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(-5, 5, 100)
y = np.linspace(-5, 5, 100)

X, Y = np.meshgrid(x, y)

Z = X**2 + Y**2

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

surface = ax.plot_surface(
    X, Y, Z,
    cmap='viridis'
)

fig.colorbar(
    surface,
    ax=ax,
    label='Z Values'
)

ax.set_title('Adding Colorbar')

plt.show()



#--------------------------------------------------#
# Structure-8: Adjusting Surface Resolution

# rcount	Maximum number of rows to sample
# ccount	Maximum number of columns to sample
# rstride	Row sampling interval
# cstride	Column sampling interval
#--------------------------------------------------#

import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(-5, 5, 100)
y = np.linspace(-5, 5, 100)

X, Y = np.meshgrid(x, y)

Z = X**2 + Y**2

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

surface = ax.plot_surface(
    X, Y, Z,
    cmap='viridis',
    rcount=100,
    ccount=100
)

ax.set_title('Adjusting Surface Resolution')

plt.show()



#----------------------------------------------------------------------------------------------------------#
# Structure-9: Customizing 3D Surface Plot

# Parameter	Function	Range / Example
# color   	  Specifies a specific surface color.   	           'red', 'blue', 'green', '#FF5733'
# cmap   	  Defines the colormap.                  	            'viridis', 'plasma', 'coolwarm', 'jet'
# alpha  	  Controls transparency.                                0.0 – 1.0
# edgecolor	  Specifies the edge color of the surface.	            'black', 'red', 'white', 'none'
# linewidth   Controls the thickness of edge lines.                 0.0, 0.5, 1.0, 2.0
# shade	      Controls lighting and shading effects.                True, False
# rcount	  Specifies the number of rows used for sampling.	    Positive integer (e.g. 10, 20, 50)
# ccount	  Specifies the number of columns used for sampling.	Positive integer (e.g. 10, 20, 50)
#----------------------------------------------------------------------------------------------------------#

import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(-5, 5, 100)
y = np.linspace(-5, 5, 100)

X, Y = np.meshgrid(x, y)

Z = X**2 + Y**2

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

surface = ax.plot_surface(
    X, Y, Z,
    cmap='plasma',
    alpha=0.9,
    edgecolor='black',
    linewidth=0.2,
    shade=True
)

ax.set_xlabel('X-axis')
ax.set_ylabel('Y-axis')
ax.set_zlabel('Z-axis')

ax.set_title('Customized 3D Surface Plot')
fig.colorbar(surface, ax=ax, label='Z Values')

ax.view_init(elev=30, azim=45)

ax.set_title('Customizing 3D Surface Plot')

plt.show()