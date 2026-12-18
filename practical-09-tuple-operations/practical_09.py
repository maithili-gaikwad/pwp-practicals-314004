colors = ("Red", "Green", "Blue", "Yellow")
print("Created Tuple:", colors)

print("Element at index 1:", colors[1])
print("Slice [0:3]:", colors[0:3])

print("Printing Tuple elements:")
for c in colors:
    print(c, end=" ")
print()

temp_list = list(colors)
temp_list.append("Purple")
print("Converted Tuple to List:", temp_list)

updated_tuple = tuple(temp_list)
print("Converted List back to Tuple:", updated_tuple)

del colors
print("Original tuple deleted successfully")
