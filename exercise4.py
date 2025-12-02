def count_above_avg(nums: list[float]) -> int:
    if not nums:
        return 0
    result = sum(nums)/len(nums)
    return sum(1 for v in nums if v > result)
print(count_above_avg([1,2,8,3,6]))