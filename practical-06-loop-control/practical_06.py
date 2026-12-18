print("Using continue (skip 3):")
for i in range(1, 6):
    if i == 3:
        continue
    print(i, end=" ")
print()

print("\nUsing pass (placeholder at 2):")
for i in range(1, 5):
    if i == 2:
        pass
    print(i, end=" ")
print()

print("\nUsing break (stop at 4):")
for i in range(1, 7):
    if i == 4:
        break
    print(i, end=" ")
print()

print("\nUsing loop-else (executes when loop finishes without break):")
for i in range(1, 4):
    print("Checking", i)
else:
    print("Loop completed normally")
