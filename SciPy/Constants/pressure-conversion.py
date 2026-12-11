# Pressure Conversion
#
# Pascal (Pa)	1 Pa = 1 Pa
# Bar	1 bar = 100000 Pa
# Atmosphere (atm)	1 atm = 101325 Pa
# Torr	1 Torr ≈ 133.322 Pa
# mmHg	1 mmHg ≈ 133.322 Pa
# PSI	1 PSI ≈ 6894.76 Pa


#Example: Atmosphere to Pascal
from scipy import constants
atm = 2
pascal = atm * constants.atm
print("Pressure:", pascal, "Pa")


# Example: Bar to Pascal
from scipy import constants
bar = 3
pascal = bar * 100000
print("Pressure:", pascal, "Pa")

