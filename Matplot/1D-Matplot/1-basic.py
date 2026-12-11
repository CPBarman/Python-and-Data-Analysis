#------------------------------------------------------------------------------------------------#
# Structure-1: Basic Line Plot
#------------------------------------------------------------------------------------------------#

import matplotlib.pyplot as plt
x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]
plt.plot(x, y)

plt.title('Basic Line Plot')

plt.show()


#------------------------------------------------------------------------------------------------#
# Structure-2: Creating a Basic 1D Coordinate System
#------------------------------------------------------------------------------------------------#

import matplotlib.pyplot as plt
x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]
plt.plot(x, y)
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.title("Creating a Basic 1D Coordinate System")
plt.show()



#------------------------------------------------------------------------------------------------#
# Structure-3: Changing Line Color

# "red"    → Red
# "blue"   → Blue
# "green"  → Green
# "black"  → Black
# "orange" → Orange
# "purple" → Purple
#------------------------------------------------------------------------------------------------#

import matplotlib.pyplot as plt
x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]
plt.plot(x, y, color="red")
plt.title('Changing Line Color')
plt.show()


#------------------------------------------------------------------------------------------------#
# Structure-4: Grid
#------------------------------------------------------------------------------------------------#

import matplotlib.pyplot as plt
x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]
plt.plot(x, y)
plt.grid()
plt.title('Grid')
plt.show()



#------------------------------------------------------------------------------------------------#
# Structure-5: Changing Line Width
# The plt.legend() function is used to display the legend for the plotted data.
# A legend helps identify different lines or data series in a graph.

#------------------------------------------------------------------------------------------------#

import matplotlib.pyplot as plt
x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]
plt.plot(x, y, label="y = 2x")
plt.legend()
plt.show()




#------------------------------------------------------------------------------------------------#
# Structure-6:Line Style

# linestyle
#
# Statement:
# The linestyle parameter is used to change the style
# or pattern of the line in a plot.
#
# Structure:
# plt.plot(x, y, linestyle="style")
#
# Common Line Styles:
#
# "-"   →  Solid line
# "--"  →  Dashed line
# ":"   →  Dotted line
# "-."  →  Dash-dot line
#------------------------------------------------------------------------------------------------#

import matplotlib.pyplot as plt
x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]
plt.plot(x, y, linestyle="-")
plt.show()


#================================================================================================#
# Structure-7: Marker
#------------------------------------------------------------------------------------------------#
#
# Statement:
# The marker parameter is used to display a symbol at each data point in a plot.
#
# Structure:
# plt.plot(x, y, marker="symbol")
#
# Common Markers:
#
# "o" → Circle
# "s" → Square
# "^" → Triangle
# "*" → Star
# "x" → X
#================================================================================================#

import matplotlib.pyplot as plt
x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]
plt.plot(x, y, marker="*")
plt.title('Marker')
plt.show()



