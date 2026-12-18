a = 15
b = 4

print("Arithmetic Operators:")
print("a + b =", a + b)
print("a - b =", a - b)
print("a * b =", a * b)
print("a / b =", a / b)
print("a // b =", a // b)
print("a % b =", a % b)
print("a ** b =", a ** b)

print("\nRelational & Logical Operators:")
print("a > b:", a > b)
print("a == b:", a == b)
print("(a > 10) and (b < 10):", (a > 10) and (b < 10))
print("(a < 10) or (b < 10):", (a < 10) or (b < 10))
print("not (a == b):", not (a == b))

print("\nAssignment Operators:")
x = 10
x += 5
print("After x += 5:", x)
x *= 2
print("After x *= 2:", x)

print("\nBitwise Operators:")
print("a & b =", a & b)
print("a | b =", a | b)
print("a ^ b =", a ^ b)
print("~a =", ~a)
print("a << 1 =", a << 1)
print("a >> 1 =", a >> 1)

print("\nMembership Operators:")
nums = [5, 10, 15, 20]
print("15 in nums:", 15 in nums)
print("25 not in nums:", 25 not in nums)

print("\nIdentity Operators:")
list1 = [1, 2, 3]
list2 = list1
list3 = [1, 2, 3]
print("list1 is list2:", list1 is list2)
print("list1 is list3:", list1 is list3)
print("list1 is not list3:", list1 is not list3)
