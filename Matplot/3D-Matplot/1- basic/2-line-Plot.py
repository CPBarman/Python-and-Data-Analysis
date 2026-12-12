#--------------------------------------------------#
# Structure-1: Creating a Simple 3D Line Plot
#--------------------------------------------------#

import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]
z = [3, 6, 9, 12, 15]

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.set_title("3D Line Plot")
ax.plot(x, y, z)

plt.show()



#--------------------------------------------------#
# Structure-2: Using ax.plot()
#--------------------------------------------------#

import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]
z = [1, 4, 9, 16, 25]

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.set_title("3D Line Plot")
ax.plot(x, y, z)

plt.show()



#--------------------------------------------------#
# Structure-3: Adding Axis Labels
#--------------------------------------------------#

import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]
z = [1, 4, 9, 16, 25]

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.set_xlabel('X-axis')
ax.set_ylabel('Y-axis')
ax.set_zlabel('Z-axis')

ax.set_title("3D Line Plot with Axis Labels")

ax.plot(x, y, z)

plt.show()


#--------------------------------------------------#
# Structure-4: Changing Line Color

# Red	    'red'
# Blue	    'blue'
# Green	    'green'
# Black  	'black'
# Orange	'orange'
# Purple	'purple'
# Cyan	    'cyan'
#--------------------------------------------------#

import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]
z = [1, 4, 9, 16, 25]

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.plot(x, y, z, color='red')

ax.set_title('Changing Line Color')

plt.show()



#--------------------------------------------------#
# Structure-5: Changing Line Width
#--------------------------------------------------#

import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]
z = [1, 4, 9, 16, 25]

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.plot(x, y, z, linewidth=3)

ax.set_title('Changing Line Width')

plt.show()



#--------------------------------------------------#
# Structure-6: Adding Line Styles

# Solid 	'-'	        Continuous Line
# Dashed	'--'    	Dashed Line
# Dotted	':'	        Dotted Line
# Dash-dot	'-.'	    Dash-dot Line
#--------------------------------------------------#

import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]
z = [1, 4, 9, 16, 25]

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.plot(
    x, y, z,
    color='blue',
    linewidth=2,
    linestyle='--'
)

ax.set_title('Adding Line Styles')

plt.show()



#--------------------------------------------------#
# Structure-7: Adding Markers

# Marker	Syntax
# Circle	'o'
# Square	's'
# Triangle	'^'
# Diamond	'D'
# Plus	    '+'
# Star	    '*'
#--------------------------------------------------#

import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]
z = [1, 4, 9, 16, 25]

fig = plt.figure()

ax = fig.add_subplot(111, projection='3d')

ax.plot(
    x, y, z,
    color='red',
    marker='o',
    markersize=6,
    linewidth=2
)

ax.set_title('Adding Markers')

plt.show()



#--------------------------------------------------#
# Structure-8: Complete 3D Line Plot

# The ax.view_init() function is used to view 3D graphs from different angles in Matplotlib.
# ax.view_init(elev=None, azim=None, roll=None)

# elev	  Controls the vertical viewing angle.	            0, 30, 90
# azim	  Controls the horizontal viewing angle.	        0, 45, 90, 180
# roll	  Rotates the view around the viewing direction.  	0, 45, 90
#--------------------------------------------------#

import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]
z = [1, 4, 9, 16, 25]

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.plot(
    x, y, z,
    color='blue',
    linewidth=2,
    linestyle='-',
    marker='o'
)

ax.set_xlabel('X-axis')
ax.set_ylabel('Y-axis')
ax.set_zlabel('Z-axis')

ax.set_title('Complete 3D Line Plot')

ax.view_init(elev=30, azim=45)

plt.show()