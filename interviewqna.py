# find second largest number in a list

def second_largest(nums):
    first = second = float('-inf')
    for num in nums:
        if num > first:
            second = first
            first = num
        elif first > num > second:
            second = num
    return second if second != float('-inf') else None

nums = [1, 2, 10, 3, 6, 4, 20]

print(second_largest(nums))

