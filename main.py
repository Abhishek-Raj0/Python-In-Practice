from collections import defaultdict

n = int(input())
# Read N "name grade" lines and group names by grade
groups = defaultdict(list)
for _ in range(n):
  name , grade = input().split()
  groups[grade].append(name)
for grade, names in groups.items():
    print(f"{grade}: {', '.join(names)}")