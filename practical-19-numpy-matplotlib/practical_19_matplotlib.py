import matplotlib.pyplot as plt

subjects = ["Python", "Java", "DCN", "MIC", "UI/UX"]
marks = [92, 88, 84, 86, 95]

plt.figure(figsize=(8, 5))
plt.bar(subjects, marks, color=["#2563eb", "#7c3aed", "#059669", "#d97706", "#ec4899"])
plt.title("Semester 4 Subject Performance")
plt.xlabel("Subjects")
plt.ylabel("Marks Obtained")
plt.ylim(0, 100)
plt.grid(axis="y", linestyle="--", alpha=0.6)
plt.tight_layout()
plt.show()
