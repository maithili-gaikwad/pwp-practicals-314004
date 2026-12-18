from functools import reduce

square = lambda x: x * x
print("Lambda square(7):", square(7))

numbers = [1, 2, 3, 4, 5]
squared_list = list(map(lambda x: x * x, numbers))
print("Map (squares):", squared_list)

product = reduce(lambda a, b: a * b, numbers)
print("Reduce (product of 1..5):", product)
