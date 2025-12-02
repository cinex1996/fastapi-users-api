def is_non_decreasing(nums:list[int]) -> bool:
    for i in range(1,len(nums)):
        if nums[i] < nums[i - 1]:
            return False
    return True
print(is_non_decreasing([1,9,8,6,7,4]))