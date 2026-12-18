class Calculator:
    def add(self, a, b, c=0):
        return a + b + c

class Shape:
    def area(self):
        return 0

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14159 * self.radius * self.radius

class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side * self.side

calc = Calculator()
print("Method Overloading (2 args):", calc.add(10, 20))
print("Method Overloading (3 args):", calc.add(10, 20, 30))

shapes = [Circle(5), Square(6)]
for s in shapes:
    print(f"Method Overriding -> {type(s).__name__} Area: {s.area():.2f}")
