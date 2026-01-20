def partition(nums, start, end):
    i, j = start, end
    pivot = nums[start]
    while i < j:
        while nums[i] <= pivot and i <= end - 1:
            i += 1
        while nums[j] > pivot and j >= start + 1:
            j -= 1
        if i < j:
            nums[i], nums[j] = nums[j], nums[i]
    nums[j] , nums[start] = nums[start], nums[j]
    return j

def quick_sort(nums, start, end):
    if start < end:
        p = partition(nums, start, end)
        quick_sort(nums, start, p - 1)
        quick_sort(nums, p + 1, end)


nums = [3,1,2,4,7,6,8]
quick_sort(nums, 0, len(nums)-1)
print(nums)


def binary_search(nums, target):
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = left + (right - left) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1
index = binary_search(nums, 6)
print(index)

