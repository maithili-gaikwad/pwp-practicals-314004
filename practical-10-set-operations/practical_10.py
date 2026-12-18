languages = {"Python", "Java", "C", "SQL"}
print("Created Set:", languages)

print("Accessing Set elements:")
for lang in languages:
    print(lang, end=" ")
print()

languages.add("JavaScript")
languages.update(["HTML", "CSS"])
print("Updated Set:", languages)

languages.discard("C")
print("After discarding C:", languages)

languages.clear()
print("After clear():", languages)

del languages
print("Set deleted successfully")
