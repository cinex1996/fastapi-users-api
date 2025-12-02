def dedup(nums:list[int]) -> list[int]:
    seen = set()
    out = []
    for num in nums:
        if num not in seen:
            seen.add(num)
            out.append(num)
    return out


print(dedup([1,1,2,2,8,3]))