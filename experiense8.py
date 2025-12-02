def last_index(nums: list[int], target: int) -> int | None:
    for i in range(len(nums) -1, -1, -1):
        if nums[i] == target:
            return i
    return None


print(last_index([1,2,3,4,5,3], 3))