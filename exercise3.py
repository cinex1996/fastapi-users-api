from typing import Any


def sum_even(nums:list[int]) -> int:
    return sum(x for x in nums if x%2 == 0)


print(sum_even([1,2,8,3]))


