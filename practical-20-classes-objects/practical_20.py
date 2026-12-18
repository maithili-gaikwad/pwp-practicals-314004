class Rectangle:
    def set_dimensions(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

    def perimeter(self):
        return 2 * (self.length + self.width)

rect1 = Rectangle()
rect1.set_dimensions(10, 5)

rect2 = Rectangle()
rect2.set_dimensions(8, 4)

print("Rectangle 1 -> Area:", rect1.area(), "Perimeter:", rect1.perimeter())
print("Rectangle 2 -> Area:", rect2.area(), "Perimeter:", rect2.perimeter())
