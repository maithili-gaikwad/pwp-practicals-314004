nums = [40, 10, 30, 20, 10]
print("Original List:", nums)

nums.append(50)
print("1. append(50):", nums)

nums.insert(2, 25)
print("2. insert(2, 25):", nums)

nums.extend([60, 70])
print("3. extend([60, 70]):", nums)

print("4. count(10):", nums.count(10))

print("5. index(30):", nums.index(30))

nums.remove(25)
print("6. remove(25):", nums)

popped = nums.pop()
print("7. pop():", popped, "-> List:", nums)

nums.sort()
print("8. sort():", nums)

nums.reverse()
print("9. reverse():", nums)

print("10. len/min/max/sum:", len(nums), min(nums), max(nums), sum(nums))
