# Volume Conversion
#
# constants.liter	1 liter = 0.001 cubic meter
# constants.gallon	1 US gallon ≈ 0.00378541 cubic meter
# constants.barrel	1 US barrel ≈ 0.158987 cubic meter

# Example: Liter to Cubic Meter
from scipy import constants
liter = 100
cubic_meter = liter * constants.liter
print("Cubic Meter:", cubic_meter)
