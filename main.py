def average(*nums):
    # Return the average of the numbers (handle empty case)
    pass
    if not nums:
        return 0
    return sum (nums) / len (nums)
n = int(input())
nums = [float(input()) for _ in range(n)]
# Call average(*nums) and print rounded to 2 decimal places
print(round(average(*nums), 2))