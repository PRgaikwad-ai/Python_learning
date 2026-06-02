# How import works in python Day 44
'''
import math
result = math.sqrt(25)
print(result)
print(math.floor(4.4567))
'''
# from keyword
'''
from math import sqrt, pi
result = sqrt(1225) * pi
print(result)
'''

# Importing everything
'''
from math import *
result = sqrt(36) * pi
print(result)
'''
# The "as" keyword
'''
import math as m
result = m.sqrt(625) * m.pi
print(result)
'''
# The dir function
'''
import math
print(dir(math))
print(math.nan, type(math.nan))
'''
# from Pavan import welcome, pavan
'''
from Pavan import *
welcome()
print(pavan)
'''
'''import Pavan as p1
p1.welcome()
print(p1.pavan)'''