#--------------------------------------------------#
# Structure-1: Camera View
#--------------------------------------------------#


import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-5, 5, 100)
y = np.linspace(-5, 5, 100)

X, Y = np.meshgrid(x, y)

Z = np.sin(np.sqrt(X**2 + Y**2))

fig = plt.figure(figsize=(9, 7))
ax = fig.add_subplot(111, projection='3d')

ax.plot_surface(X, Y, Z, cmap='coolwarm')

ax.view_init(elev=30, azim=45)

plt.show()


#--------------------------------------------------#
# Structure-2: 3D Plot Legend
#--------------------------------------------------#


import numpy as np
import matplotlib.pyplot as plt

t = np.linspace(0, 10, 200)

x1 = np.cos(t)
y1 = np.sin(t)
z1 = t

x2 = np.cos(2*t)
y2 = np.sin(2*t)
z2 = t

fig = plt.figure(figsize=(9, 7))
ax = fig.add_subplot(111, projection='3d')

ax.plot(x1, y1, z1, label='Helix-1')
ax.plot(x2, y2, z2, label='Helix-2')

ax.legend()

ax.set_title('3D Helix Curves')

plt.show()



#--------------------------------------------------#
# Structure-3: Axis Ticks
#--------------------------------------------------#


import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-5, 5, 100)
y = np.linspace(-5, 5, 100)

X, Y = np.meshgrid(x, y)

Z = X**2 + Y**2

fig = plt.figure(figsize=(9, 7))
ax = fig.add_subplot(111, projection='3d')

ax.plot_surface(X, Y, Z, cmap='plasma')

ax.set_xticks([-5, -2.5, 0, 2.5, 5])
ax.set_yticks([-5, -2.5, 0, 2.5, 5])
ax.set_zticks([0, 10, 20, 30, 40, 50])

plt.show()



#--------------------------------------------------#
# Structure-4: Multiple 3D Subplots
#--------------------------------------------------#


import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-5, 5, 100)
y = np.linspace(-5, 5, 100)

X, Y = np.meshgrid(x, y)
Z = X**2 + Y**2

fig = plt.figure(figsize=(12, 5))

# First Subplot
ax1 = fig.add_subplot(121, projection='3d')
ax1.plot_surface(X, Y, Z, cmap='viridis')
ax1.set_title('Surface Plot')

# Second Subplot
ax2 = fig.add_subplot(122, projection='3d')
ax2.plot_wireframe(X, Y, Z, color='red')
ax2.set_title('Wireframe Plot')

plt.tight_layout()

plt.show()



#--------------------------------------------------#
# Structure-5: Complete 3D Plot Customization
#--------------------------------------------------#


import numpy as np
import matplotlib.pyplot as plt

# Step-1: Creating Data
x = np.linspace(-6, 6, 100)
y = np.linspace(-6, 6, 100)

X, Y = np.meshgrid(x, y)

Z = np.sin(np.sqrt(X**2 + Y**2))

# Step-2: Creating Figure
fig = plt.figure(figsize=(10, 8))

ax = fig.add_subplot(111, projection='3d')

# Step-3: Creating Surface Plot
surface = ax.plot_surface(
    X, Y, Z,
    cmap='coolwarm',
    edgecolor='none',
    alpha=0.9
)

# Step-4: Adding Labels
ax.set_xlabel('X-Axis')
ax.set_ylabel('Y-Axis')
ax.set_zlabel('Z-Axis')

ax.set_title('3D Surface Plot Customization')

# Step-5: Setting Axis Limits
ax.set_xlim(-6, 6)
ax.set_ylim(-6, 6)
ax.set_zlim(-1, 1)

# Step-6: Setting Aspect Ratio
ax.set_box_aspect((1, 1, 0.6))

# Step-7: Camera View
ax.view_init(elev=30, azim=45)

# Step-8: Setting Ticks
ax.set_xticks([-6, -3, 0, 3, 6])
ax.set_yticks([-6, -3, 0, 3, 6])
ax.set_zticks([-1, -0.5, 0, 0.5, 1])

# Step-9: Adding Colorbar
fig.colorbar(surface, ax=ax, shrink=0.6)

# Step-10: Displaying Grid
ax.grid(True)

# Step-11: Displaying Plot
plt.tight_layout()
plt.show()