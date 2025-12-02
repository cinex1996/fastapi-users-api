def unique_chars(s):
    seen = set()
    for i in s:
        if i in seen:
            return False
        seen.add(i)
    return True
print(unique_chars("adbc"))