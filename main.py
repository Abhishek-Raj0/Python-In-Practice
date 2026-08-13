a = set(input().split())
b = set(input().split())
# Find common elements, sort them, print space-separated
common = a & b
print(' '.join(sorted(common, key=int)))