# Please write your code inside the function stub below.
def solution(numbers):
    result = 0
    for num in numbers:
        result ^= num
    return result