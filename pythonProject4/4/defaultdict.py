from collections import defaultdict

students = [("Иван", 1), ("Алина", 2), ("Макс", 1)]

groups = defaultdict(list)
for name, course in students:
    groups[course].append(name)

print(dict(groups))
