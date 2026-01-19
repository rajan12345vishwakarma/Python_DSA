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
print("code ended here")
print("----------------")