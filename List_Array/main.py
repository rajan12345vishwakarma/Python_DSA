# Remove duplicates from a list while preserving order
# Brute Force
nums = [1, 1, 1, 2, 3, 4, 4, 7, 9, 9, 9, 10]
result = {}
for i in range(len(nums)):
    result[nums[i]] = 0

j = 0
for k in result:
    nums[j] = k
    j += 1
print(result)
print(nums)

#optimal solution
# nums = [1, 1, 1, 2, 3, 4, 4, 7, 9, 9, 9, 10]
# j = 0
# for i in range(1, len(nums)):
#     if nums[j] != nums[i]