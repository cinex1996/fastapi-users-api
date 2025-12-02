def first_index(nums: list[int], target: int) -> int | None:
    for i, num in enumerate(nums):
        if num == target:
            return i
    return None
print(first_index([1,2,3,4,5], 5))
