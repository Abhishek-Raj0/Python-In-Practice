header = input().split(",")
n = int(input())
# Read N data rows, parse the last column as float, print the average to 2 decimals
total = 0
for _ in range(n):
    row = input().split(",")
    total += float(row[-1])
average = total / n
print(f"{average:.2f}")