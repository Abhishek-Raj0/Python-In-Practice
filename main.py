n = int(input())
nums = [int(input()) for _ in range(n)]
# Find and print the second largest unique value
unique_nums = set(nums)
final = sorted(unique_nums, reverse = True)
print(final[1])
