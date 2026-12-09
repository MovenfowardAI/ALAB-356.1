
import math
import random
import platform

number = random.randint(1, 100)
square_root = math.floor(math.sqrt(number))

print("Random Number:", number)
print("Square Root (floored):", square_root)
print("Operating System:", platform.system())
print("Python Version:", platform.python_version())
