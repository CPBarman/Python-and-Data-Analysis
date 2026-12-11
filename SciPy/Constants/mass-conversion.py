# Mass Conversion
#
# constants.gram	1 gram = 0.001 kilogram
# constants.metric_ton	1 metric ton = 1000 kilogram
# constants.lb	1 pound = 0.45359237 kilogram
# constants.pound	1 pound = 0.45359237 kilogram
# constants.ounce	1 ounce ≈ 0.0283495 kilogram
# constants.grain	1 grain ≈ 0.0000648 kilogram


#Example: Gram to Kilogram
from scipy import constants
gram = 500
kilogram = gram * constants.gram
print("Kilogram:", kilogram)



#Example: Pound to Kilogram
from scipy import constants
pound = 10
kilogram = pound * constants.lb
print("Kilogram:", kilogram)