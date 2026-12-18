fruits = ["Apple", "Banana", "Cherry", "Mango"]
print("Created List:", fruits)

print("First element:", fruits[0])
print("Last element:", fruits[-1])
print("Slice [1:3]:", fruits[1:3])

fruits[1] = "Blueberry"
fruits.append("Orange")
print("Updated List:", fruits)

del fruits[2]
print("After deleting index 2:", fruits)

del fruits
print("List deleted successfully")
