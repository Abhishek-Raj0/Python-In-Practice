n = int(input())
entries = []
for _ in range(n):
    parts = input().split()
    entries.append((parts[0], int(parts[1])))

# Sort by score descending and print names one per line
for name, grade in (sorted(entries, key=lambda e: e[1], reverse=True)):
    print(name)