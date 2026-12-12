#================================================================================================#
#                                       Basic 3D Axes
#------------------------------------------------------------------------------------------------#



#--------------------------------------------------#
# Structure-1: Creating 3D Axes
#--------------------------------------------------#

import matplotlib.pyplot as plt

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

plt.show()






#--------------------------------------------------#
# Structure-2: Creating a Basic 3D Coordinate System
#--------------------------------------------------#

import matplotlib.pyplot as plt

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.set_xlabel('X-axis')
ax.set_ylabel('Y-axis')
ax.set_zlabel('Z-axis')

ax.set_title('3D Coordinate System')

plt.show()
