# Time Conversion
#
# constants.minute	1 minute = 60 seconds
# constants.hour	1 hour = 3600 seconds
# constants.day	1 day = 86400 seconds
# constants.week	1 week = 604800 seconds
# constants.year	1 year = 31536000 seconds


#Example: Hour to Seconds
from scipy import constants
hour = 5
second = hour * constants.hour
print("Second:", second)


# Example: Day to Seconds
from scipy import constants
day = 2
second = day * constants.day
print("Second:", second)