# brute force time complexity - O(n ^ m)
def how_sum(target_sum, numbers):
    if target_sum == 0:
        return []
    if target_sum < 0:
        return None

    for num in numbers:
        remainder = target_sum - num
        remainder_outcome = how_sum(remainder, numbers)

        if remainder_outcome is not None:
            return remainder_outcome + [num]
    return None


#  time complexity - O(n * m)
def how_sum_memo(target_sum, numbers, memo=None):
    if memo is None:
        memo = {}

    if target_sum in memo:
        return memo[target_sum]
    if target_sum == 0:
        return []
    if target_sum < 0:
        return None

    for num in numbers:
        remainder = target_sum - num
        remainder_outcome = how_sum_memo(remainder, numbers, memo)

        if remainder_outcome is not None:
            memo[target_sum] = remainder_outcome + [num]
            return memo[target_sum]

    memo[target_sum] = None
    return None


if __name__ == '__main__':
    print(how_sum_memo(7, [2, 3]))
    print(how_sum_memo(7, [2, 4]))
    print(how_sum_memo(300, [7, 14]))
