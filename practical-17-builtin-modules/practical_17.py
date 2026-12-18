import math
import random
import os

print("Math Module:")
print("sqrt(144):", math.sqrt(144))
print("factorial(5):", math.factorial(5))
print("ceil(4.2):", math.ceil(4.2))
print("pi:", round(math.pi, 4))

print("\nRandom Module:")
print("randint(1, 100):", random.randint(1, 100))
print("choice from list:", random.choice(["Python", "Java", "C", "SQL"]))

print("\nOS Module:")
print("Current Working Directory:", os.getcwd())
print("OS Name:", os.name)
print("Files in current folder:", os.listdir("."))
