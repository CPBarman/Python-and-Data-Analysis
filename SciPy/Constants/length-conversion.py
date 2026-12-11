# Length Conversion
# 
# constants.inch	1 inch = 0.0254 meter
# constants.foot	1 foot = 0.3048 meter
# constants.yard	1 yard = 0.9144 meter
# constants.mile	1 mile = 1609.344 meter
# constants.nautical_mile	1 nautical mile = 1852 meter


# Example: Convert 10 inches to meters
from scipy import constants
inch = 10
meter = inch * constants.inch
print("Meter:", meter)



# Example: Convert 5 miles to kilometers
from scipy import constants
mile = 5
meter = mile * constants.mile
kilometer = meter / 1000
print("Kilometer:", kilometer)



# Example: Convert 10 feet to meters
from scipy import constants
foot = 10
meter = foot * constants.foot
print("Meter:", meter)