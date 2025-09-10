# brute force time complexity - O(n ^ m)
def can_sum(target_sum, numbers):
    if target_sum == 0:
        return True
    if target_sum < 0:
        return False

    for num in numbers:
        remainder = target_sum - num
        if can_sum(remainder, numbers):
            return True
    return False


# time complexicity - O(n * m)
def can_sum_memo(target_sum, numbers, memo=None):
    if memo is None:
        memo = {}
    if target_sum in memo:
        return memo[target_sum]
    if target_sum == 0:
        return True
    if target_sum < 0:
        return False

    for num in numbers:
        remainder = target_sum - num
        if can_sum_memo(remainder, numbers, memo):
            memo[target_sum] = True
            return True
    memo[target_sum] = False
    return False


if __name__ == '__main__':
    print(can_sum_memo(7, [2, 3]))
    print(can_sum_memo(7, [2, 4]))
    print(can_sum_memo(300, [7, 14]))
