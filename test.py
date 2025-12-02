from exercise1 import unique_chars
from exercise3 import sum_even
def exercise1test():
    assert unique_chars("ABCD") is True
    assert unique_chars("ABCDA") is False
def exercise3test():
    assert sum_even([]) == 0