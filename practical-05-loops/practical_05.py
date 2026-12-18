print("While Loop (1 to 5):")
i = 1
while i <= 5:
    print(i, end=" ")
    i += 1
print()

print("\nFor Loop (squares of 1 to 5):")
for n in range(1, 6):
    print(n * n, end=" ")
print()

print("\nNested Loop (Right Triangle Star Pattern):")
for row in range(1, 6):
    for col in range(row):
        print("*", end=" ")
    print()
